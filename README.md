# [E-Commerce Sales & Profitability Analysis](https://siddhiphatkare.github.io/Ecommerce-Sales-Profitability-Analysis/)

**SQL Server | Python | Excel | Power BI**

An analysis of e-commerce sales data covering revenue, profitability, product performance, customer segments, and regional trends.

The project uses a synthetic dataset containing **10,000 orders from 2021 to 2024**. SQL Server and Python were used for analysis, Excel for validating results, and Power BI for reporting.

**[View Power BI Report Overview](https://siddhiphatkare.github.io/Ecommerce-Sales-Profitability-Analysis/)**

The website provides static previews of all five Power BI report pages, with page navigation and an option to enlarge each screenshot. The original interactive report is available separately as a Power BI Desktop file.

## Project Objective

The analysis focuses on three questions:

- Which products and categories contribute the most to revenue and profit?
- How do discount levels relate to loss-making orders?
- How does profitability vary across customer segments and regions?

Financial calculations focus on delivered orders, while order-status and operational analysis use all records.

## Tools & Technologies

| Tool | Usage |
|---|---|
| SQL Server | Data querying, aggregations, and profitability analysis |
| Python | Data validation, exploratory analysis, and visualizations |
| Excel | PivotTables and KPI verification |
| Power BI | DAX measures, dashboard development, and reporting |
| Git & GitHub | Version control and project documentation |

## Data Preparation

The dataset contains **10,000 records and 26 columns**.

Data preparation included checking duplicate order IDs, missing values, date consistency, and financial fields. Text fields and order dates were standardized while preserving the original financial values.

Revenue and profit values were also present for returned, cancelled, and processing orders. To avoid including these in the main financial KPIs, the analysis was limited to **6,273 delivered orders**.

All 10,000 records were retained in the processed dataset for operational analysis.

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

Profit margin was calculated as total delivered profit divided by total delivered revenue, rather than averaging individual order margins.

The dataset does not specify a currency, so financial values are presented without a currency symbol.

## Key Findings

### Discount Levels and Profitability

The **50%+ discount group recorded an 86.11% loss-making order rate**, with 465 loss-making orders out of 540 delivered orders.

Further product-level analysis identified Electronics as the largest contributor to losses within this discount group. OnePlus 11 and Lenovo ThinkPad X1 were among the products with the highest loss amounts.

### Home & Kitchen Performance

Home & Kitchen recorded the lowest category profit margin at **26.34%** and the highest category-level loss-making order rate at **14.45%**.

TV Stand and Office Chair contributed some of the largest losses from individual orders. However, both products remained profitable overall.

This distinction matters because a product can generate positive total profit while still having loss-making transactions.

### Electronics Revenue Concentration

Electronics accounted for **63.91% of total delivered revenue**, making it the largest revenue-generating category.

Its revenue share reached **67.20% in 2024**, while its profit margin decreased from 30.97% in 2021 to 25.95% in 2024.

The results show why revenue contribution and profitability should be evaluated together.

### Customer and Regional Performance

The Regular customer segment contributed the highest revenue share at **51.07%**, while VIP orders had the highest average order value.

North America generated the highest delivered revenue, whereas the Middle East recorded the highest regional profit margin at approximately **28.89%**.

These comparisons show that performance rankings differ depending on the metric being analyzed.

Detailed calculations, product-level investigations, and recommendations are documented in [Analysis and Findings](reports/Analysis%20and%20Findings.md).

## Data Validation

Key calculations were checked across SQL Server, Python, and Excel to verify consistency between the analysis and reporting stages.

Validation included:

- Checking total orders, delivered orders, and order-status counts.
- Verifying delivered revenue, profit, and weighted profit margin.
- Reconciling category-level revenue and profitability.
- Checking loss-making orders and discount-related calculations.
- Using Excel PivotTables to verify selected KPIs and aggregated results.

The final delivered-order analysis included **6,273 orders**, generating recorded revenue of **3,308,169.75** and profit of **909,034.36**.

These checks were used to identify calculation inconsistencies before preparing the final report.

## Power BI Report

A five-page Power BI report was developed to present the analysis.

**[View Report Overview](https://siddhiphatkare.github.io/Ecommerce-Sales-Profitability-Analysis/)**

The GitHub Pages website displays screenshots of the original Power BI pages. Visitors can navigate between pages and enlarge the images to examine the report layouts.

The website is a static report preview. Interactive slicers, tooltips, and other Power BI features are available in the original `.pbix` file when opened in Power BI Desktop.

### 1. Executive Overview

Delivered orders, revenue, profit, category performance, and monthly revenue trends.

![Executive Overview](reports/screenshots/01_executive_overview.png)

### 2. Profitability Analysis

Category profit margins, discount bands, and loss-making order rates.

![Profitability Analysis](reports/screenshots/02_profitability_analysis.png)

### 3. Product Performance

Top products by delivered revenue and profit, along with detailed product metrics.

![Product Performance](reports/screenshots/03_product_performance.png)

### 4. Customer Analysis

Revenue contribution, average order value, and profitability across customer segments.

![Customer Analysis](reports/screenshots/04_customer_analysis.png)

### 5. Regional & Operations

Regional revenue, order-status distribution, shipping performance, and country-level results.

![Regional & Operations](reports/screenshots/05_regional_operations.png)

### Original Power BI File

**[Download Power BI Report (.pbix)](https://github.com/siddhiphatkare/Ecommerce-Sales-Profitability-Analysis/raw/refs/heads/main/powerbi/Ecommerce_Sales_Analysis.pbix)**

The `.pbix` file contains the original five-page report, including its DAX measures, slicers, tooltips, and chart interactions.

The report can be opened in Power BI Desktop. The browser-based overview is provided for visitors who want to preview the report without downloading the file.

## Project Structure

| File / Folder | Description |
|---|---|
| `index.html` | Browser-based Power BI report preview |
| `analysis/` | Python scripts for validation, EDA, and further investigations |
| `sql/` | SQL queries and analysis scripts |
| `data/raw/` | Original dataset |
| `data/processed/` | Processed dataset |
| `data/README.md` | Dataset information and preparation details |
| `excel/` | Excel analysis workbook |
| `powerbi/` | Original Power BI report |
| `reports/figures/` | Python visualizations |
| `reports/tables/` | Analysis results |
| `reports/screenshots/` | Power BI report screenshots |
| `reports/Analysis and Findings.md` | Detailed findings and recommendations |
| `docs/` | Additional project documentation |

## Dataset Source & License

- **Dataset:** [Global E-Commerce Sales Dataset | 2021–2024](https://www.kaggle.com/datasets/abdelfattahibrahim/global-e-commerce-sales-dataset-20212024)
- **Creator:** Abdelfattah Ibrahim
- **License:** [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/)

The original dataset was obtained from Kaggle and prepared for analysis using Python.

Data preparation included:

- Removing leading and trailing whitespace from text fields.
- Standardizing `Order_Date` to `YYYY-MM-DD`.
- Checking missing values, duplicate order IDs, and date inconsistencies.
- Retaining all 10,000 records and 26 original columns.
- Preserving recorded financial values and order statuses.

The original and processed datasets are shared under **CC BY-SA 4.0**. Changes made during preparation are documented in the project scripts and `data/README.md`. The dataset creator does not endorse or sponsor this project.

## Limitations

- The dataset is synthetic and does not represent actual business transactions.
- Currency is not specified in the source data.
- Main financial KPIs exclude cancelled, returned, and processing orders.
- Recorded profit does not separately deduct the provided shipping-cost field.
- Customer segment counts may overlap because customers can appear in multiple segments.
- The final reporting month, December 2024, is incomplete.
- The browser-based report overview contains static screenshots rather than live Power BI interactions.
- The findings describe patterns in the data and do not establish causal relationships.

The results and recommendations are based on the available dataset and have not been tested in a live business environment.
