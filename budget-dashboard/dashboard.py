"""
dashboard.py

Builds the visual side of the budget dashboard:
  - output/spend_by_category.png   (bar chart)
  - output/monthly_trend.png       (income vs. expense line chart)
  - output/monthly_summary.csv     (the underlying numbers, for reference)

Run:
    python dashboard.py
"""

import csv
import matplotlib
matplotlib.use("Agg")  # no display needed, just save to file
import matplotlib.pyplot as plt

from analyze import load_transactions, spend_by_category, monthly_summary


def plot_spend_by_category(category_totals, path="output/spend_by_category.png"):
    categories = list(category_totals.keys())
    totals = list(category_totals.values())

    plt.figure(figsize=(8, 5))
    plt.barh(categories, totals, color="#2E5090")
    plt.xlabel("Total Spend ($)")
    plt.title("Spend by Category (6-Month Total)")
    plt.gca().invert_yaxis()  # highest spend at top
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Saved {path}")


def plot_monthly_trend(monthly, path="output/monthly_trend.png"):
    months = list(monthly.keys())
    income = [monthly[m]["income"] for m in months]
    expense = [monthly[m]["expense"] for m in months]

    plt.figure(figsize=(8, 5))
    plt.plot(months, income, marker="o", label="Income", color="#2E8B57")
    plt.plot(months, expense, marker="o", label="Expense", color="#B22222")
    plt.ylabel("Amount ($)")
    plt.title("Monthly Income vs. Expense")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Saved {path}")


def write_monthly_summary_csv(monthly, path="output/monthly_summary.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["month", "income", "expense", "net"])
        for month, vals in monthly.items():
            writer.writerow([month, vals["income"], vals["expense"], vals["net"]])
    print(f"Saved {path}")


if __name__ == "__main__":
    transactions = load_transactions()
    category_totals = spend_by_category(transactions)
    monthly = monthly_summary(transactions)

    plot_spend_by_category(category_totals)
    plot_monthly_trend(monthly)
    write_monthly_summary_csv(monthly)
