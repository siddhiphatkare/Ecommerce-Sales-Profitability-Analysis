-- Rank products and track running delivered sales
USE [Ecommerce Sales Analysis];
GO
-- Rank products by profit within each category
WITH ProductProfit AS (
    SELECT Category, Sub_Category, Product_Name,
           COUNT(*) AS DeliveredOrders,
           SUM(Revenue) AS DeliveredRevenue,
           SUM(Profit) AS DeliveredProfit
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status = 'Delivered'
    GROUP BY Category, Sub_Category, Product_Name
), Ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
              PARTITION BY Category
              ORDER BY DeliveredProfit DESC, Sub_Category, Product_Name
           ) AS RowNumberWithinCategory,
           RANK() OVER (
              PARTITION BY Category ORDER BY DeliveredProfit DESC
           ) AS ProfitRank,
           DENSE_RANK() OVER (
              PARTITION BY Category ORDER BY DeliveredProfit DESC
           ) AS DenseProfitRank
    FROM ProductProfit
)
SELECT Category, Sub_Category, Product_Name, DeliveredOrders,
       DeliveredRevenue, DeliveredProfit, RowNumberWithinCategory,
       ProfitRank, DenseProfitRank
FROM Ranked
WHERE RowNumberWithinCategory <= 3
ORDER BY Category, RowNumberWithinCategory;

-- Build a month date for the running sales total
WITH Monthly AS (
    SELECT DATEFROMPARTS(YEAR(Order_Date), MONTH(Order_Date), 1) AS MonthStart,
           SUM(Revenue) AS DeliveredRevenue
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status = 'Delivered'
    GROUP BY DATEFROMPARTS(YEAR(Order_Date), MONTH(Order_Date), 1)
)
SELECT MonthStart, DeliveredRevenue,
       SUM(DeliveredRevenue) OVER (
          ORDER BY MonthStart ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS RunningDeliveredRevenue
FROM Monthly
ORDER BY MonthStart;
