-- Check the import against the Python totals
USE [Ecommerce Sales Analysis];
GO
SELECT COUNT(*) AS TotalRows,
       COUNT(DISTINCT Order_ID) AS UniqueOrders,
       SUM(Revenue) AS RecordedRevenue_AllStatuses,
       SUM(Profit) AS RecordedProfit_AllStatuses
FROM dbo.EcommerceOrders_Staging;
-- Expect 10,000 rows, 10,000 unique IDs, 5,284,387.70 revenue, and 1,437,638.31 profit

SELECT Order_Status,
       COUNT(*) AS Orders,
       SUM(Revenue) AS RecordedRevenue,
       SUM(Profit) AS RecordedProfit,
       CAST(100.0 * COUNT(*) /
            NULLIF((SELECT COUNT(*) FROM dbo.EcommerceOrders_Staging),0)
            AS DECIMAL(6,2)) AS ShareOfOrdersPct
FROM dbo.EcommerceOrders_Staging
GROUP BY Order_Status
ORDER BY Orders DESC;
-- Expect 6,273 delivered, 1,857 returned, 962 processing, and 908 cancelled
