
"""Check order identifiers, dates, financial formulas, and status totals."""
import pandas as pd
from pathlib import Path

# Start with the raw data
file_path = Path(__file__).resolve().parent / "data" / "raw" / "ecommerce_sales_dataset.csv"

df = pd.read_csv(file_path, low_memory=False)

print("\n===== ORDER ID VALIDATION =====")

# Do we have one row per order?
total_rows = len(df)
unique_orders = df["Order_ID"].nunique()
duplicate_order_ids = df["Order_ID"].duplicated().sum()

print("Total Rows:", total_rows)
print("Unique Order IDs:", unique_orders)
print("Repeated Order IDs:", duplicate_order_ids)

print("\n===== DATE VALIDATION =====")

# Parse dates as-is
parsed_dates = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# How many dates failed to parse?
invalid_dates = parsed_dates.isna().sum()

print("Invalid Dates:", invalid_dates)

# Do the year and month match the date?
valid_dates = parsed_dates.notna()

year_mismatch = (
    df.loc[valid_dates, "Year"]
    != parsed_dates.loc[valid_dates].dt.year
).sum()

month_mismatch = (
    df.loc[valid_dates, "Month"]
    != parsed_dates.loc[valid_dates].dt.month
).sum()

print("Year Mismatches:", year_mismatch)
print("Month Mismatches:", month_mismatch)

# Check the date range
print("Earliest Order:", parsed_dates.min())
print("Latest Order:", parsed_dates.max())

print("\n===== ORDER STATUS DISTRIBUTION =====")

print(df["Order_Status"].value_counts().to_string())

print("\nValidation checks completed!")


# Sanity-check the financial fields

print("\n===== FINANCIAL COLUMN RANGES =====")

financial_columns = [
    "Unit_Price", "Quantity", "Discount",
    "Revenue", "Cost", "Profit",
    "Profit_Margin_%", "Shipping_Cost"
]

print(
    df[financial_columns]
    .agg(["min", "max"])
    .round(2)
    .to_string()
)

print("\n===== DISCOUNT VALUES =====")

print(
    sorted(df["Discount"].dropna().unique())[:20]
)

# Ignore differences within rounding tolerance
def count_mismatches(actual, expected):
    difference = (actual - expected).abs()
    return int((difference > 0.05).sum())


print("\n===== REVENUE VALIDATION =====")

gross_amount = df["Unit_Price"] * df["Quantity"]

# Try both ways of reading the discount
revenue_fraction = gross_amount * (
    1 - df["Discount"]
)

revenue_percentage = gross_amount * (
    1 - df["Discount"] / 100
)

print(
    "Mismatches (discount as fraction):",
    count_mismatches(df["Revenue"], revenue_fraction)
)

print(
    "Mismatches (discount as percentage):",
    count_mismatches(df["Revenue"], revenue_percentage)
)


print("\n===== PROFIT VALIDATION =====")

profit_without_shipping = (
    df["Revenue"] - df["Cost"]
)

profit_with_shipping = (
    df["Revenue"] - df["Cost"]
    - df["Shipping_Cost"]
)

print(
    "Mismatches (Revenue - Cost):",
    count_mismatches(df["Profit"], profit_without_shipping)
)

print(
    "Mismatches (Revenue - Cost - Shipping):",
    count_mismatches(df["Profit"], profit_with_shipping)
)


print("\n===== PROFIT MARGIN VALIDATION =====")

valid_revenue = df["Revenue"] != 0

calculated_margin = (
    df.loc[valid_revenue, "Profit"]
    / df.loc[valid_revenue, "Revenue"]
) * 100

print(
    "Zero Revenue Records:",
    int((~valid_revenue).sum())
)

print(
    "Profit Margin Mismatches:",
    count_mismatches(
        df.loc[valid_revenue, "Profit_Margin_%"],
        calculated_margin
    )
)

print("\n===== FINANCIAL VALIDATION COMPLETE =====")


# Compare recorded sales and losses by status

print("\n===== FINANCIAL SUMMARY BY ORDER STATUS =====")

status_summary = df.groupby("Order_Status").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Revenue=("Revenue", "mean")
)

status_summary["Profit_Margin_%"] = (
    status_summary["Total_Profit"]
    / status_summary["Total_Revenue"] * 100
)

print(status_summary.round(2).to_string())

print("\n===== POSITIVE REVENUE BY STATUS =====")

positive_revenue = df[df["Revenue"] > 0]

print(
    positive_revenue["Order_Status"]
    .value_counts()
    .to_string()
)

print("\n===== LOSS-MAKING ORDERS BY STATUS =====")

loss_orders = df[df["Profit"] < 0]

print(
    loss_orders["Order_Status"]
    .value_counts()
    .to_string()
)

print("\n===== STATUS VALIDATION COMPLETE =====")
