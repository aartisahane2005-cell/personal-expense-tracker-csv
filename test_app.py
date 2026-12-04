"""
Automated unit tests for CSV storage and Expense Tracker calculation logic.
Run with: python -m unittest test_app.py
"""

import os
import tempfile
import unittest
from csv_storage import append_expense, get_next_id, load_expenses, save_all_expenses
from tracker import compute_category_summary


class TestCSVStorage(unittest.TestCase):
    def setUp(self):
        # Create a temporary CSV file for isolated testing
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
        self.temp_path = self.temp_file.name
        self.temp_file.close()
        # Remove the file so ensure_file_exists has to initialize it
        if os.path.exists(self.temp_path):
            os.remove(self.temp_path)

    def tearDown(self):
        # Clean up temporary test file
        if os.path.exists(self.temp_path):
            os.remove(self.temp_path)

    def test_empty_file_initialization(self):
        records = load_expenses(self.temp_path)
        self.assertEqual(len(records), 0)
        self.assertTrue(os.path.exists(self.temp_path))

    def test_append_and_load_record(self):
        item = {
            "id": 1,
            "date": "2026-11-17",
            "category": "Food & Dining",
            "amount": 25.50,
            "description": "Lunch meeting",
        }
        append_expense(item, self.temp_path)
        loaded = load_expenses(self.temp_path)

        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["id"], 1)
        self.assertEqual(loaded[0]["amount"], 25.50)
        self.assertEqual(loaded[0]["category"], "Food & Dining")

    def test_get_next_id(self):
        self.assertEqual(get_next_id([]), 1)
        data = [{"id": 1}, {"id": 4}, {"id": 2}]
        self.assertEqual(get_next_id(data), 5)

    def test_save_all_expenses(self):
        items = [
            {"id": 1, "date": "2026-11-10", "category": "Food & Dining", "amount": 10.0, "description": "Tea"},
            {"id": 2, "date": "2026-11-11", "category": "Shopping", "amount": 50.0, "description": "Books"},
        ]
        save_all_expenses(items, self.temp_path)
        loaded = load_expenses(self.temp_path)
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded[1]["id"], 2)


class TestTrackerCalculations(unittest.TestCase):
    def test_category_summary_breakdown(self):
        dummy_expenses = [
            {"id": 1, "date": "2026-11-01", "category": "Food & Dining", "amount": 40.0, "description": "Groceries"},
            {"id": 2, "date": "2026-11-02", "category": "Food & Dining", "amount": 60.0, "description": "Dinner"},
            {"id": 3, "date": "2026-11-03", "category": "Transportation", "amount": 100.0, "description": "Train ticket"},
        ]
        summary = compute_category_summary(dummy_expenses)

        # Total spending should be 200.0
        self.assertEqual(summary["overall_total"], 200.0)
        self.assertEqual(summary["total_records"], 3)

        # Food & Dining should total 100.0 (50% of 200)
        food_data = summary["breakdown"]["Food & Dining"]
        self.assertEqual(food_data["total"], 100.0)
        self.assertEqual(food_data["count"], 2)
        self.assertAlmostEqual(food_data["percentage"], 50.0)

        # Transportation should total 100.0 (50% of 200)
        transport_data = summary["breakdown"]["Transportation"]
        self.assertEqual(transport_data["total"], 100.0)
        self.assertEqual(transport_data["count"], 1)
        self.assertAlmostEqual(transport_data["percentage"], 50.0)

    def test_empty_expenses_summary(self):
        summary = compute_category_summary([])
        self.assertEqual(summary["overall_total"], 0.0)
        self.assertEqual(summary["total_records"], 0)


if __name__ == "__main__":
    unittest.main()
