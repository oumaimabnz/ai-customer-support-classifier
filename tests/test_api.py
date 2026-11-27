import httpx
import ollama
from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "AI Customer Support Classifier is running!"
    }


def test_classify_empty_message():
    response = client.post(
        "/classify",
        json={"message": ""}
    )

    assert response.status_code == 422


def test_classify_message(monkeypatch):
    def fake_classify_message(message):
        return "shipping"

    monkeypatch.setattr(
        "app.api.classify_message",
        fake_classify_message
    )

    response = client.post(
        "/classify",
        json={"message": "Where is my order?"}
    )

    assert response.status_code == 200
    assert response.json() == {"category": "shipping"}


def test_classify_ollama_unavailable(monkeypatch):
    def fake_classify_message(message):
        raise httpx.ConnectError("Connection refused")

    monkeypatch.setattr(
        "app.api.classify_message",
        fake_classify_message
    )

    response = client.post(
        "/classify",
        json={"message": "Where is my order?"}
    )

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Ollama service is unavailable"
    }


def test_classify_ollama_model_error(monkeypatch):
    def fake_classify_message(message):
        raise ollama.ResponseError(
            "Model not found",
            status_code=404
        )

    monkeypatch.setattr(
        "app.api.classify_message",
        fake_classify_message
    )

    response = client.post(
        "/classify",
        json={"message": "Where is my package?"}
    )

    assert response.status_code == 502
    assert response.json() == {
        "detail": "Ollama model request failed"
    }


def test_liveness():
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {
        "status": "alive"
    }




def test_readiness_success(monkeypatch):
    def fake_get(url, timeout):
        return httpx.Response(
            status_code=200,
            json={
                "models": [
                    {"name": "llama3.2:3b"}
                ]
            },
            request=httpx.Request("GET", url)
        )

    monkeypatch.setattr(
        "app.api.httpx.get",
        fake_get
    )

    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}



def test_readiness_ollama_unavailable(monkeypatch):
    def fake_get(url, timeout):
        raise httpx.ConnectError("Connection refused")

    monkeypatch.setattr(
        "app.api.httpx.get",
        fake_get
    )

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Ollama service is unavailable"
    }



def test_readiness_model_missing(monkeypatch):
    def fake_get(url, timeout):
        return httpx.Response(
            status_code=200,
            json={"models": []},
            request=httpx.Request("GET", url)
        )

    monkeypatch.setattr(
        "app.api.httpx.get",
        fake_get
    )

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert "not installed" in response.json()["detail"]



def test_classify_ollama_timeout(monkeypatch):
    def fake_classify_message(message):
        raise httpx.ReadTimeout("Ollama took too long")

    monkeypatch.setattr(
        "app.api.classify_message",
        fake_classify_message
    )

    response = client.post(
        "/classify",
        json={"message": "Where is my package?"}
    )

    assert response.status_code == 504
    assert response.json() == {
        "detail": "Ollama request timed out"
    }
