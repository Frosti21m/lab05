import logging

from expense_manager import ExpenseManager, InvalidExpenseDataError


logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def get_positive_float(prompt):
    while True:
        user_input = input(prompt)

        try:
            value = float(user_input)
            if value <= 0:
                logging.warning("Amount must be greater than 0.")
            else:
                return value
        except ValueError:
            logging.warning("Invalid input. Please enter a number.")


def main():
    manager = ExpenseManager("data/expenses.json")

    while True:
        print("\n=== Expense Journal ===")
        print("1. Add expense")
        print("2. Show all expenses")
        print("3. Sum by category")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            category = input("Enter category: ").strip()
            amount = get_positive_float("Enter amount: ")
            description = input("Enter description: ").strip()

            try:
                manager.add_expense(category, amount, description)
            except InvalidExpenseDataError as error:
                logging.error(error)

        elif choice == "2":
            try:
                manager.show_expenses()
            except InvalidExpenseDataError as error:
                logging.error(error)

        elif choice == "3":
            try:
                manager.sum_by_category()
            except InvalidExpenseDataError as error:
                logging.error(error)

        elif choice == "4":
            logging.info("Goodbye!")
            break

        else:
            logging.warning("Invalid option. Try again.")


if __name__ == "__main__":
    main()