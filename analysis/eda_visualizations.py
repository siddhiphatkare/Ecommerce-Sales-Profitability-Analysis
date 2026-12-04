"""Create five charts directly from the cleaned source dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "data" / "processed" / "ecommerce_sales_cleaned.csv"
FIGURES = PROJECT / "reports" / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT, parse_dates=["Order_Date"])
delivered = df.loc[df["Order_Status"] == "Delivered"].copy()
assert len(delivered) == 6273


def save_figure(name):
    plt.tight_layout()
    plt.savefig(FIGURES / name, dpi=170, bbox_inches="tight")
    plt.close()
    print("Saved:", FIGURES / name)


# Compare sales by category
category = delivered.groupby("Category")["Revenue"].sum().sort_values()
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(category.index, category.values)
ax.set_title("Delivered Revenue by Product Category")
ax.set_xlabel("Recorded revenue (millions; currency unspecified)")
ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value / 1_000_000:.1f}"))
ax.grid(axis="x", alpha=0.2)
save_figure("01_category_revenue.png")

# Plot monthly sales in date order
monthly = (
    delivered.assign(Month=delivered["Order_Date"].dt.to_period("M").dt.to_timestamp())
    .groupby("Month")["Revenue"].sum()
    .sort_index()
)
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(monthly.index, monthly.values, marker="o", markersize=2.5)
ax.set_title("Delivered Revenue by Month")
ax.set_ylabel("Recorded revenue (thousands)")
ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value / 1_000:.0f}"))
ax.grid(alpha=0.2)
fig.autofmt_xdate()
save_figure("02_monthly_revenue.png")

# See how loss rate changes by discount
by_discount = (
    delivered.groupby("Discount")
    .agg(Orders=("Order_ID", "count"), Losses=("Profit", lambda x: (x < 0).sum()))
    .reset_index()
)
by_discount["Loss_Rate_%"] = by_discount["Losses"] / by_discount["Orders"] * 100
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(by_discount["Discount"] * 100, by_discount["Loss_Rate_%"], marker="o")
ax.set_title("Loss-Making Delivered-Order Share by Discount Level")
ax.set_xlabel("Discount (%)")
ax.set_ylabel("Orders with negative profit (%)")
ax.grid(alpha=0.2)
save_figure("03_discount_loss_rate.png")

# Compare sales by region
region = delivered.groupby("Region")["Revenue"].sum().sort_values()
fig, ax = plt.subplots(figsize=(9, max(4, len(region) * 0.48)))
ax.barh(region.index, region.values)
ax.set_title("Delivered Revenue by Region")
ax.set_xlabel("Recorded revenue (millions; currency unspecified)")
ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value / 1_000_000:.1f}"))
ax.grid(axis="x", alpha=0.2)
save_figure("04_region_revenue.png")

# Compare median shipping time by method
shipping = delivered.groupby("Shipping_Method")["Shipping_Days"].median().sort_values()
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(shipping.index, shipping.values)
ax.set_title("Median Shipping Days by Method (Delivered Orders)")
ax.set_xlabel("Median days")
ax.grid(axis="x", alpha=0.2)
save_figure("05_shipping_days.png")

print("\nPASS: Five charts generated from delivered-order records.")
