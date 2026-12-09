USE [Ecommerce Sales Analysis];
GO
SELECT COUNT(*) AS TotalRows,
       COUNT(DISTINCT Order_ID) AS UniqueOrderIds,
       SUM(CASE WHEN Order_ID IS NULL THEN 1 ELSE 0 END) AS NullOrderIDs,
       SUM(CASE WHEN Order_Date IS NULL THEN 1 ELSE 0 END) AS NullDates,
       SUM(CASE WHEN YEAR(Order_Date) <> [Year] THEN 1 ELSE 0 END) AS YearMismatches,
       SUM(CASE WHEN MONTH(Order_Date) <> [Month] THEN 1 ELSE 0 END) AS MonthMismatches,
       SUM(CASE WHEN ABS(Revenue - (Unit_Price * Quantity * (1 - Discount))) > 0.05
                THEN 1 ELSE 0 END) AS RevenueFormulaMismatches,
       SUM(CASE WHEN ABS(Profit - (Revenue - Cost)) > 0.05
                THEN 1 ELSE 0 END) AS ProfitFormulaMismatches,
       SUM(CASE WHEN Revenue > 0 AND ABS([Profit_Margin_%] -
                (100.0 * Profit / NULLIF(Revenue,0))) > 0.05
                THEN 1 ELSE 0 END) AS ProfitMarginMismatches
FROM dbo.EcommerceOrders_Staging;
-- Expect 10,000 rows, 10,000 unique IDs, and 0 mismatches

IF OBJECT_ID('dbo.Orders','U') IS NOT NULL
BEGIN
    WITH StagingTotals AS (
        SELECT COUNT(*) AS StagingRows,
               SUM(Revenue) AS StagingRevenue,
               SUM(Profit) AS StagingProfit
        FROM dbo.EcommerceOrders_Staging
    ), ModelTotals AS (
        SELECT COUNT(*) AS ModelOrders,
               SUM(Revenue) AS ModelRevenue,
               SUM(Profit) AS ModelProfit
        FROM dbo.Orders
    )
    SELECT StagingRows, ModelOrders, StagingRevenue, ModelRevenue,
           StagingProfit, ModelProfit
    FROM StagingTotals
    CROSS JOIN ModelTotals;
END;
