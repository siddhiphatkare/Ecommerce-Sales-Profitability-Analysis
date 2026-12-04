-- Run the final data checks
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

-- After script 07, check Orders against staging
IF OBJECT_ID('dbo.Orders','U') IS NOT NULL
BEGIN
    SELECT
        (SELECT COUNT(*) FROM dbo.EcommerceOrders_Staging) AS StagingRows,
        (SELECT COUNT(*) FROM dbo.Orders) AS ModelOrders,
        (SELECT SUM(Revenue) FROM dbo.EcommerceOrders_Staging) AS StagingRevenue,
        (SELECT SUM(Revenue) FROM dbo.Orders) AS ModelRevenue,
        (SELECT SUM(Profit) FROM dbo.EcommerceOrders_Staging) AS StagingProfit,
        (SELECT SUM(Profit) FROM dbo.Orders) AS ModelProfit;
END;
