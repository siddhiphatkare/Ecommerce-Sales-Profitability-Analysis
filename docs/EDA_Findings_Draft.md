# Python EDA Findings — Descriptive Draft

**Project:** E-Commerce Sales & Profitability Analysis  
**Data:** 10,000 order records; 6,273 delivered records  
**Currency:** Not verified; amounts shown as recorded in the dataset.

## Verified baseline
- Delivered-order revenue: 3,308,169.75
- Delivered-order profit: 909,034.36
- Delivered-order margin: 27.48%
- Delivered orders with negative recorded profit: 843 (13.44%)

## Observations to investigate
1. **Revenue concentration:** Electronics has the highest delivered-order revenue (2,114,286.81), accounting for 63.91% of delivered revenue.
2. **Category margin:** Home & Kitchen has the lowest delivered-order profit margin (26.34%). Examine costs and discount composition before recommending action.
3. **Regional contribution:** North America generates the highest delivered-order revenue (855,010.32). Do not infer causes from this ranking alone.
4. **Order statuses:** 1,857 orders are marked Returned (18.57% of all records) and 908 are marked Cancelled (9.08%). These are status shares, not refund amounts or measured losses.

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
