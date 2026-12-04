-- Which categories fall below the overall delivered margin?
USE [Ecommerce Sales Analysis];
GO
-- Use one overall margin as the benchmark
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

-- Count orders per customer, then join the delivered totals
WITH CustomerOrderCounts AS (
    SELECT Customer_ID, COUNT(*) AS TotalOrders
    FROM dbo.EcommerceOrders_Staging
    GROUP BY Customer_ID
)
SELECT TOP (10) c.Customer_ID, c.TotalOrders,
       COUNT(o.Order_ID) AS DeliveredOrders,
       COALESCE(SUM(o.Revenue),0) AS DeliveredRevenue,
       COALESCE(SUM(o.Profit),0) AS DeliveredProfit
FROM CustomerOrderCounts AS c
LEFT JOIN dbo.EcommerceOrders_Staging AS o
    ON o.Customer_ID = c.Customer_ID
   AND o.Order_Status = 'Delivered'
GROUP BY c.Customer_ID, c.TotalOrders
ORDER BY DeliveredRevenue DESC, c.Customer_ID;
