
"""Summarize delivered-order revenue and profit by product category."""
import pandas as pd
from pathlib import Path

# Find the cleaned CSV
project = Path(__file__).resolve().parent.parent

file_path = (
    project / "data" / "processed"
    / "ecommerce_sales_cleaned.csv"
)

# Stick to delivered orders
df = pd.read_csv(file_path)

print("\n===== DATASET LOADED =====")
print("Total Records:", len(df))

delivered = df[
    df["Order_Status"] == "Delivered"
].copy()

print("Delivered Orders:", len(delivered))

# Compare category totals, margins, and sales shares
category_analysis = (
    delivered.groupby("Category")
    .agg(
        Total_Orders=("Order_ID", "count"),
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
)

category_analysis["Profit_Margin_%"] = (
    category_analysis["Total_Profit"]
    / category_analysis["Total_Revenue"] * 100
)

total_revenue = delivered["Revenue"].sum()

category_analysis["Revenue_Share_%"] = (
    category_analysis["Total_Revenue"]
    / total_revenue * 100
)

category_analysis = category_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n===== CATEGORY PERFORMANCE =====")

print(
    category_analysis.round(2).to_string(index=False)
)

# Do the category totals match the baseline?
assert len(delivered) == 6273

assert abs(
    delivered["Revenue"].sum() - 3308169.75
) < 0.05

assert abs(
    delivered["Profit"].sum() - 909034.36
) < 0.05

print("\nValidation Passed!")
print("Category analysis completed successfully.")
