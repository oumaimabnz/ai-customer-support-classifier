import httpx
import ollama
from fastapi import FastAPI, HTTPException

from app.main import MODEL, OLLAMA_BASE_URL, classify_message
from app.schemas import (
    ClassificationRequest,
    ClassificationResponse,
)

app = FastAPI(
    title="AI Customer Support Classifier",
    description="A local LLM-powered customer support classification API",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "AI Customer Support Classifier is running!"}


@app.get("/health/live")
def liveness():
    return {"status": "alive"}



@app.get("/health/ready")
def readiness():
    try:
        response = httpx.get(
            f"{OLLAMA_BASE_URL}/api/tags",
            timeout=3.0
        )
        response.raise_for_status()

        models = response.json().get("models", [])

        installed_models = [
            model["name"] for model in models
        ]

        if MODEL not in installed_models:
            raise HTTPException(
                status_code=503,
                detail=f"Required model '{MODEL}' is not installed"
            )

        return {"status": "ready"}

    except httpx.HTTPError as error:
        raise HTTPException(
            status_code=503,
            detail="Ollama service is unavailable"
        ) from error



@app.post(
    "/classify",
    response_model=ClassificationResponse
)
def classify(request: ClassificationRequest):
    try:
        category = classify_message(request.message)

        return ClassificationResponse(category=category)

     
    except httpx.TimeoutException as error:
       raise HTTPException(
          status_code=504,
          detail="Ollama request timed out"
        ) from error


    except httpx.ConnectError as error:
      raise HTTPException(
           status_code=503,
           detail="Ollama service is unavailable"
        ) from error

    except ollama.ResponseError as error:
        raise HTTPException(
            status_code=502,
            detail="Ollama model request failed"
        ) from error
