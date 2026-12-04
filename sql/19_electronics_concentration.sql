-- Check how much Electronics adds to delivered sales and profit each year.
USE [Ecommerce Sales Analysis];
GO
-- Track Electronics sales share and margin by year
SELECT [Year],
       COUNT(*) AS DeliveredOrders,
       CAST(SUM(Revenue) AS decimal(18,2)) AS TotalDeliveredRevenue,
       CAST(SUM(Profit) AS decimal(18,2)) AS TotalDeliveredProfit,
       CAST(SUM(CASE WHEN Category='Electronics' THEN Revenue ELSE 0 END) AS decimal(18,2)) AS ElectronicsRevenue,
       CAST(SUM(CASE WHEN Category='Electronics' THEN Profit ELSE 0 END) AS decimal(18,2)) AS ElectronicsProfit,
       CAST(100.0*SUM(CASE WHEN Category='Electronics' THEN Revenue ELSE 0 END)
                 /NULLIF(SUM(Revenue),0) AS decimal(10,2)) AS ElectronicsRevenueSharePct,
       CAST(100.0*SUM(CASE WHEN Category='Electronics' THEN Profit ELSE 0 END)
                 /NULLIF(SUM(Profit),0) AS decimal(10,2)) AS ElectronicsProfitSharePct,
       CAST(100.0*SUM(CASE WHEN Category='Electronics' THEN Profit ELSE 0 END)
                 /NULLIF(SUM(CASE WHEN Category='Electronics' THEN Revenue ELSE 0 END),0) AS decimal(10,2)) AS ElectronicsMarginPct,
       CAST(100.0*SUM(CASE WHEN Category<>'Electronics' THEN Profit ELSE 0 END)
                 /NULLIF(SUM(CASE WHEN Category<>'Electronics' THEN Revenue ELSE 0 END),0) AS decimal(10,2)) AS OtherCategoriesMarginPct
FROM dbo.EcommerceOrders_Staging
WHERE Order_Status='Delivered'
GROUP BY [Year]
ORDER BY [Year];
-- Check annual delivered counts, sales, and profit against monthly_sales_summary.csv
GO
-- Category shares should add to about 100%
WITH CategoryTotals AS (
    SELECT Category, COUNT(*) AS DeliveredOrders, SUM(Revenue) AS Revenue, SUM(Profit) AS NetProfit
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status='Delivered'
    GROUP BY Category
)
SELECT Category, DeliveredOrders,
       CAST(Revenue AS decimal(18,2)) AS Revenue,
       CAST(NetProfit AS decimal(18,2)) AS NetProfit,
       CAST(100.0*Revenue/NULLIF(SUM(Revenue) OVER (),0) AS decimal(10,2)) AS RevenueSharePct,
       CAST(100.0*NetProfit/NULLIF(Revenue,0) AS decimal(10,2)) AS WeightedMarginPct
FROM CategoryTotals
ORDER BY Revenue DESC;
-- Expect 63.91% of delivered sales from Electronics
