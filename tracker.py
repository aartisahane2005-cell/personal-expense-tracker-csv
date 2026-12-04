"""
Expense Tracker Logic Module
============================
Contains the core business logic for:
- Adding new expenses
- Displaying formatted expense tables
- Filtering expenses by category, date range, or keyword
- Computing category-wise summary statistics
- Deleting an expense record
"""

from datetime import datetime
from csv_storage import append_expense, get_next_id, load_expenses, save_all_expenses
from utils import format_currency, pause, read_choice, read_date, read_positive_float, show_divider, show_header

CATEGORIES = [
    "Food & Dining",
    "Transportation",
    "Utilities & Bills",
    "Entertainment",
    "Healthcare",
    "Education",
    "Shopping",
    "Other",
]


def print_expense_table(expenses: list[dict], title: str = "EXPENSE RECORDS") -> None:
    """Prints a formatted ASCII table of expense records."""
    show_header(title)
    if not expenses:
        print("  No expense records found matching the criteria.\n")
        return

    # Header row
    print(f"  {'ID':<5} | {'Date':<10} | {'Category':<18} | {'Amount':>10} | {'Description'}")
    show_divider()

    total_amount = 0.0
    for item in expenses:
        total_amount += item["amount"]
        amt_str = format_currency(item["amount"])
        desc_truncated = (item["description"][:24] + "...") if len(item["description"]) > 27 else item["description"]
        print(f"  {item['id']:<5} | {item['date']:<10} | {item['category']:<18} | {amt_str:>10} | {desc_truncated}")

    show_divider()
    avg_amount = total_amount / len(expenses) if expenses else 0.0
    print(f"  Total Records: {len(expenses)}   |   Total Spent: {format_currency(total_amount)}   |   Average: {format_currency(avg_amount)}")
    show_divider()


def add_expense_flow() -> None:
    """Guides the user through adding a new expense record."""
    show_header("Record New Expense")
    expenses = load_expenses()
    new_id = get_next_id(expenses)

    # 1. Date
    exp_date = read_date("  Enter date (YYYY-MM-DD)", allow_default_today=True)

    # 2. Category selection
    print("\n  Select Category:")
    for idx, cat in enumerate(CATEGORIES, start=1):
        print(f"    [{idx}] {cat}")
    cat_choices = [str(i) for i in range(1, len(CATEGORIES) + 1)]
    cat_pick = read_choice(f"  Choose category (1-{len(CATEGORIES)}): ", cat_choices)
    category = CATEGORIES[int(cat_pick) - 1]

    # 3. Amount
    print()
    amount = read_positive_float("  Enter amount spent ($): ")

    # 4. Description
    desc = input("  Enter short note/description: ").strip()
    if not desc:
        desc = "No description"

    # Save to CSV
    new_record = {
        "id": new_id,
        "date": exp_date,
        "category": category,
        "amount": amount,
        "description": desc,
    }
    append_expense(new_record)

    show_divider()
    print(f"  ✅ Expense #{new_id} recorded successfully!")
    print(f"     Date: {exp_date} | Category: {category} | Amount: {format_currency(amount)}")
    show_divider()


def filter_expenses_flow() -> None:
    """Provides filtering options for viewing specific subsets of expenses."""
    expenses = load_expenses()
    if not expenses:
        print("\n  No expenses recorded yet to filter.")
        pause()
        return

    while True:
        show_header("Filter Expenses")
        print("  1. Filter by Category")
        print("  2. Filter by Date Range (From - To)")
        print("  3. Filter by Specific Month (YYYY-MM)")
        print("  4. Return to Main Menu")
        show_divider()

        choice = read_choice("  Select filter option (1-4): ", ["1", "2", "3", "4"])

        if choice == "4":
            break

        if choice == "1":
            print("\n  Select Category to Filter:")
            for idx, cat in enumerate(CATEGORIES, start=1):
                print(f"    [{idx}] {cat}")
            cat_choices = [str(i) for i in range(1, len(CATEGORIES) + 1)]
            pick = read_choice(f"  Choose category (1-{len(CATEGORIES)}): ", cat_choices)
            selected_cat = CATEGORIES[int(pick) - 1]

            filtered = [e for e in expenses if e["category"].lower() == selected_cat.lower()]
            print_expense_table(filtered, f"EXPENSES IN CATEGORY: {selected_cat}")
            pause()

        elif choice == "2":
            print()
            start_date = read_date("  Enter START date (YYYY-MM-DD)", allow_default_today=False)
            end_date = read_date("  Enter END date (YYYY-MM-DD)", allow_default_today=False)

            if start_date > end_date:
                print("  [!] Start date cannot be after end date.")
                pause()
                continue

            filtered = [e for e in expenses if start_date <= e["date"] <= end_date]
            print_expense_table(filtered, f"EXPENSES BETWEEN {start_date} AND {end_date}")
            pause()

        elif choice == "3":
            raw_month = input("  Enter year and month (YYYY-MM, e.g. 2026-11): ").strip()
            filtered = [e for e in expenses if e["date"].startswith(raw_month)]
            print_expense_table(filtered, f"EXPENSES FOR MONTH: {raw_month}")
            pause()


