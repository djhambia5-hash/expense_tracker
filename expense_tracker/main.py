from colorama import Fore, Style, init
init(autoreset=True)

from storage import init_file
from tracker import (
    add_entry,
    get_summary,
    monthly_summary,
    view_records,
    category_summary,
    plot_expenses
)

# 📂 Predefined Categories
EXPENSE_CATEGORIES = ["Food", "Transport", "Shopping", "Bills"]
INCOME_CATEGORIES = ["Salary", "Freelance", "Business"]


# 🎯 Category Selection Function
def select_category(entry_type):
    if entry_type == "expense":
        categories = EXPENSE_CATEGORIES
    else:
        categories = INCOME_CATEGORIES

    while True:
        print("\nSelect Category:")
        for i, cat in enumerate(categories, 1):
            print(f"{i}. {cat}")

        try:
            choice = int(input("Choose category number: "))

            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            else:
                print("❌ Invalid choice! Please select a valid number.\n")

        except ValueError:
            print("❌ Please enter a number only.\n")


# 📋 Menu UI
def menu():
    print(Fore.CYAN + "\n" + "="*35)
    print(Fore.YELLOW + "      💰 Expense Tracker")
    print(Fore.CYAN + "="*35)

    print(Fore.GREEN + "1. Add Income")
    print(Fore.RED + "2. Add Expense")
    print("3. View All Records")
    print("4. View Summary")
    print("5. Monthly Summary")
    print("6. Category Summary")
    print("7. Show Expense Chart")
    print(Fore.MAGENTA + "8. Exit")

    print(Fore.CYAN + "="*35)


# 🚀 Main Function
def main():
    init_file()

    while True:
        menu()
        choice = input("Choose option: ")

        if choice == "1":
            category = select_category("income")
            try:
                amount = float(input("Enter amount: "))
                add_entry("income", category, amount)
            except:
                print("Invalid amount!")

        elif choice == "2":
            category = select_category("expense")
            try:
                amount = float(input("Enter amount: "))
                add_entry("expense", category, amount)
            except:
                print("Invalid amount!")

        elif choice == "3":
            view_records()

        elif choice == "4":
            income, expense, balance = get_summary()
            print(f"\nIncome: {income}")
            print(f"Expense: {expense}")
            print(f"Balance: {balance}")

        elif choice == "5":
            month = input("Enter month (YYYY-MM): ")
            total = monthly_summary(month)
            print(f"Total for {month}: {total}")

        elif choice == "6":
            category_summary()

        elif choice == "7":
            plot_expenses()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


# ▶️ Run App
if __name__ == "__main__":
    main()