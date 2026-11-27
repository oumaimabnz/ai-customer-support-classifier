import argparse
import csv
from pathlib import Path

from app.main import classify_message


def load_dataset(dataset_path):
    with open(dataset_path, mode="r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


    
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Evaluate the customer support classifier"
    )

    parser.add_argument(
        "--dataset",
        default="evaluation/dataset.csv",
        help="Path to the evaluation dataset"
    )

    parser.add_argument(
        "--output",
        default="evaluation/results.csv",
        help="Path to save evaluation results"
    )

    args = parser.parse_args()

    dataset = load_dataset(args.dataset)

    total = len(dataset)
    correct_predictions = 0
    results = []

    for index, row in enumerate(dataset, start=1):
        message = row["message"]
        expected = row["expected_category"]

        predicted = classify_message(message)
        correct = predicted == expected

        if correct:
            correct_predictions += 1

        results.append({
            "message": message,
            "expected_category": expected,
            "predicted_category": predicted,
            "correct": correct
        })

        print(
            f"[{index}/{total}] "
            f"Expected: {expected} | "
            f"Predicted: {predicted}"
        )

    accuracy = correct_predictions / total if total > 0 else 0

    print("\n--- Evaluation Results ---")
    print(f"Total messages: {total}")
    print(f"Correct predictions: {correct_predictions}")
    print(f"Accuracy: {accuracy:.2%}")

    results_path = Path(args.output)
    results_path.parent.mkdir(parents=True, exist_ok=True)

    with open(
        results_path,
        mode="w",
        encoding="utf-8",
        newline=""
    ) as file:
        fieldnames = [
            "message",
            "expected_category",
            "predicted_category",
            "correct"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Results saved to: {results_path}")
