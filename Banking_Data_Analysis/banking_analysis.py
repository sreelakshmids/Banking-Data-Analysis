import pandas as pd

# Load transactions
df = pd.read_csv("transactions.csv")

# Spending by category
category_summary = df.groupby("Category")["Amount"].sum()

# Monthly savings trend
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period("M")
monthly_summary = df.groupby("Month")["Amount"].sum()

print("Spending by Category:")
print(category_summary)

print("\nMonthly Spending Trend:")
print(monthly_summary)
