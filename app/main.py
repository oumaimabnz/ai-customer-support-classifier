import json
import os

import ollama
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

client = ollama.Client(host=OLLAMA_BASE_URL, timeout=60.0)



CATEGORIES = [
    "billing",
    "shipping",
    "returns",
    "product_question",
    "other",
]
OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {
            "type": "string",
            "enum": CATEGORIES
        }
    },
    "required": ["category"],
    "additionalProperties": False
}



def classify_message(message: str) -> str:
    """Classify a customer support message using a local LLM."""

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """

                You are a customer support message classifier.

                Your task is to identify the customer's primary issue and assign
                exactly one category.

                Categories:

                1. billing
                Questions or problems related to payments, charges, invoices,
                payment methods, subscription fees, automatic renewals,
                and billing transactions.

                2. shipping
                Questions or problems related to shipping, delivery status,
                tracking, delivery delays, lost packages, and shipping addresses.

                3. returns
                Requests related to returning, replacing, or exchanging
                purchased items, including return policies and return labels.

                4. product_question
                Questions specifically about a product's features,
                specifications, materials, availability, compatibility,
                or how the product works.

                5. other
                General inquiries that do not belong to the categories above,
                including account management, password changes, store locations,
                loyalty programs, company information, and customer service.

                Classification rules:

                - Focus on the customer's primary intent.
                - Distinguish product-specific questions from general company
                or account-related questions.
                - Subscription charges and automatic renewals belong to billing.
                - Questions about store locations, loyalty programs, and account
                settings belong to other.
                - Choose exactly one category.
                - Do not provide explanations or additional text.
                """

            },
            {
                "role": "user",
                "content": f"Customer message: {message}"
            }
        ],
        format=OUTPUT_SCHEMA,
        options={"temperature": 0}
    )

    result = json.loads(response["message"]["content"])

    category = result["category"]

    if category not in CATEGORIES:
        raise ValueError(f"Unexpected category: {category}")

    return category



if __name__ == "__main__":
    test_messages = [
        "I was charged twice for the same order.",
        "I want to return these shoes because they don't fit.",
        "Does this laptop support Bluetooth 5.3?",
        "My package has not arrived yet.",
        "Thank you for your excellent service!",
    ]

    for message in test_messages:
        try:
            category = classify_message(message)
            print(f"Message: {message}")
            print(f"Category: {category}")
            print("-" * 50)
        except ValueError as error:
            print(f"Classification failed: {error}")
