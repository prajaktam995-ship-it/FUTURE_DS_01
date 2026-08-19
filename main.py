import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("superstore.xls")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

# Sales trend
df.groupby("Month")["Sales"].sum().plot(kind="line", title="Sales Trend")
plt.xticks(rotation=45)
plt.show()

# Top 10 products
df.groupby("Product Name")["Sales"].sum().sort_values().tail(10).plot(kind="barh", title="Top 10 Products")
plt.show()

# Category sales
df.groupby("Category")["Sales"].sum().plot(kind="bar", title="Category-wise Sales")
plt.show()

# Region profit
df.groupby("Region")["Profit"].sum().plot(kind="bar", title="Region-wise Profit")
plt.show()

top_product = df.groupby("Product Name")["Sales"].sum().idxmax()
top_category = df.groupby("Category")["Sales"].sum().idxmax()
best_region = df.groupby("Region")["Profit"].sum().idxmax()

report = f"""SUPERSTORE SALES ANALYSIS

Total Sales: ${df["Sales"].sum():,.2f}
Total Profit: ${df["Profit"].sum():,.2f}

Top Selling Product: {top_product}
Best Sales Category: {top_category}
Most Profitable Region: {best_region}

Recommendations:
1. Focus on high-selling products.
2. Invest in the best-performing category.
3. Improve profit in low-performing regions.
"""

with open("README.md", "w") as file:
    file.write(report)

print("Report created successfully!")
