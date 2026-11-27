import json
from unittest.mock import patch

import pytest

from app.main import CATEGORIES, classify_message


def mock_ollama_response(category):
    return {
        "message": {
            "content": json.dumps({"category": category})
        }
    }


def test_billing_classification():
    fake_response = mock_ollama_response("billing")

    with patch("app.main.client.chat", return_value=fake_response):
        result = classify_message("I was charged twice for my order.")

    assert result == "billing"


def test_shipping_classification():
    fake_response = mock_ollama_response("shipping")

    with patch("app.main.client.chat", return_value=fake_response):
        result = classify_message("Where is my package?")

    assert result == "shipping"


def test_returned_category_is_valid():
    fake_response = mock_ollama_response("returns")

    with patch("app.main.client.chat", return_value=fake_response):
        result = classify_message("I want to exchange my headphones.")

    assert result in CATEGORIES


def test_invalid_category_raises_error():
    fake_response = mock_ollama_response("unknown_category")

    with (
        patch("app.main.client.chat", return_value=fake_response),
        pytest.raises(ValueError, match="Unexpected category"),
    ):
        classify_message("My computer is broken.")
