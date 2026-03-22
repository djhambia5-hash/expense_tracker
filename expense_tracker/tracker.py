from storage import add_record, read_records
from datetime import datetime
import matplotlib.pyplot as plt


# ➕ Add Entry
def add_entry(entry_type, category, amount):
    date = datetime.now().strftime("%Y-%m-%d")
    add_record([date, entry_type, category, amount])
    print("✅ Entry added successfully!")


# 📋 View All Records (with category clearly shown)
def view_records():
    records = read_records()

    if not records:
        print("No records found.")
        return

    print("\n" + "=" * 60)
    print(f"{'Date':<12} {'Type':<10} {'Category':<15} {'Amount':<10}")
    print("=" * 60)

    for r in records:
        print(f"{r['date']:<12} {r['type']:<10} {r['category']:<15} {r['amount']:<10}")


# 📊 Overall Summary
def get_summary():
    records = read_records()

    income = 0
    expense = 0

    for r in records:
        if r["type"] == "income":
            income += float(r["amount"])
        else:
            expense += float(r["amount"])

    balance = income - expense
    return income, expense, balance


# 📅 Monthly Summary
def monthly_summary(month):
    records = read_records()
    total = 0

    for r in records:
        if r["date"].startswith(month):
            total += float(r["amount"])

    return total


# 📂 Category-wise Summary (🔥 important feature)
def category_summary():
    records = read_records()
    categories = {}

    for r in records:
        cat = r["category"]
        amt = float(r["amount"])

        categories[cat] = categories.get(cat, 0) + amt

    print("\n==== Category-wise Summary ====")
    for cat, amt in categories.items():
        print(f"{cat}: {amt}")


# 📈 Optional Chart (Expense only)
def plot_expenses():
    records = read_records()
    categories = {}

    for r in records:
        if r["type"] == "expense":
            cat = r["category"]
            amt = float(r["amount"])
            categories[cat] = categories.get(cat, 0) + amt

    if not categories:
        print("No expense data to plot.")
        return

    plt.bar(categories.keys(), categories.values())
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.savefig("expense_chart.png")
    plt.show()