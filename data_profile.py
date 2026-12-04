
"""Print a compact profile of the original e-commerce orders dataset."""
import pandas as pd
from pathlib import Path

# Start with the raw CSV
file_path = Path(
    r"E:\E-Commerce Sales & Profitability Analysis\data\raw\ecommerce_sales_dataset.csv"
)


df = pd.read_csv(file_path, low_memory=False)

print("\n===== DATASET OVERVIEW =====")

# How many rows and columns?
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# What fields are available?
print("\n===== COLUMN NAMES =====")
for column in df.columns:
    print(column)

# What types did pandas infer?
print("\n===== DATA TYPES =====")
print(df.dtypes.to_string())

# Any missing values?
print("\n===== MISSING VALUES =====")
print(df.isnull().sum().to_string())

# Any exact duplicate rows?
print("\n===== DUPLICATE ROWS =====")
print("Fully duplicated rows:", df.duplicated().sum())

# Quick look at the first three rows
print("\n===== FIRST 3 ROWS =====")
preview_columns = [
    "Order_ID",
    "Order_Date",
    "Category",
    "Revenue",
    "Profit"
]
available_columns = [
    col for col in preview_columns if col in df.columns
]
print(df[available_columns].head(3).to_string(index=False))

print("\nData profiling completed successfully!")
