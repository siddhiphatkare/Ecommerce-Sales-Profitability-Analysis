-- Look through the orders before grouping them
USE [Ecommerce Sales Analysis];
GO
-- Preview five rows
SELECT TOP (5) Order_ID, Order_Date, Category, Revenue, Profit
FROM dbo.EcommerceOrders_Staging
ORDER BY Order_ID;

-- Latest five deliveries, with order ID breaking date ties
SELECT TOP (5) Order_ID, Order_Date, Product_Name, Revenue, Profit
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
ORDER BY Order_Date DESC, Order_ID DESC;

-- Biggest five losses on delivered orders
SELECT TOP (5) Order_ID, Category, Product_Name, Profit, Discount
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Profit < 0
ORDER BY Profit ASC;

-- What categories are in the data?
SELECT DISTINCT Category
FROM dbo.EcommerceOrders_Staging
ORDER BY Category;
