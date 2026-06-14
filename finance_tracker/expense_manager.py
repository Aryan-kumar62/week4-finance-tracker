from finance_tracker.file_handler import (
    load_expenses,
    save_expenses
)


class ExpenseManager:

    def __init__(self):
        self.expenses = load_expenses()

    def add_expense(self, expense):
        self.expenses.append(expense.to_dict())
        save_expenses(self.expenses)

    def get_all_expenses(self):
        return self.expenses

    def total_expense(self):
        return sum(
            expense["amount"]
            for expense in self.expenses
        )