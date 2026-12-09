import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"
expenses = []


# LOAD EXPENSES
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    row["amount"] = float(row["amount"])
                    row.setdefault("date", "Not Recorded")
                    expenses.append(row)
                except (ValueError, KeyError):
                    continue


# SAVE EXPENSES
def save_expenses():
    with open(FILE_NAME, "w", newline="") as file:
        fields = ["date", "amount", "category", "description"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(expenses)


# ADD EXPENSE
def add_expense():
    try:
        amount = float(input("Enter Amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter Category: ").strip()
        description = input("Enter Description: ").strip()

        if not category or not description:
            print("Category and Description cannot be empty!")
            return

        expense = {
            "date": str(date.today()),
            "amount": amount,
            "category": category,
            "description": description
        }

        expenses.append(expense)
        save_expenses()

        print("Expense Added Successfully!")

    except ValueError:
        print("Please enter a valid amount!")


# VIEW ALL EXPENSES
def view_expenses():
    if not expenses:
        print("No Expenses Found!")
        return

    print("\n===== ALL EXPENSES =====")

    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense No: {i}")
        print("Date:", expense["date"])
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])


# TOTAL EXPENSES
def total_expenses():
    total = sum(item["amount"] for item in expenses)
    print("Total Expenses:", total)


# CATEGORY-WISE ANALYSIS
def category_analysis():
    categories = {}

    for item in expenses:
        category = item["category"]
        categories[category] = categories.get(category, 0) + item["amount"]

    if not categories:
        print("No Expenses Found!")
        return

    print("\n===== CATEGORY ANALYSIS =====")

    for category, amount in categories.items():
        print(category, ":", amount)


# HIGHEST EXPENSE
def highest_expense():
    if not expenses:
        print("No Expenses Found!")
        return

    highest = max(expenses, key=lambda x: x["amount"])

    print("Highest Expense:", highest["amount"])
    print("Category:", highest["category"])
    print("Description:", highest["description"])


# SEARCH EXPENSE
def search_expense():
    keyword = input("Enter Category to Search: ").strip().lower()

    found = False

    for item in expenses:
        if keyword in item["category"].lower():
            print(item)
            found = True

    if not found:
        print("No Matching Expense Found!")


# DELETE EXPENSE
def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("Enter Expense Number to Delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses()
            print("Deleted Successfully:", removed["description"])
        else:
            print("Invalid Expense Number!")

    except ValueError:
        print("Please enter a valid number!")


# MAIN PROGRAM
load_expenses()

while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Show Total Expenses")
    print("4. Category-wise Analysis")
    print("5. Highest Expense")
    print("6. Search Expense")
    print("7. Delete Expense")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        category_analysis()

    elif choice == "5":
        highest_expense()

    elif choice == "6":
        search_expense()

    elif choice == "7":
        delete_expense()

    elif choice == "8":
        save_expenses()
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid Choice! Please try again.")