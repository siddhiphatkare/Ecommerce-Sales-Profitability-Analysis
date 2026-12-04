-- How often do delivered orders lose money by category?
USE [Ecommerce Sales Analysis];
GO
SELECT Category,
       COUNT(*) AS DeliveredOrders,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders,
       CAST(100.0 * SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)
            / NULLIF(COUNT(*),0) AS DECIMAL(7,2)) AS LossMakingSharePct,
       SUM(CASE WHEN Profit < 0 THEN Profit ELSE 0 END) AS TotalNegativeProfit,
       SUM(Profit) AS NetRecordedProfit
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
GROUP BY Category
ORDER BY LossMakingSharePct DESC;

-- Expect 843 delivered orders with a loss
SELECT COUNT(*) AS DeliveredLossMakingOrders
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Profit < 0;
