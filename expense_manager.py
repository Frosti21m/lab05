import json
import logging
from pathlib import Path


class InvalidExpenseDataError(Exception):
    """Raised when expense data is invalid."""


class ExpenseManager:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load_expenses(self):
        if not self.file_path.exists():
            logging.warning("Expenses file does not exist. Creating empty list.")
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise InvalidExpenseDataError("JSON file must contain a list.")

            return data

        except json.JSONDecodeError:
            logging.error("Invalid JSON format in expenses file.")
            raise InvalidExpenseDataError("Invalid JSON format.")

    def save_expenses(self, expenses):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4, ensure_ascii=False)

    def add_expense(self, category, amount, description):
        if not category.strip():
            raise InvalidExpenseDataError("Category cannot be empty.")

        if amount <= 0:
            raise InvalidExpenseDataError("Amount must be greater than 0.")

        expense = {
            "category": category,
            "amount": amount,
            "description": description
        }

        expenses = self.load_expenses()
        expenses.append(expense)
        self.save_expenses(expenses)
        logging.info("Expense added successfully.")

    def show_expenses(self):
        expenses = self.load_expenses()

        if not expenses:
            logging.info("No expenses found.")
            return

        logging.info("All expenses:")
        for index, expense in enumerate(expenses, start=1):
            logging.info(
                "%s. Category: %s | Amount: %.2f | Description: %s",
                index,
                expense["category"],
                expense["amount"],
                expense["description"]
            )

    def sum_by_category(self):
        expenses = self.load_expenses()
        summary = {}

        for expense in expenses:
            category = expense["category"]
            amount = expense["amount"]

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

        logging.info("Sum by category:")
        for category, total in summary.items():
            logging.info("%s: %.2f", category, total)

        return summary