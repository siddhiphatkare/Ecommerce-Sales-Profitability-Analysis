"""Summarize delivered-order performance by region and country."""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "data" / "processed" / "ecommerce_sales_cleaned.csv"
OUTPUT = PROJECT / "reports" / "tables"
OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)
delivered = df.loc[df["Order_Status"] == "Delivered"].copy()


def summarize_geography(column):
    summary = (
        delivered.groupby(column, dropna=False)
        .agg(
            Delivered_Orders=("Order_ID", "count"),
            Delivered_Revenue=("Revenue", "sum"),
            Delivered_Profit=("Profit", "sum"),
            Loss_Making_Orders=("Profit", lambda values: (values < 0).sum()),
        )
        .reset_index()
    )
    summary["Profit_Margin_%"] = (
        summary["Delivered_Profit"] / summary["Delivered_Revenue"] * 100
    )
    summary["Revenue_Share_%"] = (
        summary["Delivered_Revenue"] / delivered["Revenue"].sum() * 100
    )
    summary["Loss_Rate_%"] = (
        summary["Loss_Making_Orders"] / summary["Delivered_Orders"] * 100
    )
    # Do the regional totals match the delivered orders?
    assert summary["Delivered_Orders"].sum() == len(delivered)
    assert abs(summary["Delivered_Revenue"].sum() - delivered["Revenue"].sum()) < 0.05
    assert abs(summary["Delivered_Profit"].sum() - delivered["Profit"].sum()) < 0.05
    return summary.sort_values("Delivered_Revenue", ascending=False)


region = summarize_geography("Region")
country = summarize_geography("Country")

print("\n===== REGIONAL PERFORMANCE: DELIVERED ORDERS =====")
print(region.round(2).to_string(index=False))
print("\n===== COUNTRY PERFORMANCE: TOP 15 BY REVENUE =====")
print(country.head(15).round(2).to_string(index=False))

assert len(delivered) == 6273, "Delivered order count changed. Check source and filter."
assert abs(delivered["Revenue"].sum() - 3308169.75) < 0.05
assert abs(delivered["Profit"].sum() - 909034.36) < 0.05

region.to_csv(OUTPUT / "regional_performance.csv", index=False)
country.to_csv(OUTPUT / "country_performance.csv", index=False)
print("\nPASS: Regional and country totals reconcile with delivered orders.")
print("Saved regional_performance.csv and country_performance.csv")
