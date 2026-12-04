-- Pull the headline order and financial totals
-- Leave currency unspecified until verified
-- Use the revenue recorded in the dataset
USE [Ecommerce Sales Analysis];
GO
WITH Metrics AS (
    SELECT COUNT(*) AS AllOrders,
           SUM(Revenue) AS RecordedRevenue_AllStatuses,
           SUM(Profit) AS RecordedProfit_AllStatuses,
           SUM(CASE WHEN Order_Status='Delivered' THEN 1 ELSE 0 END) AS DeliveredOrders,
           SUM(CASE WHEN Order_Status='Delivered' THEN Revenue ELSE 0 END) AS DeliveredRevenue,
           SUM(CASE WHEN Order_Status='Delivered' THEN Profit ELSE 0 END) AS DeliveredProfit,
           SUM(CASE WHEN Order_Status='Returned' THEN 1 ELSE 0 END) AS ReturnedOrders,
           SUM(CASE WHEN Order_Status='Cancelled' THEN 1 ELSE 0 END) AS CancelledOrders,
           SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS AllLossMakingOrders
    FROM dbo.EcommerceOrders_Staging
)
SELECT AllOrders, RecordedRevenue_AllStatuses, RecordedProfit_AllStatuses,
       DeliveredOrders, DeliveredRevenue, DeliveredProfit,
       CAST(100.0 * DeliveredProfit / NULLIF(DeliveredRevenue,0)
            AS DECIMAL(8,2)) AS DeliveredProfitMarginPct,
       CAST(DeliveredRevenue / NULLIF(CAST(DeliveredOrders AS DECIMAL(18,2)),0)
            AS DECIMAL(18,2)) AS DeliveredAOV,
       ReturnedOrders, CancelledOrders,
       CAST(100.0*ReturnedOrders/NULLIF(AllOrders,0)
            AS DECIMAL(7,2)) AS ReturnedStatusSharePct,
       CAST(100.0*CancelledOrders/NULLIF(AllOrders,0)
            AS DECIMAL(7,2)) AS CancelledStatusSharePct,
       AllLossMakingOrders
FROM Metrics;
-- Match these against the Python totals
-- Expect 10,000 total orders, 6,273 delivered, and 3,308,169.75 delivered revenue
-- Expect 909,034.36 delivered profit and 5,284,387.70 recorded revenue
