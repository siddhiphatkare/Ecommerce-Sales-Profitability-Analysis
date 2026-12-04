-- Check Home & Kitchen net profit and how often orders lose money.
USE [Ecommerce Sales Analysis];
GO
-- Match Home & Kitchen totals to the dashboard
SELECT Category, COUNT(*) AS DeliveredOrders,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders,
       CAST(SUM(Revenue) AS decimal(18,2)) AS Revenue,
       CAST(SUM(Profit) AS decimal(18,2)) AS NetProfit,
       CAST(100.0*SUM(Profit)/NULLIF(SUM(Revenue),0) AS decimal(10,2)) AS WeightedMarginPct,
       CAST(100.0*SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)/NULLIF(COUNT(*),0) AS decimal(10,2)) AS LossRatePct
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Category = 'Home & Kitchen'
GROUP BY Category;
-- Expect 1,246 delivered and 180 losses, with 560,218.27 revenue and 147,550.88 profit. Margin 26.34%, loss rate 14.45%
GO
-- Group products by category, subcategory, and name
SELECT Sub_Category, Product_Name,
       COUNT(*) AS DeliveredOrders,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders,
       SUM(CASE WHEN Discount >= 0.50 THEN 1 ELSE 0 END) AS DeepDiscountOrders,
       CAST(100.0*AVG(CAST(Discount AS float)) AS decimal(10,2)) AS AverageDiscountPct,
       CAST(SUM(Revenue) AS decimal(18,2)) AS Revenue,
       CAST(SUM(Cost) AS decimal(18,2)) AS Cost,
       CAST(SUM(Profit) AS decimal(18,2)) AS NetProfit,
       CAST(100.0*SUM(Profit)/NULLIF(SUM(Revenue),0) AS decimal(10,2)) AS WeightedMarginPct,
       CAST(100.0*SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)/NULLIF(COUNT(*),0) AS decimal(10,2)) AS LossRatePct,
       CAST(SUM(CASE WHEN Profit < 0 THEN -Profit ELSE 0 END) AS decimal(18,2)) AS LossMagnitude
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Category = 'Home & Kitchen'
GROUP BY Sub_Category, Product_Name
ORDER BY LossMagnitude DESC, LossMakingOrders DESC, Product_Name;
-- Check order counts before ranking loss rates
GO
-- Look at the biggest individual losses for product and cost context
SELECT TOP (15) Order_ID, Order_Date, Sub_Category, Product_Name,
       Quantity, Unit_Price, Discount, Revenue, Cost, Profit
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
  AND Category = 'Home & Kitchen'
  AND Profit < 0
ORDER BY Profit ASC, Order_ID ASC;
