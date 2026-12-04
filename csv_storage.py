"""
CSV Storage Handler Module
==========================
Handles persistent file I/O operations for expense records using Python's standard `csv` library.
Ensures headers are initialized automatically if the file does not yet exist.
"""

import csv
import os

CSV_HEADERS = ["id", "date", "category", "amount", "description"]
DEFAULT_FILE = "expenses.csv"


def ensure_file_exists(file_path: str = DEFAULT_FILE) -> None:
    """Creates the CSV file with standard headers if it does not already exist."""
    if not os.path.exists(file_path):
        with open(file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS)


def load_expenses(file_path: str = DEFAULT_FILE) -> list[dict]:
    """
    Reads all expense rows from the CSV file.
    Returns a list of dictionaries with converted data types:
    - id (int)
    - date (str)
    - category (str)
    - amount (float)
    - description (str)
    """
    ensure_file_exists(file_path)
    records = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Skip corrupted or empty rows
            if not row or not row.get("id"):
                continue
            try:
                records.append({
                    "id": int(row["id"]),
                    "date": str(row["date"]).strip(),
                    "category": str(row["category"]).strip(),
                    "amount": float(row["amount"]),
                    "description": str(row.get("description", "")).strip(),
                })
            except (ValueError, KeyError):
                # Ignore malformed rows gracefully
                continue

    return records


def save_all_expenses(expenses: list[dict], file_path: str = DEFAULT_FILE) -> None:
    """
    Overwrites the CSV file with the provided full list of expenses.
    Useful after deletions or edits.
    """
    with open(file_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
        writer.writeheader()
        for exp in expenses:
            writer.writerow({
                "id": exp["id"],
                "date": exp["date"],
                "category": exp["category"],
                "amount": f"{exp['amount']:.2f}",
                "description": exp["description"],
            })


def append_expense(expense: dict, file_path: str = DEFAULT_FILE) -> None:
    """
    Appends a single expense record to the CSV file without rewriting the whole file.
    """
    ensure_file_exists(file_path)
    with open(file_path, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
        writer.writerow({
            "id": expense["id"],
            "date": expense["date"],
            "category": expense["category"],
            "amount": f"{expense['amount']:.2f}",
            "description": expense["description"],
        })


def get_next_id(expenses: list[dict]) -> int:
    """Calculates the next incremental ID based on existing records."""
    if not expenses:
        return 1
    return max(exp["id"] for exp in expenses) + 1
