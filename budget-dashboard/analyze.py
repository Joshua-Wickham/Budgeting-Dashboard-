"""
analyze.py

Aggregates raw transactions into two summaries:
  - spend by category (total, across all months)
  - income vs. expense by month (for trend tracking)

These are the building blocks a budget dashboard or monthly financial
report is built on top of.
"""

import csv
from collections import defaultdict


def load_transactions(path="data/transactions.csv"):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def spend_by_category(transactions):
    """Returns {category: total_amount} for Expense-type transactions only."""
    totals = defaultdict(float)
    for row in transactions:
        if row["type"] == "Expense":
            totals[row["category"]] += float(row["amount"])
    return {cat: round(amt, 2) for cat, amt in sorted(totals.items(), key=lambda x: -x[1])}


def monthly_summary(transactions):
    """Returns {month (YYYY-MM): {"income": x, "expense": y, "net": z}}."""
    months = defaultdict(lambda: {"income": 0.0, "expense": 0.0})
    for row in transactions:
        month = row["date"][:7]  # YYYY-MM
        amt = float(row["amount"])
        if row["type"] == "Income":
            months[month]["income"] += amt
        else:
            months[month]["expense"] += amt

    summary = {}
    for month, vals in sorted(months.items()):
        income = round(vals["income"], 2)
        expense = round(vals["expense"], 2)
        summary[month] = {
            "income": income,
            "expense": expense,
            "net": round(income - expense, 2),
        }
    return summary


if __name__ == "__main__":
    transactions = load_transactions()

    print("--- Spend by Category ---")
    for cat, total in spend_by_category(transactions).items():
        print(f"  {cat:15s} ${total:,.2f}")

    print("\n--- Monthly Income vs. Expense ---")
    for month, vals in monthly_summary(transactions).items():
        print(f"  {month}: income ${vals['income']:,.2f} | expense ${vals['expense']:,.2f} | net ${vals['net']:,.2f}")
