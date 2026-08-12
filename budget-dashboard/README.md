# Budget Dashboard

A Python project that builds a personal budget dashboard from raw
transaction data — the kind of category-spend and monthly trend
reporting you'd normally build in Excel or Power BI, done here in
pandas-free, dependency-light Python + matplotlib.

## What it does

1. **`generate_data.py`** — Creates 6 months of sample transactions
   (income + expenses across 8 categories: Rent, Groceries, Utilities,
   Transportation, Dining Out, Subscriptions, Insurance, Entertainment),
   written to `data/transactions.csv`.

2. **`analyze.py`** — Aggregates the raw transactions into:
   - Total spend by category
   - Monthly income vs. expense vs. net

3. **`dashboard.py`** — Turns the analysis into visuals and a clean
   summary file:
   - `output/spend_by_category.png` — horizontal bar chart of total
     spend per category
   - `output/monthly_trend.png` — line chart of income vs. expense
     over time
   - `output/monthly_summary.csv` — the underlying numbers behind the
     trend chart

## Concepts this demonstrates

- **Budget/expense categorization** — grouping raw transactions into
  meaningful spend categories
- **Trend reporting** — month-over-month income, expense, and net
  tracking, the basis of a monthly financial review
- **Data visualization for financial reporting** — translating raw
  numbers into charts a manager or client could read at a glance

## How to run it

```bash
pip install matplotlib

python generate_data.py   # create sample transactions
python analyze.py         # print category + monthly summaries to console
python dashboard.py       # generate charts + summary CSV in output/
```

## Example output

```
--- Spend by Category ---
  Rent            $7,200.00
  Groceries       $2,292.34
  Transportation  $870.98
  Dining Out      $797.94
  Utilities       $732.46
  Insurance       $600.00
  Entertainment   $366.18
  Subscriptions   $244.97
```

## Notes

All data in `data/transactions.csv` is randomly generated for
demonstration purposes.
