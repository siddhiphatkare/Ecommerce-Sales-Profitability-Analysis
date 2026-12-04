"""Shared data validation and reporting helpers for follow-up analyses.

Reads the existing cleaned CSV and writes outputs under reports/tables/.
"""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "data" / "processed" / "ecommerce_sales_cleaned.csv"
OUTPUT = PROJECT / "reports" / "tables"

REQUIRED = {
    "Order_ID", "Order_Date", "Year", "Category", "Sub_Category", "Product_Name",
    "Quantity", "Unit_Price", "Discount", "Revenue", "Cost", "Profit", "Order_Status",
}


def load_verified_delivered():
    """Load cleaned orders and verify the expected dataset before analysis."""
    if not INPUT.exists():
        raise FileNotFoundError(f"Cleaned CSV not found: {INPUT}\nRun from your existing project folder; do not move the raw dataset.")
    df = pd.read_csv(INPUT)
    absent = sorted(REQUIRED.difference(df.columns))
    if absent:
        raise ValueError(f"Missing expected columns: {absent}")
    for c in ["Quantity", "Unit_Price", "Discount", "Revenue", "Cost", "Profit", "Year"]:
        df[c] = pd.to_numeric(df[c], errors="raise")
    if len(df) != 10000 or df["Order_ID"].nunique(dropna=False) != 10000:
        raise AssertionError("Expected 10,000 rows and 10,000 unique order IDs. Check CSV version.")
    delivered = df.loc[df["Order_Status"] == "Delivered"].copy()
    checks = {
        "Delivered orders": (len(delivered), 6273, 0),
        "Delivered revenue": (delivered["Revenue"].sum(), 3308169.75, 0.05),
        "Delivered profit": (delivered["Profit"].sum(), 909034.36, 0.05),
        "Loss-making delivered orders": (int((delivered["Profit"] < 0).sum()), 843, 0),
    }
    for label, (actual, expected, tolerance) in checks.items():
        if abs(actual - expected) > tolerance:
            raise AssertionError(f"{label}: got {actual}, expected {expected}. Check CSV/version/filter.")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    print("PASS: baseline checks: 10,000 orders; 6,273 delivered; 843 loss orders;")
    print("      delivered revenue 3,308,169.75; delivered profit 909,034.36.")
    return delivered


def grouped_metrics(data, by):
    """Aggregate order and financial metrics, including two distinct loss measures."""
    d = data.copy()
    d["IsLoss"] = (d["Profit"] < 0).astype(int)
    d["LossMagnitude"] = d["Profit"].where(d["Profit"] < 0, 0).abs()
    d["IsDeepDiscount"] = (d["Discount"] >= 0.50).astype(int)
    out = d.groupby(by, dropna=False, observed=True).agg(
        DeliveredOrders=("Order_ID", "count"),
        LossMakingOrders=("IsLoss", "sum"),
        DeepDiscountOrders=("IsDeepDiscount", "sum"),
        AverageDiscount=("Discount", "mean"),
        Revenue=("Revenue", "sum"),
        Cost=("Cost", "sum"),
        NetProfit=("Profit", "sum"),
        LossMagnitude=("LossMagnitude", "sum"),
    ).reset_index()
    out["LossRatePct"] = 100 * out["LossMakingOrders"] / out["DeliveredOrders"]
    out["WeightedMarginPct"] = 100 * out["NetProfit"] / out["Revenue"].replace(0, float("nan"))
    out["AverageDiscountPct"] = 100 * out.pop("AverageDiscount")
    return out


def save_csv(frame, name):
    destination = OUTPUT / name
    frame.to_csv(destination, index=False, float_format="%.4f")
    print(f"Saved: {destination}")
