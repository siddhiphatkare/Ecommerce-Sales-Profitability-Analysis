
"""Compare Home & Kitchen products by losses, margins, and sample size."""
from utils import load_verified_delivered, grouped_metrics, save_csv

orders = load_verified_delivered()
home = orders.loc[orders["Category"] == "Home & Kitchen"].copy()
assert len(home) == 1246
assert int((home["Profit"] < 0).sum()) == 180
assert abs(home["Revenue"].sum() - 560218.27) < 0.05
assert abs(home["Profit"].sum() - 147550.88) < 0.05

product = grouped_metrics(home, ["Sub_Category", "Product_Name"])
assert product["DeliveredOrders"].sum() == 1246
assert product["LossMakingOrders"].sum() == 180
assert abs(product["Revenue"].sum() - 560218.27) < .05
assert abs(product["NetProfit"].sum() - 147550.88) < .05

by_loss_magnitude = product.sort_values(
    ["LossMagnitude", "LossMakingOrders"], ascending=False
)
# Use a rough sample cutoff when comparing rates
MIN_ORDERS = 20
by_margin_sampled = product.loc[product["DeliveredOrders"] >= MIN_ORDERS].sort_values(
    ["WeightedMarginPct", "DeliveredOrders"], ascending=[True, False]
)

print("\n=== HOME & KITCHEN BASELINE ===")
print(f"Delivered orders: {len(home):,} | Loss-making orders: {(home['Profit'] < 0).sum():,}")
print(f"Revenue: {home['Revenue'].sum():,.2f} | Net profit: {home['Profit'].sum():,.2f}")
print("\n=== TOP 10 PRODUCTS BY LOSS MAGNITUDE ===")
print(by_loss_magnitude[["Sub_Category", "Product_Name", "DeliveredOrders", "LossMakingOrders", "DeepDiscountOrders", "NetProfit", "LossMagnitude"]].head(10).round(2).to_string(index=False))
print(f"\n=== LOWEST MARGINS: AT LEAST {MIN_ORDERS} DELIVERED ORDERS ===")
if by_margin_sampled.empty:
    print("None meet the sample threshold; examine full CSV without ranking sparse rates.")
else:
    print(by_margin_sampled[["Product_Name", "DeliveredOrders", "WeightedMarginPct", "LossRatePct", "AverageDiscountPct"]].head(10).round(2).to_string(index=False))

save_csv(by_loss_magnitude, "followup_home_kitchen_products.csv")
save_csv(by_margin_sampled, "followup_home_kitchen_sampled_margins.csv")
print("PASS: product results reconcile to 1,246 Home & Kitchen delivered orders.")
