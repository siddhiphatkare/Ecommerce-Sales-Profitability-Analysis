# E-Commerce Sales & Profitability Analysis
## Analysis and Findings

**Tools:** SQL Server, Python, Excel, Power BI  
**Dataset:** Global E-Commerce Sales Dataset (2021–2024) — Synthetic Data

## 1. Project Overview

This project examines sales and profitability across product categories, discount levels, customer segments, and regions using an e-commerce dataset.

The main focus is to understand whether high revenue also translates into strong profitability and identify areas where losses are concentrated.

SQL Server and Python were used for analysis, Excel for validating calculations, and Power BI for presenting the results.

## 2. Data Preparation

The dataset contains 10,000 orders and 26 columns, including order details, customer information, product categories, discounts, revenue, costs, profit, and shipping information.

Initial validation included checking duplicate order IDs, missing values, data types, date consistency, and financial values.

Revenue and profit values were also present for returned, cancelled, and processing orders. To avoid including these records in the main financial calculations, the analysis focuses on **6,273 delivered orders**.

All 10,000 records were retained for order-status analysis.

## 3. Main Results

| Metric | Result |
|---|---:|
| Delivered Orders | 6,273 |
| Delivered Revenue | 3,308,169.75 |
| Delivered Profit | 909,034.36 |
| Profit Margin | 27.48% |
| Loss-Making Delivered Orders | 843 |
| Loss-Making Order Rate | 13.44% |

The overall profit margin was calculated as:

**Profit Margin = (Total Delivered Profit / Total Delivered Revenue) × 100**

This gives a revenue-weighted margin rather than averaging the profit margins of individual orders.

## 4. Key Findings

### 4.1 Discounts and Loss-Making Orders

The loss-making order rate increased across the higher discount bands.

| Discount Band | Delivered Orders | Loss-Making Orders | Loss Rate |
|---|---:|---:|---:|
| Below 10% | 2,250 | 0 | 0.00% |
| 10–20% | 1,144 | 0 | 0.00% |
| 20–30% | 1,169 | 0 | 0.00% |
| 30–40% | 573 | 79 | 13.79% |
| 40–50% | 597 | 299 | 50.08% |
| 50%+ | 540 | 465 | 86.11% |

The **50%+ discount band** stood out, with 465 loss-making orders out of 540 delivered orders.

A product-level analysis was carried out to identify where these losses were concentrated.

Electronics contributed the highest loss magnitude in this discount group at **20,724.69**.

Products with notable losses included:

| Product | Loss-Making Orders | Loss Magnitude |
|---|---:|---:|
| OnePlus 11 | 10 | 3,645.38 |
| Lenovo ThinkPad X1 | 5 | 3,600.30 |
| TV Stand | 7 | 2,148.49 |

OnePlus 11 had 11 delivered orders in this discount group, 10 of which were loss-making.

The results show a strong association between deep discounts and negative profit. However, product costs and category differences would also need to be considered before making changes to discount policies.

### 4.2 Home & Kitchen Profitability

Home & Kitchen recorded the lowest category profit margin at **26.34%** and the highest category-level loss-making order rate at **14.45%**.

Further analysis focused on individual products to identify where losses occurred.

| Product | Delivered Orders | Loss-Making Orders | Loss Magnitude |
|---|---:|---:|---:|
| TV Stand | 79 | 11 | 2,471.87 |
| Office Chair | 78 | 8 | 1,936.35 |
| Blender Pro | 96 | 21 | 752.59 |

TV Stand had the highest loss magnitude, followed by Office Chair.

Blender Pro had a comparatively high loss-making order rate of **21.88%**, with 21 loss-making orders out of 96 delivered orders.

An important distinction is that these products were not necessarily unprofitable overall.

For example, TV Stand generated a positive net profit of **16,835.92**, despite having individual orders that resulted in losses.

This shows why product profitability should be assessed using both total profit and loss-making order patterns.

### 4.3 Electronics Revenue Concentration

Electronics accounted for **63.91% of total delivered revenue**, making it the largest revenue-contributing category.

