
# KPI Dictionary
## E-Commerce Sales & Profitability Analysis

**Version:** 1.0
**Dataset Period:** 2021–2024
**Status:** Initial business definitions

## 1. Dataset Overview

Total Orders: 10,000
Delivered: 6,273
Returned: 1,857
Processing: 962
Cancelled: 908

Each record has a unique Order_ID.

## 2. Financial Business Rules

Revenue = Unit_Price * Quantity * (1 - Discount)

Profit = Revenue - Cost

Profit Margin (%) = (Profit / Revenue) * 100

The Discount field stores fractional values.
For example, 0.20 represents a 20% discount.

Shipping_Cost is a separate field.
Its inclusion in Cost is not yet confirmed.

## 3. KPI Definitions

### KPI 1: Recorded Order Revenue
Sum of Revenue across all order statuses.

Current Value: 5,284,387.70

### KPI 2: Delivered-Order Revenue
Sum of Revenue where Order_Status = Delivered.

Current Value: 3,308,169.75

This is not automatically equivalent to recognized
accounting revenue.

### KPI 3: Delivered-Order Profit
Sum of Profit where Order_Status = Delivered.

Current Value: 909,034.36

### KPI 4: Delivered-Order Profit Margin
(Total Delivered-Order Profit /
 Total Delivered-Order Revenue) * 100

Current Value: 27.48%

Use the ratio of totals, not the average
of individual order profit margins.

### KPI 5: Total Orders
Count of distinct Order_ID values.

Current Value: 10,000

### KPI 6: Delivered Orders
Count of orders with status Delivered.

Current Value: 6,273

### KPI 7: Delivered-Order Average Order Value
Delivered-Order Revenue / Delivered Orders

Current Value: 527.37

### KPI 8: Returned Order Share
Returned Orders / Total Orders * 100

Current Value: 18.57%

This is the share of all records marked Returned,
not a verified historical return rate.

### KPI 9: Cancelled Order Share
Cancelled Orders / Total Orders * 100

Current Value: 9.08%

### KPI 10: Loss-Making Order Count
Count of records where Profit < 0.

Current Value: 1,338

## 4. Order Status Handling

Delivered:
Used for primary delivered-order revenue
and profitability analysis.

Returned:
Analyzed separately for return patterns.
Refund amounts and net financial impact are unknown.

Cancelled:
Excluded from delivered-order revenue.
Analyzed separately for cancellation patterns.

Processing:
Excluded from delivered-order revenue until
the order's final status is known.

All records are preserved in the dataset.

## 5. Important Limitations

- Dataset currency has not been verified.
- The dataset is used for an educational case study.
- Recorded revenue is positive for every order status.
- Refund amounts are not separately provided.
- Shipping cost accounting needs clarification.
- No actual business implementation or measured
  improvement is claimed.

## 6. Validation Status

Order IDs: Passed
Missing Values: Passed
Fully Duplicate Rows: Passed
Date Validation: Passed
Revenue Formula: Passed
Profit Formula: Passed
Profit Margin Formula: Passed

Financial formula checks used a rounding tolerance.

Definitions may be revised after further analysis.
