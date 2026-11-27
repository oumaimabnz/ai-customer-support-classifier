from unittest.mock import patch

import pytest

from app.main import CATEGORIES, classify_message


def test_billing_classification():
    message = "I was charged twice for my order."

    result = classify_message(message)

    assert result == "billing"

def test_shipping_classification():
    message = "Where is my package? It has not arrived yet."

    result = classify_message(message)

    assert result == "shipping"

def test_returned_category_is_valid():
    message = "I would like to exchange my headphones."

    result = classify_message(message)

    assert result in CATEGORIES

def test_invalid_category_raises_error():
    fake_response = {
        "message": {
            "content": '{"category": "technical_support"}'
        }
    }

    with (
        patch("app.main.client.chat", return_value=fake_response),
        pytest.raises(ValueError, match="Unexpected category"),
    ):
        classify_message("My computer is broken.")