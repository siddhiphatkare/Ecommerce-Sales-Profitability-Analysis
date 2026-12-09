USE [Ecommerce Sales Analysis];
GO
SELECT Category,
       COUNT(*) AS DeliveredOrders,
       SUM(Revenue) AS DeliveredRevenue,
       SUM(Profit) AS DeliveredProfit,
       CAST(100.0 * SUM(Profit)/NULLIF(SUM(Revenue),0)
            AS DECIMAL(8,2)) AS CategoryMarginPct
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
GROUP BY Category
HAVING 100.0 * SUM(Profit)/NULLIF(SUM(Revenue),0) <
       (SELECT 100.0 * SUM(Profit)/NULLIF(SUM(Revenue),0)
        FROM dbo.EcommerceOrders_Staging
        WHERE Order_Status = 'Delivered')
ORDER BY CategoryMarginPct ASC;

-- Summarize all orders and deliveries in one pass.
WITH CustomerTotals AS (
    SELECT Customer_ID,
           COUNT(*) AS TotalOrders,
           COUNT(CASE WHEN Order_Status = 'Delivered' THEN 1 END) AS DeliveredOrders,
           SUM(CASE WHEN Order_Status = 'Delivered' THEN Revenue END) AS DeliveredRevenue,
           SUM(CASE WHEN Order_Status = 'Delivered' THEN Profit END) AS DeliveredProfit
    FROM dbo.EcommerceOrders_Staging
    GROUP BY Customer_ID
)
SELECT TOP (10) Customer_ID, TotalOrders, DeliveredOrders,
       COALESCE(DeliveredRevenue, 0) AS DeliveredRevenue,
       COALESCE(DeliveredProfit, 0) AS DeliveredProfit
FROM CustomerTotals
ORDER BY DeliveredRevenue DESC, Customer_ID;
