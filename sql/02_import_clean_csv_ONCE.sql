-- Load the cleaned CSV into staging once
-- Skip the import if staging already has rows
-- SQL Server needs read access to the CSV 
-- Keep all 26 CSV columns in table order
USE [Ecommerce Sales Analysis];
GO
IF OBJECT_ID('dbo.EcommerceOrders_Staging','U') IS NULL
    THROW 50002, 'Create the staging table first (01_create_staging_table.sql).', 1;
GO
IF EXISTS (SELECT 1 FROM dbo.EcommerceOrders_Staging)
    THROW 50003, 'Import skipped: staging table is not empty. Verify rows instead.', 1;

BULK INSERT dbo.EcommerceOrders_Staging
FROM 'E:\E-Commerce Sales & Profitability Analysis\data\processed\ecommerce_sales_cleaned.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDQUOTE = '"',
    CODEPAGE = '65001'
);
GO
SELECT COUNT(*) AS ImportedRows FROM dbo.EcommerceOrders_Staging;
-- Expect 10,000 rows. Check any error before retrying
