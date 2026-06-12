import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"D:\Document\Thiranex\RetailSalesAnalysisProject\sales.csv",
    encoding="latin1"
)
print("First 5 Records")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

# Total Sales
total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)

# Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category")
print(category_sales)

# Visualization
plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

print("Retail Analysis Completed Successfully")