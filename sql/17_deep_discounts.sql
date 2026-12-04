-- Find where the losses pile up at 50%+ off. Cross-check all three results in Python.
USE [Ecommerce Sales Analysis];
GO
-- Compare loss rate and weighted margin by discount band
-- 0.50 means 50%
WITH BandRows AS (
    SELECT CASE WHEN Discount < 0.10 THEN '00-<10%'
                WHEN Discount < 0.20 THEN '10-<20%'
                WHEN Discount < 0.30 THEN '20-<30%'
                WHEN Discount < 0.40 THEN '30-<40%'
                WHEN Discount < 0.50 THEN '40-<50%'
                ELSE '50%+' END AS DiscountBand,
           CASE WHEN Discount < 0.10 THEN 1
                WHEN Discount < 0.20 THEN 2
                WHEN Discount < 0.30 THEN 3
                WHEN Discount < 0.40 THEN 4
                WHEN Discount < 0.50 THEN 5 ELSE 6 END AS BandOrder,
           Revenue, Profit
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status = 'Delivered'
)
SELECT DiscountBand,
       COUNT(*) AS DeliveredOrders,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders,
       CAST(100.0 * SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0) AS decimal(10,2)) AS LossRatePct,
       CAST(SUM(Revenue) AS decimal(18,2)) AS Revenue,
       CAST(SUM(Profit) AS decimal(18,2)) AS NetProfit,
       CAST(100.0 * SUM(Profit) / NULLIF(SUM(Revenue), 0) AS decimal(10,2)) AS WeightedMarginPct
FROM BandRows
GROUP BY BandOrder, DiscountBand
ORDER BY BandOrder;
-- At 50%+, expect 540 delivered, 465 losses, 86.11% loss rate, and about -19.13% margin
GO
-- Which categories rack up the most losses at 50%+?
SELECT Category,
       COUNT(*) AS DeliveredOrders,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders,
       CAST(100.0 * SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)/NULLIF(COUNT(*),0) AS decimal(10,2)) AS LossRatePct,
       CAST(SUM(Revenue) AS decimal(18,2)) AS Revenue,
       CAST(SUM(Cost) AS decimal(18,2)) AS Cost,
       CAST(SUM(Profit) AS decimal(18,2)) AS NetProfit,
       CAST(SUM(CASE WHEN Profit < 0 THEN -Profit ELSE 0 END) AS decimal(18,2)) AS LossMagnitude
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Discount >= 0.50
GROUP BY Category
ORDER BY LossMagnitude DESC;
-- LossMagnitude adds up losses. NetProfit also includes gains
GO
-- Which products should I check for cost or discount issues?
SELECT TOP (15) Category, Sub_Category, Product_Name,
       COUNT(*) AS DeliveredOrders,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders,
       CAST(100.0 * SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)/NULLIF(COUNT(*),0) AS decimal(10,2)) AS LossRatePct,
       CAST(SUM(Revenue) AS decimal(18,2)) AS Revenue,
       CAST(SUM(Cost) AS decimal(18,2)) AS Cost,
       CAST(SUM(Profit) AS decimal(18,2)) AS NetProfit,
       CAST(SUM(CASE WHEN Profit < 0 THEN -Profit ELSE 0 END) AS decimal(18,2)) AS LossMagnitude
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Discount >= 0.50
GROUP BY Category, Sub_Category, Product_Name
ORDER BY LossMagnitude DESC, LossMakingOrders DESC, Product_Name;
-- Use the ranking to pick where to dig into costs and discounts
