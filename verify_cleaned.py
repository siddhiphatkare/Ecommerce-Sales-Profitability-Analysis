
"""Confirm cleaning preserved the source shape and financial values."""
import pandas as pd
from pathlib import Path

project = Path(__file__).resolve().parent

raw_path = project / "data" / "raw" / "ecommerce_sales_dataset.csv"
clean_path = project / "data" / "processed" / "ecommerce_sales_cleaned.csv"

raw = pd.read_csv(raw_path)
clean = pd.read_csv(clean_path)

print("\n===== DATA VERIFICATION =====")

print("Original Rows:", len(raw))
print("Cleaned Rows:", len(clean))

print("Original Columns:", len(raw.columns))
print("Cleaned Columns:", len(clean.columns))

assert raw.shape == clean.shape, "Dataset shape changed!"

assert clean["Order_ID"].is_unique, "Duplicate Order IDs found!"

missing = clean.isnull().sum().sum()
print("Missing Values:", missing)

assert missing == 0, "Missing values found!"

financial_cols = [
    "Revenue", "Cost", "Profit",
    "Unit_Price", "Quantity", "Discount"
]

for col in financial_cols:
    assert (
        (raw[col] - clean[col]).abs() < 0.000001
    ).all(), f"{col} values changed!"

print("Financial Values: Unchanged")

dates = pd.to_datetime(
    clean["Order_Date"],
    format="%Y-%m-%d",
    errors="raise"
)

print("Date Format: Valid")
print("Earliest Order:", dates.min().date())
print("Latest Order:", dates.max().date())

print("\nALL DATA VERIFICATION CHECKS PASSED!")

