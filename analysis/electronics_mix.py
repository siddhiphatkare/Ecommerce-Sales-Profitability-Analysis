
"""Measure Electronics revenue and profit contribution over time."""
import pandas as pd
from utils import load_verified_delivered, save_csv

orders = load_verified_delivered()
orders["Year"] = orders["Year"].astype(int)

all_years = orders.groupby("Year").agg(
    DeliveredOrders=("Order_ID", "count"),
    TotalDeliveredRevenue=("Revenue", "sum"),
    TotalDeliveredProfit=("Profit", "sum"),
)
elec = orders.loc[orders["Category"] == "Electronics"].groupby("Year").agg(
    ElectronicsOrders=("Order_ID", "count"),
    ElectronicsRevenue=("Revenue", "sum"),
    ElectronicsProfit=("Profit", "sum"),
)
years = all_years.join(elec, how="left").fillna(0)
years["OtherCategoryRevenue"] = years["TotalDeliveredRevenue"] - years["ElectronicsRevenue"]
years["OtherCategoryProfit"] = years["TotalDeliveredProfit"] - years["ElectronicsProfit"]
years["ElectronicsRevenueSharePct"] = 100 * years["ElectronicsRevenue"] / years["TotalDeliveredRevenue"]
years["ElectronicsProfitSharePct"] = 100 * years["ElectronicsProfit"] / years["TotalDeliveredProfit"].replace(0, float("nan"))
years["ElectronicsMarginPct"] = 100 * years["ElectronicsProfit"] / years["ElectronicsRevenue"].replace(0, float("nan"))
years["OtherCategoriesMarginPct"] = 100 * years["OtherCategoryProfit"] / years["OtherCategoryRevenue"].replace(0, float("nan"))

EXPECTED_YEARS = {
    2021: (554, 311964.07, 91660.34),
    2022: (1659, 819483.87, 223215.97),
    2023: (2793, 1452387.73, 403630.33),
    2024: (1267, 724334.08, 190527.72),
}
assert set(years.index) == set(EXPECTED_YEARS)
for year, (expected_orders, expected_rev, expected_profit) in EXPECTED_YEARS.items():
    row = years.loc[year]
    assert row["DeliveredOrders"] == expected_orders, f"{year}: unexpected delivered count"
    assert abs(row["TotalDeliveredRevenue"] - expected_rev) < .05, f"{year}: revenue mismatch"
    assert abs(row["TotalDeliveredProfit"] - expected_profit) < .05, f"{year}: profit mismatch"
assert abs(years["ElectronicsRevenue"].sum() - 2114286.81) < .05
assert abs(years["ElectronicsProfit"].sum() - 585610.36) < .05
assert years["DeliveredOrders"].sum() == 6273

print("\n=== YEARLY DELIVERED REVENUE AND ELECTRONICS SHARE ===")
print(years.reset_index()[["Year", "DeliveredOrders", "TotalDeliveredRevenue", "ElectronicsRevenue", "ElectronicsRevenueSharePct", "ElectronicsMarginPct", "OtherCategoriesMarginPct"]].round(2).to_string(index=False))
print("\n=== OVERALL ELECTRONICS DEPENDENCE ===")
print(f"Electronics revenue: {years['ElectronicsRevenue'].sum():,.2f}")
print(f"Electronics share: {100 * years['ElectronicsRevenue'].sum() / years['TotalDeliveredRevenue'].sum():.2f}%")
print(f"Electronics profit: {years['ElectronicsProfit'].sum():,.2f}")
print("NOTE: Year-to-year movement is descriptive only; synthetic data and incomplete final month.")

save_csv(years.reset_index(), "followup_electronics_by_year.csv")
print("PASS: 2021–2024 totals reconcile to monthly_sales_summary.csv baselines.")
