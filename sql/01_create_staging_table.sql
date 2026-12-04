-- Create the 26-column staging table if it's missing
-- Safe to rerun with an existing table
USE [Ecommerce Sales Analysis];
GO
IF OBJECT_ID('dbo.EcommerceOrders_Staging','U') IS NULL
BEGIN
    CREATE TABLE dbo.EcommerceOrders_Staging (
        Order_ID VARCHAR(30) NOT NULL PRIMARY KEY,
        Order_Date DATE,
        [Year] INT,
        [Month] INT,
        [Quarter] VARCHAR(10),
        Season VARCHAR(30),
        Customer_ID VARCHAR(30),
        Customer_Gender VARCHAR(30),
        Customer_Segment VARCHAR(50),
        Region VARCHAR(100),
        Country VARCHAR(100),
        Category VARCHAR(100),
        Sub_Category VARCHAR(100),
        Product_Name VARCHAR(200),
        Unit_Price DECIMAL(18,2),
        Quantity INT,
        Discount DECIMAL(5,2),
        Revenue DECIMAL(18,2),
        Cost DECIMAL(18,2),
        Profit DECIMAL(18,2),
        [Profit_Margin_%] DECIMAL(7,2),
        Shipping_Cost DECIMAL(18,2),
        Shipping_Method VARCHAR(50),
        Shipping_Days INT,
        Payment_Method VARCHAR(50),
        Order_Status VARCHAR(30)
    );
END;
GO
SELECT COUNT(*) AS CurrentRows FROM dbo.EcommerceOrders_Staging;
-- Expect 10,000 rows after import, or 0 before
