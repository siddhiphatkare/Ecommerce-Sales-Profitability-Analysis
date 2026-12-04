
"""Compare delivered-order profitability across the recorded discount levels."""
import pandas as pd
from pathlib import Path

# Start with the cleaned CSV
project = Path(__file__).resolve().parent.parent

file_path = (
    project / "data" / "processed"
    / "ecommerce_sales_cleaned.csv"
)

df = pd.read_csv(file_path)

# Stick to delivered orders
delivered = df[
    df["Order_Status"] == "Delivered"
].copy()

print("===== DATASET OVERVIEW =====")
print("Total Records:", len(df))
print("Delivered Orders:", len(delivered))


# Discounts are fractions, so 0.20 means 20%
delivered["Discount_Percent"] = (
    delivered["Discount"] * 100
).round(2)

print("\n===== AVAILABLE DISCOUNT LEVELS =====")

print(
    sorted(delivered["Discount_Percent"].unique())
)


# Add up orders and financials by discount
discount_summary = (
    delivered.groupby("Discount_Percent")
    .agg(
        Total_Orders=("Order_ID", "count"),
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum"),
        Loss_Making_Orders=(
            "Profit",
            lambda values: (values < 0).sum()
        )
    )
    .reset_index()
    .sort_values("Discount_Percent")
)


# Compare weighted margin and loss rate
discount_summary["Profit_Margin_%"] = (
    discount_summary["Total_Profit"]
    / discount_summary["Total_Revenue"] * 100
)

discount_summary["Loss_Rate_%"] = (
    discount_summary["Loss_Making_Orders"]
    / discount_summary["Total_Orders"] * 100
)

print("\n===== DISCOUNT PROFITABILITY ANALYSIS =====")

print(
    discount_summary.round(2).to_string(index=False)
)


# Do the discount groups tie back to the baseline?
assert len(delivered) == 6273

assert (
    discount_summary["Total_Orders"].sum()
    == 6273
)

assert (
    discount_summary["Loss_Making_Orders"].sum()
    == 843
)

assert abs(
    discount_summary["Total_Revenue"].sum()
    - 3308169.75
) < 0.05

assert abs(
    discount_summary["Total_Profit"].sum()
    - 909034.36
) < 0.05

print("\nAll validation checks passed!")


# Save the discount summary
output_folder = project / "reports" / "tables"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = (
    output_folder / "discount_profitability.csv"
)

discount_summary.to_csv(
    output_file,
    index=False
)

print("\nReport saved:", output_file)
print("Discount analysis completed successfully!")
