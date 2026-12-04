-- Do deeper discounts go with weaker profit?
USE [Ecommerce Sales Analysis];
GO
-- Compare discount bands for patterns
WITH Delivered AS (
    SELECT *,
           CASE
              WHEN Discount = 0 THEN 'No discount'
              WHEN Discount < 0.20 THEN 'Above 0% to below 20%'
              WHEN Discount < 0.40 THEN '20% to below 40%'
              ELSE '40% or higher'
           END AS DiscountBand
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status = 'Delivered'
)
SELECT DiscountBand,
       COUNT(*) AS DeliveredOrders,
       SUM(Revenue) AS DeliveredRevenue,
       SUM(Profit) AS DeliveredProfit,
       CAST(100.0*SUM(Profit)/NULLIF(SUM(Revenue),0)
            AS DECIMAL(8,2)) AS MarginPct,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS LossMakingOrders
FROM Delivered
GROUP BY DiscountBand
ORDER BY MIN(Discount);

-- Check for repeat customers
WITH OrdersPerCustomer AS (
    SELECT Customer_ID, COUNT(*) AS OrdersPlaced
    FROM dbo.EcommerceOrders_Staging
    GROUP BY Customer_ID
)
SELECT COUNT(*) AS UniqueCustomers,
       SUM(CASE WHEN OrdersPlaced > 1 THEN 1 ELSE 0 END) AS CustomersWithMultipleOrders,
       MAX(OrdersPlaced) AS MaxOrdersPerCustomer
FROM OrdersPerCustomer;
-- If everyone ordered once, skip retention claims
