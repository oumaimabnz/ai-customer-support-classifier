
import csv
from pathlib import Path

from app.main import CATEGORIES

RESULTS_PATH = Path(__file__).parent / "results.csv"


def load_results():
    with open(
        RESULTS_PATH,
        mode="r",
        encoding="utf-8",
        newline=""
    ) as file:
        return list(csv.DictReader(file))


def calculate_metrics(results):
    for category in CATEGORIES:
        tp = 0
        fp = 0
        fn = 0

        for row in results:
            expected = row["expected_category"]
            predicted = row["predicted_category"]

            if expected == category and predicted == category:
                tp += 1

            elif expected != category and predicted == category:
                fp += 1

            elif expected == category and predicted != category:
                fn += 1

        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0

        f1 = (
            2 * precision * recall / (precision + recall)
            if (precision + recall) > 0
            else 0
        )

        print(f"\nCategory: {category}")
        print(f"  Precision: {precision:.2%}")
        print(f"  Recall:    {recall:.2%}")
        print(f"  F1-score:  {f1:.2%}")



def analyze_errors(results):
    errors = [
        row for row in results
        if row["expected_category"] != row["predicted_category"]
    ]

    print(f"\n--- Error Analysis ({len(errors)} errors) ---")

    for index, error in enumerate(errors, start=1):
        print(f"\nError {index}:")
        print(f"Message: {error['message']}")
        print(f"Expected: {error['expected_category']}")
        print(f"Predicted: {error['predicted_category']}")



def print_confusion_matrix(results):
    matrix = {
        actual: {predicted: 0 for predicted in CATEGORIES}
        for actual in CATEGORIES
    }

    for row in results:
        actual = row["expected_category"]
        predicted = row["predicted_category"]

        matrix[actual][predicted] += 1

    print("\n--- Confusion Matrix ---")
    print(f"{'Actual / Predicted':<22}", end="")

    for category in CATEGORIES:
        print(f"{category:<19}", end="")

    print()

    for actual in CATEGORIES:
        print(f"{actual:<22}", end="")

        for predicted in CATEGORIES:
            print(f"{matrix[actual][predicted]:<19}", end="")

        print()


if __name__ == "__main__":
    results = load_results()

    calculate_metrics(results)
    print_confusion_matrix(results)
    analyze_errors(results)