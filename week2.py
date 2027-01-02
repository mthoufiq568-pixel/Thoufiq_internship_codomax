# Sales Data Analysis Using Python
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# 1. Load the CSV file (keep it in the same folder as this script)
folder = Path(__file__).parent
df = pd.read_csv(folder / "sales_data.csv")
print("First 5 rows:\n", df.head())

# 2. Clean missing values
print("\nMissing values before cleaning:\n", df.isnull().sum())
df["Product"] = df["Product"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
# Fill a missing price with the usual price of that product
df["Price"] = df["Price"].fillna(df.groupby("Product")["Price"].transform("median"))
df["Price"] = df["Price"].fillna(df["Price"].median())
print("\nMissing values after cleaning:\n", df.isnull().sum())

# 3. Analysis
df["Date"] = pd.to_datetime(df["Date"])
df["Sales"] = df["Quantity"] * df["Price"]
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()
top_products = (df[df["Product"] != "Unknown"]
                .groupby("Product")["Sales"].sum()
                .sort_values(ascending=False))
city_sales = (df[df["City"] != "Unknown"]
              .groupby("City")["Sales"].sum()
              .sort_values(ascending=False))

print("\nMonthly Sales:\n", monthly_sales)
print("\nTop Products:\n", top_products)
print("\nSales by City:\n", city_sales)

# 4. Summary of insights
summary = f"""SALES INSIGHTS
Total sales: Rs. {df['Sales'].sum():,.0f}
Best month: {monthly_sales.idxmax()} (Rs. {monthly_sales.max():,.0f})
Weakest month: {monthly_sales.idxmin()} (Rs. {monthly_sales.min():,.0f})
Top product: {top_products.index[0]} (Rs. {top_products.iloc[0]:,.0f})
Top city: {city_sales.index[0]} (Rs. {city_sales.iloc[0]:,.0f})
"""
print("\n" + summary)
(folder / "summary.txt").write_text(summary)

# 5. Chart 1: monthly sales
plt.figure(figsize=(8, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.tight_layout()
plt.savefig(folder / "monthly_sales.png")
plt.show()

# Chart 2: sales by city
plt.figure(figsize=(8, 5))
plt.bar(city_sales.index, city_sales.values)
plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Sales (Rs.)")
plt.tight_layout()
plt.savefig(folder / "city_sales.png")
plt.show()
