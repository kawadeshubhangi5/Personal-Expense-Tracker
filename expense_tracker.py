# personal expense tracker 

import csv

expenses = []

def save_expenses():
     with open("expenses.csv","w",newline="") as file:

          writer = csv.DictWriter(
               file,
               fieldnames=["amount","category","description"]
          )

          writer.writeheader()

          writer.writerows(expenses)

     print("Expenses saved successfully!")

def load_expenses():
     try:
          with open("expenses.csv","r",newline ="") as file:
               reader = csv.DictReader(file)

               for row in reader:
                    row ["amount"] = float(row["amount"])
                    expenses.append(row)
          print("Previous expenses loaded successfully!")

     except FileNotFoundError:
          print("No previous expense file found. ")


print("===== PERSONAL EXPENSE TRACKER =====")

load_expenses()

while True:
     try:
          amount = float(input("Enter Expense Amount:  "))
     except ValueError:
          print("Please enter a valid number! ")
          continue

     category = input("Enter Expense Category:  ")

     description = input("Enter Expense Description:  ")

     expense = {
          "amount": amount,
          "category": category,
          "description": description
     }

     expenses.append(expense)

     print("Expense Added Successfully !")
     choice = input("Add another expense? (yes/no): ")

     if choice == "no":
          break

save_expenses()

print("\n===== ALL EXPENSES =====")

for expense in expenses:
          print(expense)

total = 0

for expense in expenses:
     total = total + expense["amount"]
print(" \nTotal Expenses : ",total)


category_totals = {}

for expense in expenses:
     category = expense["category"]
     amount = expense["amount"]

     if category in category_totals:
          category_totals[category] += amount
     else:
          category_totals[category] = amount

print("\n===== CATEGORY-WISE EXPENSES =====")

for category, amount in category_totals.items():

     print(category , ":", amount)


if len(expenses) > 0:
     highest_expense = max(
          expenses,
          key=lambda x: x["amount"]
     )

     print("\n===== HIGHEST EXPENSE =====")

     print("Category :",highest_expense["category"])

     print("Amount :", highest_expense["amount"])

else: 
     print("No expense availabel.")