def compute_category_summary(expenses: list[dict]) -> dict:
    """
    Computes aggregated summary metrics per category:
    - total spent per category
    - transaction count
    - percentage of overall budget
    """
    overall_total = sum(e["amount"] for e in expenses)
    breakdown = {}

    for cat in CATEGORIES:
        breakdown[cat] = {"total": 0.0, "count": 0, "percentage": 0.0}

    for exp in expenses:
        cat = exp["category"]
        if cat not in breakdown:
            breakdown[cat] = {"total": 0.0, "count": 0, "percentage": 0.0}
        breakdown[cat]["total"] += exp["amount"]
        breakdown[cat]["count"] += 1

    if overall_total > 0:
        for cat in breakdown:
            breakdown[cat]["percentage"] = (breakdown[cat]["total"] / overall_total) * 100.0

    return {
        "overall_total": overall_total,
        "total_records": len(expenses),
        "breakdown": breakdown,
    }


def show_category_summary_flow() -> None:
    """Displays category breakdown and spending statistics."""
    expenses = load_expenses()
    if not expenses:
        print("\n  No expenses recorded yet to generate statistics.")
        pause()
        return

    summary = compute_category_summary(expenses)
    overall_total = summary["overall_total"]
    breakdown = summary["breakdown"]

    show_header("CATEGORY SUMMARY STATISTICS")
    print(f"  Overall Total Spending: {format_currency(overall_total)}")
    print(f"  Total Transactions:     {summary['total_records']}")
    show_divider()

    print(f"  {'Category':<20} | {'Count':<6} | {'Total Spent':>12} | {'% of Total':>10}")
    show_divider()

    top_category = None
    max_cat_spent = -1.0

    for cat, data in sorted(breakdown.items(), key=lambda item: -item[1]["total"]):
        if data["count"] > 0:
            if data["total"] > max_cat_spent:
                max_cat_spent = data["total"]
                top_category = cat

            pct_bar = f"{data['percentage']:.1f}%"
            print(f"  {cat:<20} | {data['count']:<6} | {format_currency(data['total']):>12} | {pct_bar:>10}")

    show_divider()
    if top_category:
        print(f"  💡 Highest Spending Category: {top_category} ({format_currency(max_cat_spent)})")
        # Find single biggest transaction
        highest_single = max(expenses, key=lambda e: e["amount"])
        print(f"  💡 Largest Single Expense:    #{highest_single['id']} on {highest_single['date']} ({format_currency(highest_single['amount'])}) - {highest_single['description']}")
    show_divider()
    pause()


def delete_expense_flow() -> None:
    """Allows user to delete a specific expense by ID."""
    expenses = load_expenses()
    if not expenses:
        print("\n  No expenses available to delete.")
        pause()
        return

    print_expense_table(expenses, "ALL EXPENSES")
    target_id_str = input("  Enter ID of the expense to delete (or press Enter to cancel): ").strip()
    if not target_id_str:
        return

    try:
        target_id = int(target_id_str)
    except ValueError:
        print("  [!] Invalid ID entered.")
        pause()
        return

    found = None
    remaining = []
    for exp in expenses:
        if exp["id"] == target_id:
            found = exp
        else:
            remaining.append(exp)

    if not found:
        print(f"  [!] Expense ID #{target_id} not found.")
        pause()
        return

    confirm = read_choice(f"  Are you sure you want to delete expense #{target_id} ({format_currency(found['amount'])} - {found['description']})? (Y/N): ", ["Y", "N"])
    if confirm == "Y":
        save_all_expenses(remaining)
        print(f"  ✅ Expense #{target_id} deleted successfully.")
    else:
        print("  Deletion cancelled.")

    pause()
