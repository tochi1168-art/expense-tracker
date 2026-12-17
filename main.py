"""
Personal Expense Tracker
A simple CLI tool to track personal expenses.
"""

import json
import os
from datetime import datetime
from typing import List, Dict

DATA_FILE = "expenses.json"


def load_expenses() -> List[Dict]:
    """Load expenses from the JSON file. Return empty list if file doesn't exist."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: Could not read expenses file. Starting fresh.")
        return []


def save_expenses(expenses: List[Dict]) -> None:
    """Save expenses list to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses: List[Dict]) -> None:
    """Prompt user and add a new expense."""
    print("\n--- Add New Expense ---")
    try:
        amount = float(input("Amount (NGN): "))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Category (e.g. Food, Transport, School, Other): ").strip()
    if not category:
        category = "Other"

    description = input("Description (optional): ").strip()

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"✓ Added: ₦{amount:,.2f} for {category}")


def view_expenses(expenses: List[Dict]) -> None:
    """Display all expenses."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'Date':<18} {'Category':<15} {'Amount':>12}  Description")
    print("-" * 70)
    for exp in expenses:
        print(f"{exp['date']:<18} {exp['category']:<15} ₦{exp['amount']:>10,.2f}  {exp.get('description', '')}")


def show_summary(expenses: List[Dict]) -> None:
    """Show total and breakdown by category."""
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    total = sum(exp["amount"] for exp in expenses)
    categories: Dict[str, float] = {}

    for exp in expenses:
        cat = exp["category"]
        categories[cat] = categories.get(cat, 0) + exp["amount"]

    print("\n--- Summary ---")
    print(f"Total spent: ₦{total:,.2f}")
    print("\nBy category:")
    for cat, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        print(f"  {cat:<15} ₦{amount:>10,.2f}")


def main():
    expenses = load_expenses()
    print("=== Personal Expense Tracker ===")
    print("Track your spending easily.\n")

    while True:
        print("\nOptions:")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show summary")
        print("4. Exit")

        choice = input("\nChoose (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye! Your expenses are saved.")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
