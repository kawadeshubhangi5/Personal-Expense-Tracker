import pandas as pd
import matplotlib.pyplot as plt

# LOAD EXPENSE DATA
df = pd.read_csv("expenses.csv")

df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df.dropna(subset=["amount"])

# 1. CATEGORY-WISE ANALYSIS
category_data = df.groupby("category")["amount"].sum()

print("\n===== CATEGORY-WISE EXPENSE =====")
print(category_data)

# 2. MONTHLY EXPENSE ANALYSIS
valid_dates = df.dropna(subset=["date"]).copy()

if not valid_dates.empty:
    valid_dates["month"] = valid_dates["date"].dt.to_period("M").astype(str)
    monthly_data = valid_dates.groupby("month")["amount"].sum()

    print("\n===== MONTHLY EXPENSE ANALYSIS =====")
    print(monthly_data)

    # MONTHLY BAR CHART
    monthly_data.plot(kind="bar", figsize=(8, 5))
    plt.title("Monthly Expense Analysis")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.tight_layout()
    plt.show()
else:
    print("\nNo valid dates available for monthly analysis.")

# 3. BUDGET MANAGEMENT
print("\n===== MONTHLY BUDGET MANAGEMENT =====")

try:
    budget = float(input("Enter Your Monthly Budget: "))

    if budget <= 0:
        print("Budget must be greater than zero!")

    elif not valid_dates.empty:
        current_month = pd.Timestamp.today().to_period("M")

        current_expenses = valid_dates[
            valid_dates["date"].dt.to_period("M") == current_month
        ]["amount"].sum()

        print("Your Monthly Budget:", budget)
        print("Your Current Month Expense:", current_expenses)
        print("Remaining Budget:", budget - current_expenses)

        if current_expenses > budget:
            print("ALERT! You have exceeded your budget!")

        elif current_expenses == budget:
            print("You have used your complete budget!")

        else:
            print("Good! You are within your budget.")

    else:
        print("No valid expense dates available.")

except ValueError:
    print("Please enter a valid budget amount!")

# 4. CATEGORY BAR CHART
category_data.plot(kind="bar", figsize=(8, 5))
plt.title("Category-wise Expenses")
plt.xlabel("Categories")
plt.ylabel("Amount (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. CATEGORY PIE CHART
category_data.plot(kind="pie", autopct="%1.1f%%", figsize=(7, 7))
plt.title("Expense Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()