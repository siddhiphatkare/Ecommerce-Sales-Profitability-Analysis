"""Write a descriptive EDA draft with verified totals and interpretation limits."""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "data" / "processed" / "ecommerce_sales_cleaned.csv"
DOCS = PROJECT / "docs"
DOCS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(INPUT)
delivered = df.loc[df["Order_Status"] == "Delivered"].copy()

# Check the baseline before writing up findings
assert len(df) == 10000
assert len(delivered) == 6273
assert abs(delivered["Revenue"].sum() - 3308169.75) < 0.05
assert abs(delivered["Profit"].sum() - 909034.36) < 0.05

category = delivered.groupby("Category").agg(
    Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Orders=("Order_ID", "count")
)
category["Margin"] = category["Profit"] / category["Revenue"] * 100
leader_revenue = category.sort_values("Revenue", ascending=False).iloc[0]
leader_revenue_name = category["Revenue"].idxmax()
lowest_margin_name = category["Margin"].idxmin()
lowest_margin = category.loc[lowest_margin_name, "Margin"]

region = delivered.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
region_name = region.index[0]
region_revenue = region.iloc[0]

status = df["Order_Status"].value_counts()
returned = int(status.get("Returned", 0))
cancelled = int(status.get("Cancelled", 0))

losses = int((delivered["Profit"] < 0).sum())

report = f"""# Python EDA Findings — Descriptive Draft

**Project:** E-Commerce Sales & Profitability Analysis  
**Data:** {len(df):,} order records; {len(delivered):,} delivered records  
**Currency:** Not verified; amounts shown as recorded in the dataset.

## Verified baseline
- Delivered-order revenue: {delivered['Revenue'].sum():,.2f}
- Delivered-order profit: {delivered['Profit'].sum():,.2f}
- Delivered-order margin: {delivered['Profit'].sum()/delivered['Revenue'].sum()*100:.2f}%
- Delivered orders with negative recorded profit: {losses:,} ({losses/len(delivered)*100:.2f}%)

## Observations to investigate
1. **Revenue concentration:** {leader_revenue_name} has the highest delivered-order revenue ({leader_revenue['Revenue']:,.2f}), accounting for {leader_revenue['Revenue']/delivered['Revenue'].sum()*100:.2f}% of delivered revenue.
2. **Category margin:** {lowest_margin_name} has the lowest delivered-order profit margin ({lowest_margin:.2f}%). Examine costs and discount composition before recommending action.
3. **Regional contribution:** {region_name} generates the highest delivered-order revenue ({region_revenue:,.2f}). Do not infer causes from this ranking alone.
4. **Order statuses:** {returned:,} orders are marked Returned ({returned/len(df)*100:.2f}% of all records) and {cancelled:,} are marked Cancelled ({cancelled/len(df)*100:.2f}%). These are status shares, not refund amounts or measured losses.

## Interpretation and validation rules
- The dataset has positive recorded revenue for Returned and Cancelled statuses. Financial KPIs above use Delivered only.
- Profit equals Revenue minus Cost in the verified dataset; Shipping_Cost is separate and its inclusion in Cost is unknown.
- Correlation between discounts and losses does not establish causation.
- Confirm categorical definitions, currency, regional mapping, and the synthetic/educational nature of the source before external publication.
- Cross-check any figures selected for the final report against SQL and Excel.

## Recommendations — research questions, NOT approved conclusions
1. Which product-level costs/discounts explain the lowest-margin category?
2. Which categories account for returned/cancelled status shares, and is reliable refund information available?
3. Is revenue concentration creating an operational or commercial exposure worth investigating?

Write the **three final evidence-based management recommendations** only after the relevant analyses and limitations have been reviewed.
"""

output = DOCS / "EDA_Findings_Draft.md"
output.write_text(report, encoding="utf-8")
print("\n===== EDA SUMMARY =====")
print(f"Top revenue category: {leader_revenue_name}")
print(f"Lowest margin category: {lowest_margin_name} ({lowest_margin:.2f}%)")
print(f"Top revenue region: {region_name}")
print(f"Delivered orders with negative profit: {losses}")
print("\nPASS: Baseline checks match verified delivered-order KPIs.")
print("Draft report saved to:", output)
