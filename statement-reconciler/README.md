# Bank/Credit Card Statement Reconciler

A Python project that reconciles a bank statement against an internal
ledger — the core process behind any monthly bank reconciliation:
matching transactions on both sides, catching what's missing, flagging
amount mismatches, and identifying duplicate entries before books are
closed for the period.

## What it does

1. **`generate_data.py`** — Creates two sample datasets from the same
   underlying activity:
   - `data/bank_statement.csv` — transactions as reported by the bank
   - `data/ledger.csv` — the internal record of those transactions

   The two are seeded to diverge in four realistic ways: a transaction
   missing from the ledger, one that hasn't cleared the bank yet, an
   amount typo, and a duplicate entry.

2. **`reconcile.py`** — Matches transactions by ID and classifies each:
   - `MATCHED` — same ID, same amount on both sides
   - `AMOUNT_MISMATCH` — same ID, but amounts differ
   - `MISSING_IN_LEDGER` — on the bank statement, not yet recorded
   - `MISSING_IN_BANK` — recorded, but hasn't cleared the bank
   - `DUPLICATE_IN_LEDGER` — the same ID recorded more than once

3. **`report.py`** — Runs the full reconciliation and produces:
   - `output/reconciliation_report.csv` — every transaction with its
     status, exceptions listed first
   - A printed summary: match rate and exception counts by type

## Concepts this demonstrates

- **Bank reconciliation** — the standard process of tying an internal
  ledger to an external statement
- **Exception handling & audit trail** — every discrepancy is
  classified and traceable, not just flagged as "doesn't match"
- **Documentation accuracy** — the report format is built to hand off
  for review, the same way a reconciliation exception list would be

## How to run it

```bash
python generate_data.py   # create sample bank statement + ledger
python reconcile.py       # print exceptions to console
python report.py          # full report: CSV + summary
```

Requires Python 3.7+ and the standard library only — no dependencies
to install.

## Example output

```
--- Reconciliation Summary ---
Total transaction IDs:     36
Matched:                   32 (88.9%)
AMOUNT_MISMATCH:            1
MISSING_IN_LEDGER:          1
MISSING_IN_BANK:            1
DUPLICATE_IN_LEDGER:        1
```

## Notes

All data in `data/bank_statement.csv` and `data/ledger.csv` is randomly
generated for demonstration purposes.
