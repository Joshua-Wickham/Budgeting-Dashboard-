"""
generate_data.py

Creates two sample datasets that a reconciliation would compare:
  - data/bank_statement.csv : transactions as reported by the bank
  - data/ledger.csv         : the company's/individual's own record of
                               those same transactions

The two are seeded from the same underlying activity, but deliberately
diverge in a few ways to simulate real reconciliation problems:
  - a transaction the bank shows that never made it into the ledger
  - a transaction in the ledger that hasn't cleared the bank yet
  - an amount typo'd in the ledger
  - a duplicate entry

Run:
    python generate_data.py
"""

import csv
import random
from datetime import datetime, timedelta

random.seed(3)

PAYEES = [
    "Amazon", "Shell Gas", "Whole Foods", "Con Edison", "Verizon Wireless",
    "Netflix", "Starbucks", "Home Depot", "Delta Airlines", "Spotify",
]


def random_date(days_back=30):
    return datetime.today() - timedelta(days=random.randint(1, days_back))


def generate_base_transactions(n=35):
    txns = []
    for i in range(1, n + 1):
        txns.append({
            "id": f"TXN{i:04d}",
            "date": random_date().strftime("%Y-%m-%d"),
            "payee": random.choice(PAYEES),
            "amount": round(random.uniform(8, 400), 2),
        })
    return txns


def build_bank_and_ledger(base_txns):
    bank_rows = []
    ledger_rows = []

    for i, txn in enumerate(base_txns):
        # Every transaction appears on the bank statement.
        bank_rows.append(dict(txn))

        if i == 2:
            # Case: missing from ledger entirely (not yet recorded)
            continue
        elif i == 7:
            # Case: amount typo in the ledger
            bad = dict(txn)
            bad["amount"] = round(txn["amount"] + 25.00, 2)
            ledger_rows.append(bad)
        elif i == 15:
            # Case: duplicate entry in the ledger
            ledger_rows.append(dict(txn))
            ledger_rows.append(dict(txn))
        else:
            ledger_rows.append(dict(txn))

    # Case: transaction in the ledger that hasn't cleared the bank yet
    ledger_rows.append({
        "id": "TXN9001",
        "date": datetime.today().strftime("%Y-%m-%d"),
        "payee": "Office Depot",
        "amount": 64.50,
    })

    return bank_rows, ledger_rows


def write_csv(rows, path):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "date", "payee", "amount"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    base = generate_base_transactions()
    bank, ledger = build_bank_and_ledger(base)
    write_csv(bank, "data/bank_statement.csv")
    write_csv(ledger, "data/ledger.csv")