To examine whether this concentration changed over time, Electronics' revenue share and profit margin were compared across all four years.

| Year | Electronics Revenue Share | Electronics Profit Margin |
|---|---:|---:|
| 2021 | 63.40% | 30.97% |
| 2022 | 61.94% | 27.79% |
| 2023 | 63.49% | 27.87% |
| 2024 | 67.20% | 25.95% |

Electronics remained the leading revenue contributor throughout the period.

Its revenue share increased from 63.40% in 2021 to 67.20% in 2024, while its profit margin decreased from 30.97% to 25.95%.

In 2024, Electronics had a lower margin than the combined margin of the other categories, which was **27.03%**.

This makes Electronics an important category to monitor for both revenue concentration and profitability.

The yearly comparisons are descriptive, since the dataset is synthetic and its final month is incomplete.

### 4.4 Customer Segment Performance

The Regular customer segment contributed the highest share of delivered revenue at **51.07%**.

However, the VIP segment recorded the highest average order value at approximately **567**, compared with an overall average of **527**.

This indicates that the segment generating the most revenue was not the segment with the highest spending per order.

Customer counts across segments may overlap because the same customer identifier can appear in more than one segment.

### 4.5 Regional Performance

North America generated the highest delivered revenue at approximately **855,010**.

The Middle East, however, recorded the highest regional profit margin at approximately **28.89%**.

The comparison shows that the region with the highest revenue does not necessarily have the highest profitability.

## 5. Recommendations

The analysis identifies three areas worth reviewing further.

### 5.1 Review High-Discount Transactions

Orders with discounts of 40% or more had considerably higher loss-making rates, particularly in the 50%+ group.

Products such as OnePlus 11 and Lenovo ThinkPad X1 could be prioritized for a closer review of selling prices, discounts, and costs.

Any discount-policy changes would need to be tested before assessing their impact on profitability and sales.

### 5.2 Review Loss-Making Orders in Home & Kitchen

TV Stand, Office Chair, and Blender Pro were identified through product-level loss analysis.

Their profitable and loss-making orders could be compared to understand whether particular costs or discount levels contribute to the losses.

Since these products remain profitable overall, the findings do not support removing them from the product range without further analysis.

### 5.3 Monitor Electronics Revenue and Profitability

Electronics remained the largest revenue contributor throughout 2021–2024, while its profit margin was lower in 2024 than in 2021.

Tracking revenue share alongside profit margin would help identify whether the category's contribution is changing over time.

These recommendations are based on the available analysis. No pricing changes or business experiments were implemented as part of the project.

## 6. Power BI Report

A five-page Power BI report was developed to present the results.

| Page | Analysis Covered |
|---|---|
| Executive Overview | Revenue, profit, category performance, and monthly trends |
| Profitability Analysis | Category margins, discounts, and loss-making orders |
| Product Performance | Products ranked by revenue and profit |
| Customer Analysis | Customer segments, average order value, and revenue contribution |
| Regional & Operations | Geographic performance, order statuses, and shipping metrics |

The report includes DAX measures, interactive charts, slicers, and tooltips.

## 7. Limitations

- The dataset is synthetic and does not represent actual business transactions.
- Currency is not specified in the source data.
- The recorded profit field does not separately deduct shipping costs.
- Data about marketing expenses, customer acquisition, and responses to pricing changes is unavailable.
- Customer segments may contain overlapping customer identifiers.
- The dataset ends in December 2024, with the final month incomplete.
- The observed relationships do not establish that discounts or other factors directly caused the losses.

The findings can support further investigation, but the impact of proposed business changes cannot be established without additional data and testing.

## 8. Conclusion

The analysis identified three main patterns: higher discounts were associated with more loss-making orders, Home & Kitchen had comparatively weaker category profitability, and Electronics contributed a large share of revenue while showing a lower profit margin in 2024 than in 2021.

Additional product-level and yearly analysis helped narrow these findings to specific products, discount groups, and changes in revenue concentration.

The project covers data validation, SQL analysis, Python-based investigation, Excel verification, and Power BI reporting, with findings supported by the available transaction data.
