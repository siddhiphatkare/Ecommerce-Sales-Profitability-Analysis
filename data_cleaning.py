
"""Clean the raw orders and write the processed CSV used by the analyses."""
import pandas as pd
from pathlib import Path

# Find the source and output paths
project_folder = Path(__file__).resolve().parent

raw_file = (
    project_folder
    / "data"
    / "raw"
    / "ecommerce_sales_dataset.csv"
)

processed_folder = project_folder / "data" / "processed"

# Make the output folder if needed
processed_folder.mkdir(parents=True, exist_ok=True)

# Check the shape and blanks before cleaning
df = pd.read_csv(raw_file, low_memory=False)

print("===== BEFORE CLEANING =====")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())

# Strip extra spaces from text
text_columns = df.select_dtypes(
    include=["object", "string"]
).columns

whitespace_fixes = 0

for col in text_columns:
    original = df[col].astype("string")
    cleaned = original.str.strip()

    whitespace_fixes += int(
        (original != cleaned).sum()
    )

    df[col] = cleaned

# Stop if a date fails to parse
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="%Y-%m-%d",
    errors="raise"
)

# Check row count, unique IDs, and blanks before saving
assert len(df) == 10000, "Unexpected row count!"
assert df["Order_ID"].is_unique, "Duplicate Order IDs!"
assert df.isnull().sum().sum() == 0, "Missing values found!"

# Save in the format the analysis scripts expect
output_file = (
    processed_folder / "ecommerce_sales_cleaned.csv"
)

df.to_csv(
    output_file,
    index=False,
    date_format="%Y-%m-%d"
)

print("\n===== AFTER CLEANING =====")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Whitespace Fixes:", whitespace_fixes)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Order Date Type:", df["Order_Date"].dtype)

print("\nCleaned dataset saved successfully!")
print("Saved to:", output_file)
