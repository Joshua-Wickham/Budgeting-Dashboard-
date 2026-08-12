"""
generate_data.py

Creates sample monthly transaction data (expenses + income) across common
budget categories, written to data/transactions.csv. Simulates six months
of activity so the dashboard has enough history to show trends.

Run:
    python generate_data.py
"""

import csv
import random
from datetime import datetime, timedelta

random.seed(11)

EXPENSE_CATEGORIES = {
    "Rent": (1200, 1200),
    "Groceries": (250, 450),
    "Utilities": (80, 180),
    "Transportation": (60, 220),
    "Dining Out": (40, 250),
    "Subscriptions": (20, 60),
    "Insurance": (100, 100),
    "Entertainment": (20, 150),
}

INCOME_CATEGORIES = {
    "Paycheck": (1800, 2200),
}

MONTHS_BACK = 6


def month_starts(n=MONTHS_BACK):
    today = datetime.today().replace(day=1)
    months = []
    for i in range(n):
        m = today.month - i
        y = today.year
        while m <= 0:
            m += 12
            y -= 1
        months.append(datetime(y, m, 1))
    return list(reversed(months))


def random_day_in_month(month_start):
    day = random.randint(1, 27)
    return month_start.replace(day=day)


def generate_transactions():
    rows = []
    tx_id = 1
    for month_start in month_starts():
        # income: two paychecks per month
        for _ in range(2):
            amt = round(random.uniform(*INCOME_CATEGORIES["Paycheck"]), 2)
            date = random_day_in_month(month_start)
            rows.append({
                "transaction_id": f"TX{tx_id:04d}",
                "date": date.strftime("%Y-%m-%d"),
                "category": "Paycheck",
                "type": "Income",
                "amount": amt,
            })
            tx_id += 1

        # expenses: a handful of transactions per category per month
        for category, (low, high) in EXPENSE_CATEGORIES.items():
            count = 1 if category in ("Rent", "Insurance") else random.randint(1, 4)
            for _ in range(count):
                amt = round(random.uniform(low, high) / count, 2)
                date = random_day_in_month(month_start)
                rows.append({
                    "transaction_id": f"TX{tx_id:04d}",
                    "date": date.strftime("%Y-%m-%d"),
                    "category": category,
                    "type": "Expense",
                    "amount": amt,
                })
                tx_id += 1

    rows.sort(key=lambda r: r["date"])
    return rows


def write_csv(rows, path="data/transactions.csv"):
    fieldnames = ["transaction_id", "date", "category", "type", "amount"]
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} transactions to {path}")


if __name__ == "__main__":
    transactions = generate_transactions()
    write_csv(transactions)
