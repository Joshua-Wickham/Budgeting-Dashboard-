"""
report.py

Runs the full reconciliation and writes an audit-ready report:
  - output/reconciliation_report.csv : every transaction ID with its
    status and detail, sorted so exceptions are easy to find
  - a printed summary: match rate and counts by exception type

Run:
    python report.py
"""

import csv
from collections import Counter
from reconcile import load_csv, reconcile

STATUS_ORDER = [
    "AMOUNT_MISMATCH",
    "MISSING_IN_LEDGER",
    "MISSING_IN_BANK",
    "DUPLICATE_IN_LEDGER",
    "MATCHED",
]


def write_report(results, path="output/reconciliation_report.csv"):
    results_sorted = sorted(results, key=lambda r: STATUS_ORDER.index(r["status"]))
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "status", "detail"])
        writer.writeheader()
        writer.writerows(results_sorted)
    print(f"Wrote {len(results_sorted)} rows to {path}")


def print_summary(results):
    counts = Counter(r["status"] for r in results)
    total = len(results)
    matched = counts.get("MATCHED", 0)
    match_rate = (matched / total * 100) if total else 0

    print("\n--- Reconciliation Summary ---")
    print(f"Total transaction IDs:     {total}")
    print(f"Matched:                   {matched} ({match_rate:.1f}%)")
    for status in STATUS_ORDER:
        if status == "MATCHED":
            continue
        if counts.get(status):
            print(f"{status + ':':27s} {counts[status]}")


if __name__ == "__main__":
    bank_rows = load_csv("data/bank_statement.csv")
    ledger_rows = load_csv("data/ledger.csv")

    results = reconcile(bank_rows, ledger_rows)
    write_report(results)
    print_summary(results)
