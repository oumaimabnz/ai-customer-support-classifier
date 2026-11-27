import pytest

from app.main import CATEGORIES, classify_message


@pytest.mark.integration
def test_real_ollama_classification():
    message = "I was charged twice for my order."

    result = classify_message(message)

    assert result in CATEGORIES
