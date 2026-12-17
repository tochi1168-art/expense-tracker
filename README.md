# Personal Expense Tracker

A simple command-line tool to track your personal expenses.  
Built as a beginner-friendly project to practice Python, file handling, and basic data organization.

## Features
- Add expenses with amount, category, and optional description
- View all recorded expenses
- See a summary (total spent + breakdown by category)
- Data is automatically saved to `expenses.json`

## Requirements
- Python 3.7 or higher

## How to Run
1. Clone or download this repository
2. Open a terminal in the project folder
3. Run:
   ```bash
   python main.py
   ```

## Example Usage
```
=== Personal Expense Tracker ===
Track your spending easily.

Options:
1. Add expense
2. View all expenses
3. Show summary
4. Exit

Choose (1-4): 1
--- Add New Expense ---
Amount (NGN): 2500
Category (e.g. Food, Transport, School, Other): Food
Description (optional): Lunch
✓ Added: ₦2,500.00 for Food
```

## Project Structure
- `main.py` — main application logic
- `expenses.json` — saved data (created automatically)

## What I Learned
- Working with JSON for data persistence
- Building a simple interactive CLI
- Organizing code into functions
- Handling basic user input and errors
