
import csv
from datetime import datetime


# Function 1: Get and validate date
def get_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date! Please try again.")


# Function 2: Get category
def get_category():
    while True:
        category = input("Enter category: ").strip()

        if category:
            return category
        else:
            print("Category cannot be empty!")


# Function 3: Get and validate amount
def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount

        except ValueError:
            print("Please enter a valid number.")


# Function 4: Add an expense
def add_expense():
    date = get_date()
    category = get_category()
    amount = get_amount()

    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    return expense


# Function 5: Calculate category totals
def calculate_totals(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    return totals


# Function 6: Save expenses to CSV
def save_expenses(expenses):
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)


# Main Program
def main():
    expenses = []

    print("===== EXPENSE TRACKER =====")

    while True:
        expense = add_expense()
        expenses.append(expense)

        print("Expense added successfully!")

        choice = input("Add another expense? (yes/no): ").lower()

        if choice != "yes":
            break

    print("\n===== TOTAL SPENDING =====")

    totals = calculate_totals(expenses)

    for category, amount in totals.items():
        print(f"{category}: Rs. {amount:.2f}")

    save_expenses(expenses)

    print("\nExpenses saved to expenses.csv")


main()
