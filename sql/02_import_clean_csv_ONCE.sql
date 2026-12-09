-- SQL Server needs read access to the CSV 
-- Keep all 26 CSV columns in table order
USE [Ecommerce Sales Analysis];
GO
IF OBJECT_ID('dbo.EcommerceOrders_Staging','U') IS NULL
    THROW 50002, 'Create the staging table first (01_create_staging_table.sql).', 1;
GO
IF NOT EXISTS (SELECT 1 FROM dbo.EcommerceOrders_Staging)
BEGIN
    BULK INSERT dbo.EcommerceOrders_Staging
    FROM 'E:\E-Commerce Sales & Profitability Analysis\data\processed\ecommerce_sales_cleaned.csv'
    WITH (
        FORMAT = 'CSV',
        FIRSTROW = 2,
        FIELDQUOTE = '"',
        CODEPAGE = '65001'
    );
END
ELSE
    PRINT 'Import skipped because staging already has rows.';

SELECT COUNT(*) AS CurrentStagingRows FROM dbo.EcommerceOrders_Staging;
