-- Check the dataset and delivered-order baseline on .\SQLEXPRESS.
USE [Ecommerce Sales Analysis];
GO
SELECT DB_NAME() AS ActiveDatabase,
       COUNT(*) AS AllOrders,
       COUNT(DISTINCT Order_ID) AS UniqueOrderIDs,
       SUM(CASE WHEN Order_Status = 'Delivered' THEN 1 ELSE 0 END) AS DeliveredOrders,
       SUM(CASE WHEN Order_Status = 'Delivered' AND Profit < 0 THEN 1 ELSE 0 END) AS DeliveredLossOrders,
       CAST(SUM(CASE WHEN Order_Status = 'Delivered' THEN Revenue ELSE 0 END) AS decimal(18,2)) AS DeliveredRevenue,
       CAST(SUM(CASE WHEN Order_Status = 'Delivered' THEN Profit ELSE 0 END) AS decimal(18,2)) AS DeliveredProfit
FROM dbo.EcommerceOrders_Staging;
-- Expect 10,000 rows, 10,000 unique IDs, 6,273 delivered, and 843 losses.
-- Expect 3,308,169.75 delivered revenue and 909,034.36 delivered profit.
-- If totals differ, check the database, delivery filter, and CSV version.
