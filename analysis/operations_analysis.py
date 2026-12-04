"""Summarize order statuses, status shares, and delivered-order shipping."""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "data" / "processed" / "ecommerce_sales_cleaned.csv"
OUTPUT = PROJECT / "reports" / "tables"
OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)

# Count every order when comparing statuses
status = (
    df.groupby("Order_Status", dropna=False)
    .agg(
        Orders=("Order_ID", "count"),
        Recorded_Revenue=("Revenue", "sum"),
        Recorded_Profit=("Profit", "sum"),
    )
    .reset_index()
)
status["Share_of_All_Orders_%"] = status["Orders"] / len(df) * 100
print("\n===== ORDER STATUS SUMMARY (ALL RECORDS) =====")
print(status.round(2).to_string(index=False))

# These shares use all orders in each category
category_status = pd.crosstab(df["Category"], df["Order_Status"])
for name in ("Delivered", "Returned", "Cancelled", "Processing"):
    if name not in category_status.columns:
        category_status[name] = 0

category_status["Total_Orders"] = category_status[
    ["Delivered", "Returned", "Cancelled", "Processing"]
].sum(axis=1)
category_status["Returned_Share_%"] = (
    category_status["Returned"] / category_status["Total_Orders"] * 100
)
category_status["Cancelled_Share_%"] = (
    category_status["Cancelled"] / category_status["Total_Orders"] * 100
)
category_status = category_status.reset_index()
category_status = category_status.sort_values("Returned_Share_%", ascending=False)
print("\n===== ORDER STATUS SHARES BY CATEGORY =====")
print(category_status.round(2).to_string(index=False))

# Compare shipping on delivered orders only
delivered = df.loc[df["Order_Status"] == "Delivered"].copy()
shipping = (
    delivered.groupby("Shipping_Method", dropna=False)
    .agg(
        Delivered_Orders=("Order_ID", "count"),
        Mean_Shipping_Days=("Shipping_Days", "mean"),
        Median_Shipping_Days=("Shipping_Days", "median"),
        Mean_Recorded_Shipping_Cost=("Shipping_Cost", "mean"),
    )
    .reset_index()
    .sort_values("Mean_Shipping_Days")
)
print("\n===== SHIPPING PERFORMANCE (DELIVERED ONLY) =====")
print(shipping.round(2).to_string(index=False))

# Check both counts against the baseline
assert len(df) == 10000
assert status["Orders"].sum() == len(df)
assert category_status["Total_Orders"].sum() == len(df)
assert shipping["Delivered_Orders"].sum() == 6273
assert int(status.loc[status["Order_Status"] == "Returned", "Orders"].iloc[0]) == 1857
assert int(status.loc[status["Order_Status"] == "Cancelled", "Orders"].iloc[0]) == 908

status.to_csv(OUTPUT / "order_status_summary.csv", index=False)
category_status.to_csv(OUTPUT / "category_status_shares.csv", index=False)
shipping.to_csv(OUTPUT / "shipping_performance.csv", index=False)
print("\nPASS: Status, category and shipping record counts reconcile.")
print("Saved three operational summary CSVs.")
