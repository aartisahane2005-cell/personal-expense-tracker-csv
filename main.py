"""
CLI Application: Personal Expense Tracker with CSV
Internship Project 03 - Python 3.10+
"""

import sys
from csv_storage import load_expenses
from tracker import (
    add_expense_flow,
    delete_expense_flow,
    filter_expenses_flow,
    print_expense_table,
    show_category_summary_flow,
)
from utils import pause, read_choice, show_divider, show_header


def main() -> None:
    """Main application loop."""
    show_header("Personal Expense Tracker (CSV Storage)")
    print(" Project 03: File I/O & Structured Data Processing")
    print(" Python 3.10+ Standard Library • Persistent CSV backend")
    show_divider()

    while True:
        show_header("Expense Tracker Menu")
        print("  1. View All Expenses")
        print("  2. Record a New Expense")
        print("  3. Filter Expenses (by Category, Date, Month)")
        print("  4. Category Summary & Statistics")
        print("  5. Delete an Expense by ID")
        print("  6. Exit Application")
        show_divider()

        choice = read_choice("  Enter your selection (1-6): ", ["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            expenses = load_expenses()
            print_expense_table(expenses, "ALL EXPENSES")
            pause()
        elif choice == "2":
            add_expense_flow()
            pause()
        elif choice == "3":
            filter_expenses_flow()
        elif choice == "4":
            show_category_summary_flow()
        elif choice == "5":
            delete_expense_flow()
        elif choice == "6":
            print("\n  Data saved persistently to expenses.csv. Goodbye!\n")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Program terminated by user. Exiting cleanly.")
        sys.exit(0)
