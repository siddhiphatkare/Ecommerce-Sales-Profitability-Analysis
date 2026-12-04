-- Check order status, shipping, and regional sales
-- Returns use the recorded status. Refund amounts are unavailable
USE [Ecommerce Sales Analysis];
GO
-- Compare status shares by category
SELECT Category,
       COUNT(*) AS RecordedOrders,
       SUM(CASE WHEN Order_Status = 'Delivered' THEN 1 ELSE 0 END) AS DeliveredOrders,
       SUM(CASE WHEN Order_Status = 'Returned' THEN 1 ELSE 0 END) AS ReturnedOrders,
       SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) AS CancelledOrders,
       CAST(100.0 * SUM(CASE WHEN Order_Status = 'Returned' THEN 1 ELSE 0 END)
            / NULLIF(COUNT(*),0) AS DECIMAL(7,2)) AS ReturnedStatusSharePct
FROM dbo.EcommerceOrders_Staging
GROUP BY Category
ORDER BY ReturnedStatusSharePct DESC;

-- Compare shipping days and cost by method for delivered orders
SELECT Shipping_Method,
       COUNT(*) AS DeliveredOrders,
       CAST(AVG(CAST(Shipping_Days AS DECIMAL(10,2))) AS DECIMAL(10,2)) AS AvgShippingDays,
       CAST(AVG(Shipping_Cost) AS DECIMAL(10,2)) AS AvgShippingCost,
       SUM(Revenue) AS DeliveredRevenue
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
GROUP BY Shipping_Method
ORDER BY AvgShippingDays ASC;
-- We need a promised date to tell if a shipment was late

-- Compare delivered sales and profit by geography
SELECT Region, Country,
       COUNT(*) AS DeliveredOrders,
       SUM(Revenue) AS DeliveredRevenue,
       SUM(Profit) AS DeliveredProfit,
       CAST(100.0*SUM(Profit)/NULLIF(SUM(Revenue),0)
            AS DECIMAL(8,2)) AS MarginPct
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status = 'Delivered'
GROUP BY Region, Country
ORDER BY DeliveredRevenue DESC;
