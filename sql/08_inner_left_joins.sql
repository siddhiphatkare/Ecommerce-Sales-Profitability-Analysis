
-- Compare performance by product and customer segment
-- Run script 07 first
USE [Ecommerce Sales Analysis];
GO
-- Match orders to products
SELECT TOP (10)
       o.Order_ID, p.Category, p.Sub_Category, p.Product_Name,
       o.Revenue, o.Profit
FROM dbo.Orders AS o
INNER JOIN dbo.Products AS p ON p.Product_ID = o.Product_ID
WHERE o.Order_Status = 'Delivered'
ORDER BY o.Revenue DESC, o.Order_ID;

-- Group delivered orders by the segment on each order
SELECT o.Customer_Segment,
       COUNT(*) AS DeliveredOrders,
       COUNT(DISTINCT o.Customer_ID) AS CustomersWithDeliveredOrders,
       SUM(o.Revenue) AS DeliveredRevenue,
       SUM(o.Profit) AS DeliveredProfit
FROM dbo.Orders AS o
INNER JOIN dbo.Customers AS c ON c.Customer_ID = o.Customer_ID
WHERE o.Order_Status = 'Delivered'
GROUP BY o.Customer_Segment
ORDER BY DeliveredRevenue DESC;

-- Keep customers with zero delivered orders
SELECT TOP (10)
       c.Customer_ID,
       COUNT(o.Order_ID) AS DeliveredOrders,
       COALESCE(SUM(o.Revenue),0) AS DeliveredRevenue
FROM dbo.Customers AS c
LEFT JOIN dbo.Orders AS o
    ON o.Customer_ID = c.Customer_ID
   AND o.Order_Status = 'Delivered'
GROUP BY c.Customer_ID
ORDER BY DeliveredRevenue DESC, c.Customer_ID;
-- Filter in ON to keep customers with zero deliveries
