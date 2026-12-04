-- Track delivered sales and monthly growth
USE [Ecommerce Sales Analysis];
GO
WITH Monthly AS (
    SELECT DATEFROMPARTS(YEAR(Order_Date),MONTH(Order_Date),1) AS MonthStart,
           COUNT(*) AS DeliveredOrders,
           SUM(Revenue) AS DeliveredRevenue,
           SUM(Profit) AS DeliveredProfit
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status = 'Delivered'
    GROUP BY DATEFROMPARTS(YEAR(Order_Date),MONTH(Order_Date),1)
), Comparison AS (
    SELECT *,
           LAG(DeliveredRevenue) OVER (ORDER BY MonthStart) AS PreviousMonthRevenue
    FROM Monthly
)
SELECT MonthStart, DeliveredOrders, DeliveredRevenue, DeliveredProfit,
       PreviousMonthRevenue,
       CAST(100.0 * (DeliveredRevenue - PreviousMonthRevenue) /
            NULLIF(PreviousMonthRevenue,0) AS DECIMAL(9,2)) AS MoMGrowthPct
FROM Comparison
ORDER BY MonthStart;
-- Growth starts at NULL in the first month
-- LAG uses the last month with data. Check for gaps

-- Yearly delivered sales, profit, and margin
SELECT YEAR(Order_Date) AS OrderYear,
       COUNT(*) AS DeliveredOrders,
       SUM(Revenue) AS DeliveredRevenue,
       SUM(Profit) AS DeliveredProfit,
       CAST(100.0*SUM(Profit)/NULLIF(SUM(Revenue),0)
            AS DECIMAL(8,2)) AS ProfitMarginPct
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
GROUP BY YEAR(Order_Date)
ORDER BY OrderYear;
