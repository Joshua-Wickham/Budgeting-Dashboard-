"""
reconcile.py

Matches bank statement transactions against the internal ledger by
transaction ID, then classifies each one:

  - MATCHED           : same ID, same amount on both sides
  - AMOUNT_MISMATCH   : same ID on both sides, but amounts differ
  - MISSING_IN_LEDGER : on the bank statement, not recorded in the ledger
  - MISSING_IN_BANK   : in the ledger, hasn't cleared the bank yet
  - DUPLICATE_IN_LEDGER : same ID appears more than once in the ledger

This is the core logic behind any bank/credit card reconciliation —
catching unrecorded transactions, typos, and duplicates before they
throw off the books.
"""

import csv
from collections import defaultdict

AMOUNT_TOLERANCE = 0.01  # treat differences under a cent as a match


def load_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def index_by_id(rows):
    """Groups rows by transaction id, since duplicates are possible."""
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["id"]].append(row)
    return grouped


def reconcile(bank_rows, ledger_rows):
    bank_by_id = index_by_id(bank_rows)
    ledger_by_id = index_by_id(ledger_rows)

    all_ids = set(bank_by_id.keys()) | set(ledger_by_id.keys())
    results = []

    for txn_id in sorted(all_ids):
        bank_entries = bank_by_id.get(txn_id, [])
        ledger_entries = ledger_by_id.get(txn_id, [])

        if len(ledger_entries) > 1:
            results.append({
                "id": txn_id,
                "status": "DUPLICATE_IN_LEDGER",
                "detail": f"{len(ledger_entries)} entries in ledger, expected 1",
            })
            continue

        if bank_entries and not ledger_entries:
            results.append({
                "id": txn_id,
                "status": "MISSING_IN_LEDGER",
                "detail": f"${float(bank_entries[0]['amount']):,.2f} on bank statement, not recorded in ledger",
            })
            continue

        if ledger_entries and not bank_entries:
            results.append({
                "id": txn_id,
                "status": "MISSING_IN_BANK",
                "detail": f"${float(ledger_entries[0]['amount']):,.2f} in ledger, hasn't cleared the bank yet",
            })
            continue

        bank_amt = float(bank_entries[0]["amount"])
        ledger_amt = float(ledger_entries[0]["amount"])

        if abs(bank_amt - ledger_amt) > AMOUNT_TOLERANCE:
            results.append({
                "id": txn_id,
                "status": "AMOUNT_MISMATCH",
                "detail": f"bank ${bank_amt:,.2f} vs ledger ${ledger_amt:,.2f}",
            })
        else:
            results.append({
                "id": txn_id,
                "status": "MATCHED",
                "detail": f"${bank_amt:,.2f}",
            })

    return results


if __name__ == "__main__":
    bank_rows = load_csv("data/bank_statement.csv")
    ledger_rows = load_csv("data/ledger.csv")

    results = reconcile(bank_rows, ledger_rows)

    exceptions = [r for r in results if r["status"] != "MATCHED"]
    print(f"Reconciled {len(results)} transaction IDs: {len(results) - len(exceptions)} matched, {len(exceptions)} need review\n")

    for r in exceptions:
        print(f"  [{r['status']}] {r['id']}: {r['detail']}")
