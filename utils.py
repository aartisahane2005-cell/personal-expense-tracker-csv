"""
Utility functions for user input validation, date handling, and console formatting.
Internship Project 03: Personal Expense Tracker with CSV.
"""

from datetime import datetime
import sys


def show_header(title: str, line_char: str = "=") -> None:
    """Prints a styled header line for terminal menus."""
    width = 62
    bar = line_char * width
    print(f"\n{bar}")
    print(f" {title.upper()}")
    print(f"{bar}")


def show_divider(length: int = 62) -> None:
    """Prints a simple horizontal separator."""
    print("-" * length)


def read_positive_float(prompt: str) -> float:
    """
    Prompt user for a positive decimal number (for expense amounts).
    Ensures input is numeric and greater than zero.
    """
    while True:
        try:
            raw = input(prompt).strip()
            if not raw:
                print("   [!] Amount cannot be blank. Please enter a number.")
                continue

            val = float(raw)
            if val <= 0:
                print("   [!] Expense amount must be greater than 0.00.")
                continue

            # Limit to 2 decimal precision
            return round(val, 2)

        except ValueError:
            print("   [!] Invalid number format. Example valid input: 24.50 or 150.")
        except (KeyboardInterrupt, EOFError):
            print("\n   [!] Input cancelled.")
            sys.exit(0)


def read_date(prompt: str, allow_default_today: bool = True) -> str:
    """
    Prompts for a date in YYYY-MM-DD format.
    If allow_default_today is True, pressing Enter defaults to today's date.
    """
    today_str = datetime.today().strftime("%Y-%m-%d")
    prompt_str = f"{prompt} [Press Enter for today: {today_str}]: " if allow_default_today else prompt

    while True:
        try:
            raw = input(prompt_str).strip()
            if not raw and allow_default_today:
                return today_str

            # Validate date format and real calendar validity (e.g. leap year, valid month)
            parsed = datetime.strptime(raw, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")

        except ValueError:
            print("   [!] Invalid date format. Please use YYYY-MM-DD (e.g. 2026-11-17).")
        except (KeyboardInterrupt, EOFError):
            print("\n   [!] Input cancelled.")
            sys.exit(0)


def read_choice(prompt: str, valid_options: list[str]) -> str:
    """Prompts for and validates menu choices."""
    opts = [opt.strip().upper() for opt in valid_options]
    while True:
        try:
            user_input = input(prompt).strip().upper()
            if user_input in opts:
                return user_input
            print(f"   [!] Please choose one of: {', '.join(opts)}")
        except (KeyboardInterrupt, EOFError):
            print("\n   [!] Exiting.")
            sys.exit(0)


def format_currency(amount: float) -> str:
    """Formats float as clean currency string (e.g. $1,250.00)."""
    return f"${amount:,.2f}"


def pause() -> None:
    """Pauses until user presses Enter."""
    try:
        input("\nPress Enter to continue...")
    except (KeyboardInterrupt, EOFError):
        sys.exit(0)
