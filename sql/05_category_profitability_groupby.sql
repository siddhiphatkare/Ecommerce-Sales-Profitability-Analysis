-- Compare delivered sales and profit by category
USE [Ecommerce Sales Analysis];
GO
-- Category totals and margins
SELECT Category,
       COUNT(*) AS DeliveredOrders,
       SUM(Revenue) AS DeliveredRevenue,
       SUM(Profit) AS DeliveredProfit,
       CAST(100.0 * SUM(Profit) / NULLIF(SUM(Revenue),0)
            AS DECIMAL(8,2)) AS DeliveredProfitMarginPct
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
GROUP BY Category
ORDER BY DeliveredRevenue DESC;

-- Keep subcategories with at least five delivered losses
-- LossOnlyProfit adds up the losing orders only
SELECT Category, Sub_Category,
       COUNT(*) AS LossMakingOrders,
       SUM(Profit) AS LossOnlyProfit
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered' AND Profit < 0
GROUP BY Category, Sub_Category
HAVING COUNT(*) >= 5
ORDER BY LossMakingOrders DESC, Category, Sub_Category;
