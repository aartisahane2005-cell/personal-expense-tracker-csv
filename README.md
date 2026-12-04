# Python Internship Project 03: Personal Expense Tracker with CSV

**Submitted by:** Yashraj  
**Technology:** Python 3.10+ (Standard Library Only)  
**Project Category:** Structured Data Storage & File I/O  

---

## 1. Project Overview

This repository contains my submission for **Project 03** of the Python Developer Internship: a persistent **Personal Expense Tracker** backed by structured CSV storage.

The primary goal of this assignment is to master file input/output operations, structured data processing using Python's built-in `csv` module, input validation, and statistical aggregation. The program runs through an interactive command-line interface and also features a client-side web showcase (`index.html`) deployed to GitHub Pages for instant live testing.

---

## 2. Project Architecture

The application is structured into modular components:

```text
personal_expense_tracker_csv/
│
├── main.py              # Application entry point with main interactive menu loop
├── tracker.py           # Core business logic: add, view, filter, stats, and delete
├── csv_storage.py       # File I/O handler using csv.DictReader and csv.DictWriter
├── utils.py             # Validation helpers (read_date, read_positive_float, formatting)
├── expenses.csv         # Persistent CSV storage with starter sample records
├── test_app.py          # Automated unit test suite (unittest framework)
├── index.html           # Standalone web demo for GitHub Pages
├── .gitignore           # Excludes temporary cache files
└── README.md            # Project documentation and guide
```

---

## 3. Key Features & Implementation Highlights

### 1. Robust CSV Storage (`csv_storage.py`)
- Uses Python's standard `csv.DictReader` and `csv.DictWriter` to guarantee valid CSV quoting and comma escaping.
- Automatically initializes `expenses.csv` with standard column headers (`id,date,category,amount,description`) if the file does not exist.
- Employs an append strategy (`append_expense`) when logging new transactions so that the entire dataset does not need to be rewritten each time.

### 2. Expense Recording with Input Validation (`utils.py` & `tracker.py`)
- **Date Validation:** `read_date()` validates `YYYY-MM-DD` calendar accuracy using `datetime.strptime()` and lets users hit Enter to automatically use today's date.
- **Amount Validation:** `read_positive_float()` ensures amounts are non-negative numeric floats and rounds them to 2 decimal places.
- **Categorization:** Users pick from standard categories (Food & Dining, Transportation, Utilities & Bills, Entertainment, Healthcare, Education, Shopping, Other).

### 3. Flexible Filtering (`tracker.py`)
- **By Category:** Inspects only transactions belonging to a chosen category.
- **By Date Range:** Filters transactions occurring between a start date and an end date.
- **By Month:** Filters records by a specific month string (e.g. `2026-11`).

### 4. Category Summary Statistics
- Calculates total expenditure, transaction counts, and exact percentage share of each category relative to total spending.
- Highlights the highest spending category and the single largest transaction recorded.

### 5. Automated Unit Testing (`test_app.py`)
- Includes 6 unit tests running against isolated temporary CSV files (via `tempfile.NamedTemporaryFile`) so testing never touches production data.

---

## 4. How to Run the Application

### 1. Running the Terminal CLI
Open your terminal or PowerShell in the project directory:

```bash
cd personal_expense_tracker_csv
python main.py
```

### 2. Running the Automated Tests
Run the test suite using Python's built-in `unittest` runner:

```bash
python -m unittest test_app.py
```

Expected result:
```text
......
----------------------------------------------------------------------
Ran 6 tests in 0.038s

OK
```

---

## 5. Sample CLI Run

### Main Menu & Expense View:
```text
==============================================================
 EXPENSE TRACKER MENU
==============================================================
  1. View All Expenses
  2. Record a New Expense
  3. Filter Expenses (by Category, Date, Month)
  4. Category Summary & Statistics
  5. Delete an Expense by ID
  6. Exit Application
--------------------------------------------------------------
  Enter your selection (1-6): 1

==============================================================
 ALL EXPENSES
==============================================================
  ID    | Date       | Category           |     Amount | Description
--------------------------------------------------------------
  1     | 2026-11-01 | Food & Dining      |     $42.50 | Weekly grocery restock
  2     | 2026-11-02 | Transportation     |     $25.00 | Metro subway card refill
  3     | 2026-11-04 | Utilities & Bills  |     $85.20 | Monthly high-speed int...
  4     | 2026-11-07 | Entertainment      |     $18.00 | Movie theatre ticket
  5     | 2026-11-10 | Food & Dining      |     $15.75 | Lunch with colleagues
--------------------------------------------------------------
  Total Records: 5   |   Total Spent: $186.45   |   Average: $37.29
--------------------------------------------------------------
```

### Category Summary Statistics:
```text
==============================================================
 CATEGORY SUMMARY STATISTICS
==============================================================
  Overall Total Spending: $330.44
  Total Transactions:     8
--------------------------------------------------------------
  Category             | Count  |  Total Spent | % of Total
--------------------------------------------------------------
  Utilities & Bills    | 1      |       $85.20 |      25.8%
  Shopping             | 1      |       $64.00 |      19.4%
  Food & Dining        | 2      |       $58.25 |      17.6%
  Education            | 1      |       $49.99 |      15.1%
  Healthcare           | 1      |       $30.00 |       9.1%
  Transportation       | 1      |       $25.00 |       7.6%
  Entertainment        | 1      |       $18.00 |       5.4%
--------------------------------------------------------------
  💡 Highest Spending Category: Utilities & Bills ($85.20)
  💡 Largest Single Expense:    #3 on 2026-11-04 ($85.20) - Monthly high-speed internet
--------------------------------------------------------------
```
