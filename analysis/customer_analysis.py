
"""Compare delivered-order metrics across customer segments."""
import pandas as pd
from pathlib import Path

# Use delivered orders for the financials
project = Path(__file__).resolve().parent.parent

file_path = (
    project / "data" / "processed"
    / "ecommerce_sales_cleaned.csv"
)

df = pd.read_csv(file_path)

delivered = df[
    df["Order_Status"] == "Delivered"
].copy()

print("\n===== DATASET OVERVIEW =====")
print("Total Records:", len(df))
print("Delivered Orders:", len(delivered))


# Does anyone show up in multiple segments?
segment_counts = (
    df.groupby("Customer_ID")["Customer_Segment"]
    .nunique()
)

customers_multiple_segments = int(
    (segment_counts > 1).sum()
)

print("\n===== CUSTOMER SEGMENT VALIDATION =====")
print(
    "Customers appearing in multiple segments:",
    customers_multiple_segments
)

# If segments vary, use the label on each order

# Group delivered orders by segment
customer_summary = (
    delivered.groupby("Customer_Segment")
    .agg(
        Delivered_Orders=("Order_ID", "count"),
        Unique_Customers=("Customer_ID", "nunique"),
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum"),
        Loss_Making_Orders=(
            "Profit",
            lambda x: (x < 0).sum()
        )
    )
    .reset_index()
)


# Compare order value, margin, sales share, and loss rate
customer_summary["Average_Order_Value"] = (
    customer_summary["Total_Revenue"]
    / customer_summary["Delivered_Orders"]
)

customer_summary["Profit_Margin_%"] = (
    customer_summary["Total_Profit"]
    / customer_summary["Total_Revenue"] * 100
)

customer_summary["Revenue_Share_%"] = (
    customer_summary["Total_Revenue"]
    / delivered["Revenue"].sum() * 100
)

customer_summary["Loss_Rate_%"] = (
    customer_summary["Loss_Making_Orders"]
    / customer_summary["Delivered_Orders"] * 100
)

customer_summary = customer_summary.sort_values(
    "Total_Revenue",
    ascending=False
)

print("\n===== CUSTOMER SEGMENT PERFORMANCE =====")
print(
    customer_summary.round(2).to_string(index=False)
)


# Tie segment totals back to the baseline
assert len(delivered) == 6273

assert (
    customer_summary["Delivered_Orders"].sum()
    == 6273
)

assert abs(
    customer_summary["Total_Revenue"].sum()
    - 3308169.75
) < 0.05

assert abs(
    customer_summary["Total_Profit"].sum()
    - 909034.36
) < 0.05

assert (
    customer_summary["Loss_Making_Orders"].sum()
    == 843
)

print("\nAll validation checks passed!")


# Save the segment summary
output_folder = project / "reports" / "tables"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = (
    output_folder / "customer_segment_analysis.csv"
)

customer_summary.to_csv(
    output_file,
    index=False
)

print("\nReport saved:", output_file)
print("Customer analysis completed successfully!")
