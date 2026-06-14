from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.reports import (
    monthly_report,
    category_breakdown,
    statistics
)
from finance_tracker.utils import (
    validate_amount,
    validate_text
)


class FinanceTracker:

    def __init__(self):
        self.manager = ExpenseManager()

    def add_expense(self):

        print("\n--- ADD EXPENSE ---")

        amount = input("Amount: ")

        if not validate_amount(amount):
            print("Invalid amount!")
            return

        category = input("Category: ")

        if not validate_text(category):
            print("Category cannot be empty!")
            return

        description = input("Description: ")

        expense = Expense(
            amount,
            category,
            description
        )

        self.manager.add_expense(expense)

        print("✅ Expense Added Successfully!")

    def view_expenses(self):

        expenses = self.manager.get_all_expenses()

        print("\n--- ALL EXPENSES ---")

        if not expenses:
            print("No expenses found.")
            return

        for expense in expenses:

            print("-" * 50)

            print(
                f"Date: {expense['date']}"
            )

            print(
                f"Amount: ₹{expense['amount']}"
            )

            print(
                f"Category: {expense['category']}"
            )

            print(
                f"Description: {expense['description']}"
            )

    def run(self):

        while True:

            print("\n" + "=" * 50)
            print("PERSONAL FINANCE TRACKER")
            print("=" * 50)

            print("1. Add Expense")
            print("2. View Expenses")
            print("3. Monthly Report")
            print("4. Category Breakdown")
            print("5. Statistics")
            print("0. Exit")

            choice = input(
                "\nEnter Choice: "
            )

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                monthly_report(
                    self.manager.get_all_expenses()
                )

            elif choice == "4":
                category_breakdown(
                    self.manager.get_all_expenses()
                )

            elif choice == "5":
                statistics(
                    self.manager.get_all_expenses()
                )

            elif choice == "0":
                print(
                    "\nThank you for using Finance Tracker!"
                )
                break

            else:
                print("Invalid Choice!")