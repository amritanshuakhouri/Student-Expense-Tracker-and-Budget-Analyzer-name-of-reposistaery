"""Campus Cash: a simple student expense tracker."""

from datetime import datetime

CATEGORIES = ["Food", "Travel", "Study", "Other"]


class Record:
    """Stores details shared by records."""

    def __init__(self, description, amount, date):
        self.description = description
        self.__amount = amount
        self.date = date

    def get_amount(self):
        return self.__amount


class Expense(Record):
    """An expense has a category as well as record details."""

    def __init__(self, description, amount, date, category):
        super().__init__(description, amount, date)
        self.category = category

def ask_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount > 0:
                return amount
            print("Enter an amount greater than zero.")
        except ValueError:
            print("Enter a number, like 120.50.")


def ask_date():
    while True:
        date = input("Date (YYYY-MM-DD, Enter for today): ").strip()
        if date == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Use the date format YYYY-MM-DD.")


def ask_category():
    print("Categories:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")
    while True:
        choice = input("Choose 1-4: ").strip()
        if choice in ("1", "2", "3", "4"):
            return CATEGORIES[int(choice) - 1]
        print("Choose a number from 1 to 4.")


def add_expense(expenses):
    description = input("Description: ").strip()
    if description == "":
        print("Description cannot be empty.")
        return
    amount = ask_amount("Amount (Rs): ")
    category = ask_category()
    date = ask_date()
    expenses.append(Expense(description, amount, date, category))
    print("Expense added.")


def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    print("No.  Date        Category  Description               Amount")
    for number, expense in enumerate(expenses, start=1):
        print(f"{number:<5}{expense.date:<12}{expense.category:<10}"
              f"{expense.description:<26}Rs {expense.get_amount():.2f}")


def sort_expenses(expenses):
    """Sort expenses from lowest amount to highest using bubble sort."""
    sorted_expenses = expenses.copy()
    for pass_number in range(len(sorted_expenses)):
        for index in range(len(sorted_expenses) - 1 - pass_number):
            if (sorted_expenses[index].get_amount() >
                    sorted_expenses[index + 1].get_amount()):
                sorted_expenses[index], sorted_expenses[index + 1] = (
                    sorted_expenses[index + 1], sorted_expenses[index]
                )
    print("Expenses from lowest amount to highest:")
    view_expenses(sorted_expenses)


def delete_expense(expenses):
    view_expenses(expenses)
    if len(expenses) == 0:
        return
    try:
        number = int(input("Number to delete (0 to cancel): "))
        if number == 0:
            return
        if 1 <= number <= len(expenses):
            expenses.pop(number - 1)
            print("Expense deleted.")
        else:
            print("That number is not in the list.")
    except ValueError:
        print("Enter a whole number.")


def show_summary(expenses, budget):
    month = datetime.now().strftime("%Y-%m")
    spent = 0
    for expense in expenses:
        if expense.date.startswith(month):
            spent += expense.get_amount()
    print(f"Monthly budget: Rs {budget:.2f}")
    print(f"Spent this month: Rs {spent:.2f}")
    print(f"Remaining: Rs {budget - spent:.2f}")
    if spent > budget:
        print("You are over your budget.")
    elif spent >= budget * 0.8:
        print("Warning: you have used at least 80% of your budget.")
    else:
        print("You are within your budget.")


def show_analysis(expenses):
    if len(expenses) == 0:
        print("No expenses to analyse.")
        return
    totals = {category: 0 for category in CATEGORIES}
    for expense in expenses:
        totals[expense.category] += expense.get_amount()
    print("Spending by category:")
    for category in CATEGORIES:
        amount = totals[category]
        bar = "#" * int(amount / 100)
        print(f"{category:<8} Rs {amount:>8.2f}  {bar}")
    highest = max(totals, key=totals.get)
    print(f"Highest spending category: {highest}")
    print(f"Average expense: Rs {sum(totals.values()) / len(expenses):.2f}")


def set_budget():
    budget = ask_amount("New monthly budget (Rs): ")
    print("Budget updated.")
    return budget


def main():
    expenses = []
    budget = 5000.0
    while True:
        print("\n===== Campus Cash =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Delete expense")
        print("4. Set monthly budget")
        print("5. Monthly summary")
        print("6. Spending analysis")
        print("7. Sort expenses by amount")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            budget = set_budget()
        elif choice == "5":
            show_summary(expenses, budget)
        elif choice == "6":
            show_analysis(expenses)
        elif choice == "7":
            sort_expenses(expenses)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Choose an option from 0 to 7.")


if __name__ == "__main__":
    main()
