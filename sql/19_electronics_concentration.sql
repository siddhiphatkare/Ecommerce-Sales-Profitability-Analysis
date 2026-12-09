USE [Ecommerce Sales Analysis];
GO
WITH YearlyTotals AS (
    SELECT [Year],
           COUNT(*) AS DeliveredOrders,
           SUM(Revenue) AS TotalDeliveredRevenue,
           SUM(Profit) AS TotalDeliveredProfit,
           SUM(CASE WHEN Category = 'Electronics' THEN Revenue ELSE 0 END) AS ElectronicsRevenue,
           SUM(CASE WHEN Category = 'Electronics' THEN Profit ELSE 0 END) AS ElectronicsProfit,
           SUM(CASE WHEN Category <> 'Electronics' THEN Revenue ELSE 0 END) AS OtherRevenue,
           SUM(CASE WHEN Category <> 'Electronics' THEN Profit ELSE 0 END) AS OtherProfit
    FROM dbo.EcommerceOrders_Staging
    WHERE Order_Status = 'Delivered'
    GROUP BY [Year]
)
SELECT [Year], DeliveredOrders,
       CAST(TotalDeliveredRevenue AS decimal(18,2)) AS TotalDeliveredRevenue,
       CAST(TotalDeliveredProfit AS decimal(18,2)) AS TotalDeliveredProfit,
       CAST(ElectronicsRevenue AS decimal(18,2)) AS ElectronicsRevenue,
       CAST(ElectronicsProfit AS decimal(18,2)) AS ElectronicsProfit,
       CAST(100.0 * ElectronicsRevenue / NULLIF(TotalDeliveredRevenue, 0) AS decimal(10,2)) AS ElectronicsRevenueSharePct,
       CAST(100.0 * ElectronicsProfit / NULLIF(TotalDeliveredProfit, 0) AS decimal(10,2)) AS ElectronicsProfitSharePct,
       CAST(100.0 * ElectronicsProfit / NULLIF(ElectronicsRevenue, 0) AS decimal(10,2)) AS ElectronicsMarginPct,
       CAST(100.0 * OtherProfit / NULLIF(OtherRevenue, 0) AS decimal(10,2)) AS OtherCategoriesMarginPct
FROM YearlyTotals
ORDER BY [Year];
GO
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
