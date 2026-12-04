# E-Commerce Sales & Profitability Analysis

An end-to-end analysis of e-commerce sales data, focusing on revenue, profitability, product performance, customer segments, and regional trends.

The project uses a synthetic dataset containing **10,000 orders from 2021 to 2024**. SQL Server, Python, and Excel were used for analysis and validation, followed by a five-page Power BI report.

## Project Objective

The analysis focuses on three questions:

- Which products and categories contribute the most to revenue and profit?
- How do discount levels relate to loss-making orders?
- How does profitability vary across customer segments and regions?

The main financial calculations use delivered orders, while operational metrics include all order statuses.

## Tools & Technologies

| Tool | Usage |
|---|---|
| SQL Server | Data querying, aggregations, and profitability analysis |
| Python | Data validation, exploratory analysis, and visualizations |
| Excel | PivotTables and KPI verification |
| Power BI | DAX measures, interactive charts, and reporting |
| Git & GitHub | Version control and project documentation |

## Data Preparation

The dataset contains 10,000 records and 26 columns.

Data preparation included checking duplicate order IDs, missing values, date consistency, and financial fields. Text fields were standardized, and order dates were formatted consistently.

Since revenue and profit values were also present for returned, cancelled, and processing orders, the main financial analysis was limited to **6,273 delivered orders**.

All 10,000 records were retained in the processed dataset for order-status and operational analysis.

## Key Metrics

| Metric | Value |
|---|---:|
| Total Orders | 10,000 |
| Delivered Orders | 6,273 |
| Delivered Revenue | 3,308,169.75 |
| Delivered Profit | 909,034.36 |
| Profit Margin | 27.48% |
| Loss-Making Delivered Orders | 843 |
| Loss-Making Order Rate | 13.44% |

Profit margin was calculated using total delivered profit divided by total delivered revenue, rather than averaging individual order margins.

## Key Findings

### Discount Levels and Profitability

The **50%+ discount group recorded an 86.11% loss-making order rate**, with 465 loss-making orders out of 540 delivered orders.

Further product-level analysis found that Electronics contributed the largest loss amount within this discount group. OnePlus 11 and Lenovo ThinkPad X1 were among the products with the highest losses.

### Home & Kitchen Performance

Home & Kitchen recorded the lowest category profit margin at **26.34%** and the highest category-level loss-making order rate at **14.45%**.

Product-level analysis identified TV Stand and Office Chair among the largest contributors to losses from individual orders. However, both products remained profitable overall.

This distinction is important because a product can generate positive total profit while still having loss-making transactions.

### Electronics Revenue Concentration

Electronics contributed **63.91% of total delivered revenue**, making it the largest revenue-generating category.

Its revenue share reached **67.20% in 2024**, while its profit margin decreased from 30.97% in 2021 to 25.95% in 2024.

The comparison highlights the importance of examining profitability alongside revenue contribution.

### Customer and Regional Performance

Regular customers contributed the highest share of delivered revenue at **51.07%**, while VIP orders had the highest average order value.

North America generated the highest delivered revenue, whereas the Middle East recorded the highest regional profit margin at approximately **28.89%**.

These comparisons show how performance rankings can differ depending on the metric being analyzed.

For detailed calculations, product-level investigations, and recommendations, see [Analysis and Findings](reports/Analysis%20and%20Findings.md).

## Power BI Dashboard

The report contains five pages covering different areas of the analysis.

### 1. Executive Overview

Overall revenue, profit, delivered orders, category performance, and monthly revenue trends.

![Executive Overview](reports/screenshots/01_executive_overview.png)

### 2. Profitability Analysis

Category-level profit margins, discount bands, and loss-making order rates.

![Profitability Analysis](reports/screenshots/02_profitability_analysis.png)

### 3. Product Performance

Top products ranked by delivered revenue and profit, along with detailed product metrics.

![Product Performance](reports/screenshots/03_product_performance.png)

### 4. Customer Analysis

Customer segment revenue contribution, average order value, and profitability.

![Customer Analysis](reports/screenshots/04_customer_analysis.png)

### 5. Regional & Operations

Regional revenue, order status distribution, shipping performance, and country-level results.

![Regional & Operations](reports/screenshots/05_regional_operations.png)

### Power BI Report File

[Download the Power BI Report (.pbix)](powerbi/Ecommerce_Sales_Analysis.pbix)

The screenshots provide static previews of the dashboard. The original `.pbix` file can be opened in Power BI Desktop to explore interactive filters, tooltips, and charts.

## Project Structure

| Folder | Description |
|---|---|
| `analysis/` | Python scripts for data validation, exploratory analysis, and further investigations |
| `sql/` | SQL queries and analysis scripts |
| `data/raw/` | Original dataset |
| `data/processed/` | Processed dataset |
| `data/README.md` | Dataset information and preparation details |
| `excel/` | Excel analysis workbook |
| `powerbi/` | Power BI report |
| `reports/figures/` | Python visualizations |
| `reports/tables/` | Analysis results |
| `reports/screenshots/` | Power BI dashboard screenshots |
| `reports/Analysis and Findings.md` | Detailed findings and recommendations |
| `docs/` | Additional project documentation |

## Dataset Source & License

- **Dataset:** [Global E-Commerce Sales Dataset | 2021–2024](https://www.kaggle.com/datasets/abdelfattahibrahim/global-e-commerce-sales-dataset-20212024)
- **Creator:** Abdelfattah Ibrahim
- **License:** [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/)

The original dataset was obtained from Kaggle and prepared for analysis using Python.

The following data preparation and validation steps were performed:

- Removed leading and trailing whitespace from text fields.
- Standardized `Order_Date` to `YYYY-MM-DD`.
- Checked for missing values, duplicate order IDs, and date inconsistencies.
- Retained all 10,000 records and 26 original columns.
- Preserved the recorded financial values and order statuses.

The original and processed datasets are shared under **CC BY-SA 4.0**, with the source and license credited above. Changes made during preparation are documented in the project scripts and `data/README.md`. The dataset creator does not endorse or sponsor this project.

## Limitations

- The dataset is synthetic and does not represent actual business transactions.
- Currency is not specified in the source data.
- Financial KPIs focus on delivered orders, excluding cancelled, returned, and processing orders from the main sales calculations.
- Recorded profit does not separately deduct the provided shipping-cost field.
- Customer segment counts may overlap because a customer can appear in multiple segments.
- The final reporting month in December 2024 is incomplete.
- The findings describe patterns within the dataset and do not establish causal relationships.

The results and recommendations are based on the available data and have not been tested in a live business environment.