"""Summarize delivered-order revenue, profit, and losses by product."""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "data" / "processed" / "ecommerce_sales_cleaned.csv"
OUTPUT = PROJECT / "reports" / "tables"
OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)
delivered = df.loc[df["Order_Status"] == "Delivered"].copy()

# Keep category and subcategory since product names can repeat
delivered["Is_Loss"] = delivered["Profit"] < 0
product = (
    delivered.groupby(["Category", "Sub_Category", "Product_Name"], dropna=False)
    .agg(
        Delivered_Orders=("Order_ID", "count"),
        Units_Sold=("Quantity", "sum"),
        Delivered_Revenue=("Revenue", "sum"),
        Delivered_Profit=("Profit", "sum"),
        Loss_Making_Orders=("Is_Loss", "sum"),
    )
    .reset_index()
)
product["Profit_Margin_%"] = (
    product["Delivered_Profit"] / product["Delivered_Revenue"] * 100
)
product["Loss_Rate_%"] = (
    product["Loss_Making_Orders"] / product["Delivered_Orders"] * 100
)

print("\n===== TOP 10 PRODUCTS BY DELIVERED REVENUE =====")
print(product.nlargest(10, "Delivered_Revenue").round(2).to_string(index=False))
print("\n===== TOP 10 PRODUCTS BY DELIVERED PROFIT =====")
print(product.nlargest(10, "Delivered_Profit").round(2).to_string(index=False))

# Use 20 orders as a rough cutoff for comparing loss rates
MIN_ORDERS = 20
large_enough = product.loc[product["Delivered_Orders"] >= MIN_ORDERS]
print(f"\n===== HIGHEST LOSS RATES: PRODUCTS WITH >= {MIN_ORDERS} DELIVERED ORDERS =====")
if large_enough.empty:
    print("No products meet the sample-size threshold; do not rank small groups.")
else:
    print(large_enough.nlargest(10, "Loss_Rate_%").round(2).to_string(index=False))

assert product["Delivered_Orders"].sum() == 6273
assert product["Loss_Making_Orders"].sum() == 843
assert abs(product["Delivered_Revenue"].sum() - 3308169.75) < 0.05
assert abs(product["Delivered_Profit"].sum() - 909034.36) < 0.05

product.sort_values("Delivered_Revenue", ascending=False).to_csv(
    OUTPUT / "product_performance.csv", index=False
)
print("\nPASS: Product groups reconcile to delivered-order totals.")
print("Saved product_performance.csv")
