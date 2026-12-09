# Business Requirements for Ecommerce Sales and Profitability

This case study uses 10,000 synthetic ecommerce orders from 2021 to 2024. The aim is to identify where recorded profit comes from and which products or orders warrant a closer look at pricing and costs.

## Questions the analysis answers

| Business question | Comparison |
|---|---|
| Where should pricing and cost reviews start? | Compare loss rates across discount bands. Within the 50%+ band, rank categories and products by the total amount lost on negative-profit orders. |
| Which Home & Kitchen products warrant a closer look? | Compare each product's net profit, loss-making order count, and total losses. Show the order count alongside the loss rate so readers can judge the sample size. |
| How dependent are delivered sales on Electronics? | Track Electronics revenue share and weighted profit margin by year. Compare its margin with the combined margin of the other categories. |
| What can sales and operations compare? | Compare delivered revenue and average order value by customer segment, and delivered revenue and margin by region. Use all orders for status shares and delivered orders for the shipping-method comparison. |

## Reporting rules

- Use the 6,273 orders marked Delivered for sales and profitability KPIs. Retain all 10,000 records when reporting status shares.
- Calculate weighted profit margin as total recorded profit divided by total recorded revenue. Use the order count in the relevant group as the denominator for loss rates.
- Use the recorded status for return and cancellation shares. Refund amounts, promised delivery dates, and currency are unavailable. The final month of 2024 is incomplete.
- Use the results to prioritize follow-up checks on pricing, costs, and revenue concentration. Estimating the effect of a policy change would require a separate test.

## Deliverables and checks

- [Python scripts](../analysis/) and [SQL Server queries](../sql/) reproduce the analysis from the [cleaned CSV](../data/processed/ecommerce_sales_cleaned.csv).
- The [KPI dictionary](KPI_DICTIONARY.md) records the formulas and filters. The [Excel workbook](../excel/Ecommerce_Sales_Analysis.xlsx) contains PivotTables and KPI checks.
- The [Power BI report](../powerbi/Ecommerce_Sales_Analysis.pbix) presents the metrics and comparisons. The [findings report](../reports/Analysis%20and%20Findings.md) documents the product-level evidence and follow-up actions.

Before using the results, reconcile the 10,000 unique orders, 6,273 delivered orders, and 843 delivered orders with negative profit. Delivered revenue should total 3,308,169.75 and delivered profit should total 909,034.36.
