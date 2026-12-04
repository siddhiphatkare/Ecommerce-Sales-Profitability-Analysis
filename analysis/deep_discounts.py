
"""Break down loss patterns among delivered orders with deep discounts."""
import pandas as pd
from utils import load_verified_delivered, grouped_metrics, save_csv

orders = load_verified_delivered()
labels = ["00-<10%", "10-<20%", "20-<30%", "30-<40%", "40-<50%", "50%+"]
orders["DiscountBand"] = pd.cut(
    orders["Discount"], bins=[0, .10, .20, .30, .40, .50, float("inf")],
    labels=labels, right=False, include_lowest=True,
)
if orders["DiscountBand"].isna().any():
    raise ValueError("Unexpected negative/invalid Discount value; inspect raw values.")

band = grouped_metrics(orders, ["DiscountBand"])
band["DiscountBand"] = band["DiscountBand"].astype(str)
band["BandOrder"] = band["DiscountBand"].map({label: i for i, label in enumerate(labels)})
band = band.sort_values("BandOrder").drop(columns="BandOrder")
assert band["DeliveredOrders"].sum() == 6273
assert band["LossMakingOrders"].sum() == 843

deep = orders.loc[orders["Discount"] >= .50].copy()
deep_count = len(deep)
deep_losses = int((deep["Profit"] < 0).sum())
assert (deep_count, deep_losses) == (540, 465), (deep_count, deep_losses)
assert abs(deep["Profit"].sum() / deep["Revenue"].sum() * 100 - (-19.13)) < .10

by_category = grouped_metrics(deep, ["Category"]).sort_values(
    ["LossMagnitude", "LossMakingOrders"], ascending=False
)
by_product = grouped_metrics(deep, ["Category", "Sub_Category", "Product_Name"]).sort_values(
    ["LossMagnitude", "LossMakingOrders"], ascending=False
)
assert by_category["DeliveredOrders"].sum() == 540
assert by_category["LossMakingOrders"].sum() == 465
assert by_product["DeliveredOrders"].sum() == 540
assert by_product["LossMakingOrders"].sum() == 465

print("\n=== DISCOUNT BAND COMPARISON ===")
print(band[["DiscountBand", "DeliveredOrders", "LossMakingOrders", "LossRatePct", "WeightedMarginPct"]].round(2).to_string(index=False))
print("\n=== 50%+ DISCOUNT: CATEGORY LOSS MAGNITUDE ===")
print(by_category[["Category", "DeliveredOrders", "LossMakingOrders", "NetProfit", "LossMagnitude"]].round(2).to_string(index=False))
print("\n=== 50%+ DISCOUNT: TOP 10 PRODUCTS BY LOSS MAGNITUDE ===")
print(by_product[["Category", "Product_Name", "DeliveredOrders", "LossMakingOrders", "NetProfit", "LossMagnitude"]].head(10).round(2).to_string(index=False))

save_csv(band, "followup_discount_bands.csv")
save_csv(by_category, "followup_deep_discount_categories.csv")
save_csv(by_product, "followup_deep_discount_products.csv")
print("PASS: all 540 high-discount delivered orders and 465 losses are accounted for.")
