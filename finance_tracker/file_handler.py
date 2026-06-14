import json
import os

DATA_FILE = "data/expenses.json"


def load_expenses():
    try:
        if not os.path.exists(DATA_FILE):
            return []

        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except Exception as e:
        print(f"Error loading data: {e}")
        return []


def save_expenses(expenses):
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(expenses, file, indent=4)

    except Exception as e:
        print(f"Error saving data: {e}") 