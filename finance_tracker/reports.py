from collections import defaultdict


def monthly_report(expenses):

    print("\n--- MONTHLY REPORT ---")

    total = sum(
        expense["amount"]
        for expense in expenses
    )

    print(f"Total Expenses: ₹{total:.2f}")


def category_breakdown(expenses):

    print("\n--- CATEGORY BREAKDOWN ---")

    categories = defaultdict(float)

    for expense in expenses:
        categories[
            expense["category"]
        ] += expense["amount"]

    for category, amount in categories.items():

        print(
            f"{category:<15} ₹{amount:.2f}"
        )


def statistics(expenses):

    print("\n--- STATISTICS ---")

    if not expenses:
        print("No expenses available.")
        return

    total = sum(
        expense["amount"]
        for expense in expenses
    )

    highest = max(
        expense["amount"]
        for expense in expenses
    )

    lowest = min(
        expense["amount"]
        for expense in expenses
    )

    average = total / len(expenses)

    print(f"Total Expenses : ₹{total:.2f}")
    print(f"Average Expense: ₹{average:.2f}")
    print(f"Highest Expense: ₹{highest:.2f}")
    print(f"Lowest Expense : ₹{lowest:.2f}")