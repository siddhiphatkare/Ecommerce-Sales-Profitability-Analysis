
"""Summarize yearly and monthly performance for delivered orders."""
import pandas as pd
from pathlib import Path

# Load the cleaned CSV and check the dates
project = Path(__file__).resolve().parent.parent

file_path = (
    project / "data" / "processed"
    / "ecommerce_sales_cleaned.csv"
)

df = pd.read_csv(file_path)

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="%Y-%m-%d",
    errors="raise"
)

# Use delivered orders for sales trends
delivered = df[
    df["Order_Status"] == "Delivered"
].copy()

print("===== DATASET OVERVIEW =====")
print("Total Records:", len(df))
print("Delivered Orders:", len(delivered))


# Compare annual totals, growth, and margin
delivered["Order_Year"] = (
    delivered["Order_Date"].dt.year
)

yearly = (
    delivered.groupby("Order_Year")
    .agg(
        Total_Orders=("Order_ID", "count"),
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Order_Year")
)

yearly["Revenue_Growth_%"] = (
    yearly["Total_Revenue"]
    .pct_change() * 100
)

yearly["Profit_Margin_%"] = (
    yearly["Total_Profit"]
    / yearly["Total_Revenue"] * 100
)

print("\n===== YEARLY SALES PERFORMANCE =====")
print(yearly.round(2).to_string(index=False))


# Roll up delivered orders by month
delivered["Order_Month"] = (
    delivered["Order_Date"]
    .dt.to_period("M")
    .dt.to_timestamp()
)

monthly = (
    delivered.groupby("Order_Month")
    .agg(
        Total_Orders=("Order_ID", "count"),
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Order_Month")
)

monthly["Profit_Margin_%"] = (
    monthly["Total_Profit"]
    / monthly["Total_Revenue"] * 100
)

print("\n===== MONTHLY PERFORMANCE (LAST 12 MONTHS) =====")
print(
    monthly.tail(12)
    .round(2)
    .to_string(index=False)
)


# Do both sets of totals match the baseline?
assert len(delivered) == 6273

assert abs(
    yearly["Total_Revenue"].sum() - 3308169.75
) < 0.05

assert abs(
    monthly["Total_Profit"].sum() - 909034.36
) < 0.05

assert (
    yearly["Total_Orders"].sum()
    == monthly["Total_Orders"].sum()
    == 6273
)

print("\nAll validation checks passed!")


# Save the yearly and monthly summaries
output_folder = project / "reports" / "tables"
output_folder.mkdir(parents=True, exist_ok=True)

yearly.to_csv(
    output_folder / "yearly_sales_summary.csv",
    index=False
)

monthly.to_csv(
    output_folder / "monthly_sales_summary.csv",
    index=False,
    date_format="%Y-%m-%d"
)

print("\nYearly and monthly reports saved!")
