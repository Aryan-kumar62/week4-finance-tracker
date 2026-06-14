from datetime import datetime


class Expense:
    def __init__(self, amount, category, description, date=None):
        self.amount = float(amount)
        self.category = category.title()
        self.description = description.title()

        if date:
            self.date = date
        else:
            self.date = datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @staticmethod
    def from_dict(data):
        return Expense(
            data["amount"],
            data["category"],
            data["description"],
            data["date"]
        )