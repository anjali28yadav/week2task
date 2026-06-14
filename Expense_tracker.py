import csv
import os
from datetime import datetime
from collections import defaultdict

try:
    from tabulate import tabulate
except ImportError:
    tabulate = None

try:
    import matplotlib.pyplot as plt
    print("Matplotlib loaded successfully")
except Exception as e:
    print("Matplotlib import error:", e)
    plt = None


CSV_FILE = "expenses.csv"


class Expense:
    def __init__(self, amount, category, description, date):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def to_list(self):
        return [
            self.amount,
            self.category,
            self.description,
            self.date
        ]


expenses = []


# -----------------------------
# File Handling
# -----------------------------
def load_expenses():
    if not os.path.exists(CSV_FILE):
        return

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expense = Expense(
                float(row["Amount"]),
                row["Category"],
                row["Description"],
                row["Date"]
            )
            expenses.append(expense)


def save_expenses():
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Amount",
            "Category",
            "Description",
            "Date"
        ])

        for expense in expenses:
            writer.writerow(expense.to_list())


# -----------------------------
# Add Expense
# -----------------------------
def add_expense():
    try:
        amount = float(input("Enter amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than 0")
            return

    except ValueError:
        print("Invalid amount")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty")
        return

    description = input("Enter description: ").strip()

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format")
        return

    expense = Expense(
        amount,
        category,
        description,
        date
    )

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully.")


# -----------------------------
# View Expenses
# -----------------------------
def view_expenses(data=None):
    if data is None:
        data = expenses

    if not data:
        print("\nNo expenses found.\n")
        return

    table = []

    for index, expense in enumerate(data, start=1):
        table.append([
            index,
            expense.amount,
            expense.category,
            expense.description,
            expense.date
        ])

    headers = [
        "No",
        "Amount",
        "Category",
        "Description",
        "Date"
    ]

    if tabulate:
        print("\n")
        print(tabulate(table, headers=headers, tablefmt="grid"))
    else:
        print(headers)
        for row in table:
            print(row)


# -----------------------------
# Filter by Category
# -----------------------------
def filter_by_category():
    category = input("Enter category: ").strip()

    filtered = [
        expense
        for expense in expenses
        if expense.category.lower() == category.lower()
    ]

    view_expenses(filtered)


# -----------------------------
# Filter by Date Range
# -----------------------------
def filter_by_date_range():
    start = input("Start date (YYYY-MM-DD): ")
    end = input("End date (YYYY-MM-DD): ")

    try:
        start_date = datetime.strptime(
            start,
            "%Y-%m-%d"
        )

        end_date = datetime.strptime(
            end,
            "%Y-%m-%d"
        )

    except ValueError:
        print("Invalid date format")
        return

    filtered = []

    for expense in expenses:
        expense_date = datetime.strptime(
            expense.date,
            "%Y-%m-%d"
        )

        if start_date <= expense_date <= end_date:
            filtered.append(expense)

    view_expenses(filtered)


# -----------------------------
# Monthly Summary
# -----------------------------
def monthly_summary():
    month = input(
        "Enter month (YYYY-MM): "
    )

    category_totals = defaultdict(float)

    for expense in expenses:
        if expense.date.startswith(month):
            category_totals[
                expense.category
            ] += expense.amount

    if not category_totals:
        print("No records found.")
        return

    total_spending = sum(
        category_totals.values()
    )

    print("\nMonthly Summary")
    print("-" * 50)

    for category, amount in category_totals.items():
        percentage = (
            amount / total_spending
        ) * 100

        print(
            f"{category:<15}"
            f" ₹{amount:>8.2f}"
            f" ({percentage:.2f}%)"
        )

    print("-" * 50)
    print(
        f"Total Spending: ₹{total_spending:.2f}"
    )


# -----------------------------
# Pie Chart
# -----------------------------
def show_pie_chart():
    if plt is None:
        print(
            "Matplotlib not installed."
        )
        return

    category_totals = defaultdict(float)

    for expense in expenses:
        category_totals[
            expense.category
        ] += expense.amount

    if not category_totals:
        print("No data available.")
        return

    labels = list(
        category_totals.keys()
    )

    values = list(
        category_totals.values()
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%"
    )

    plt.title(
        "Expense Distribution"
    )

    plt.show()


# -----------------------------
# Main Menu
# -----------------------------
def main():
    load_expenses()

    while True:
        print("\n")
        print("=" * 40)
        print("      EXPENSE TRACKER")
        print("=" * 40)

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Filter by Date Range")
        print("5. Monthly Summary")
        print("6. Show Pie Chart")
        print("7. Exit")

        choice = input(
            "\nEnter choice: "
        )

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_by_category()

        elif choice == "4":
            filter_by_date_range()

        elif choice == "5":
            monthly_summary()

        elif choice == "6":
            show_pie_chart()

        elif choice == "7":
            save_expenses()
            print("Goodbye!")
            break

        else:
            print(
                "Invalid choice."
            )


if __name__ == "__main__":
    main()