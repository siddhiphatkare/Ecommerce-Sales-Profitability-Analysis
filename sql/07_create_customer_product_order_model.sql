-- Build the customer, product, and order tables
-- Run after checking the staging import
-- Safe to rerun. Loads only empty tables
-- Synthetic product IDs use category, subcategory, and name
-- Keep gender and segment on the order since they can vary
USE [Ecommerce Sales Analysis];
GO
IF OBJECT_ID('dbo.EcommerceOrders_Staging','U') IS NULL
    THROW 50004, 'Staging table not found.', 1;
IF NOT EXISTS (SELECT 1 FROM dbo.EcommerceOrders_Staging)
    THROW 50005, 'Staging table is empty. Import data first.', 1;
GO
IF OBJECT_ID('dbo.Customers','U') IS NULL
BEGIN
    CREATE TABLE dbo.Customers (
        Customer_ID VARCHAR(30) NOT NULL PRIMARY KEY
    );
END;
GO
IF NOT EXISTS (SELECT 1 FROM dbo.Customers)
BEGIN
    INSERT INTO dbo.Customers (Customer_ID)
    SELECT DISTINCT Customer_ID
    FROM dbo.EcommerceOrders_Staging;
END;
GO
IF OBJECT_ID('dbo.Products','U') IS NULL
BEGIN
    CREATE TABLE dbo.Products (
        Product_ID INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
        Category VARCHAR(100) NOT NULL,
        Sub_Category VARCHAR(100) NOT NULL,
        Product_Name VARCHAR(200) NOT NULL,
        CONSTRAINT UQ_EcommerceProductGrouping
            UNIQUE (Category, Sub_Category, Product_Name)
    );
END;
GO
IF NOT EXISTS (SELECT 1 FROM dbo.Products)
BEGIN
    INSERT INTO dbo.Products (Category, Sub_Category, Product_Name)
    SELECT DISTINCT Category, Sub_Category, Product_Name
    FROM dbo.EcommerceOrders_Staging;
END;
GO
IF OBJECT_ID('dbo.Orders','U') IS NULL
BEGIN
    CREATE TABLE dbo.Orders (
        Order_ID VARCHAR(30) NOT NULL PRIMARY KEY,
        Order_Date DATE NOT NULL,
        [Year] INT NOT NULL, [Month] INT NOT NULL,
        [Quarter] VARCHAR(10), Season VARCHAR(30),
        Customer_ID VARCHAR(30) NOT NULL,
        Product_ID INT NOT NULL,
        Customer_Gender VARCHAR(30), Customer_Segment VARCHAR(50),
        Region VARCHAR(100), Country VARCHAR(100),
        Unit_Price DECIMAL(18,2), Quantity INT, Discount DECIMAL(5,2),
        Revenue DECIMAL(18,2), Cost DECIMAL(18,2), Profit DECIMAL(18,2),
        [Profit_Margin_%] DECIMAL(7,2), Shipping_Cost DECIMAL(18,2),
        Shipping_Method VARCHAR(50), Shipping_Days INT,
        Payment_Method VARCHAR(50), Order_Status VARCHAR(30),
        CONSTRAINT FK_EcommerceOrders_Customers
            FOREIGN KEY(Customer_ID) REFERENCES dbo.Customers(Customer_ID),
        CONSTRAINT FK_EcommerceOrders_Products
            FOREIGN KEY(Product_ID) REFERENCES dbo.Products(Product_ID)
    );
END;
GO
-- Can every staging row match a product and customer?
IF EXISTS (
    SELECT 1
    FROM dbo.EcommerceOrders_Staging AS s
    LEFT JOIN dbo.Customers AS c ON c.Customer_ID = s.Customer_ID
    LEFT JOIN dbo.Products AS p
        ON p.Category = s.Category
       AND p.Sub_Category = s.Sub_Category
       AND p.Product_Name = s.Product_Name
    WHERE c.Customer_ID IS NULL OR p.Product_ID IS NULL
)
    THROW 50006, 'Unmatched customer/product mapping. Investigate first.', 1;
GO
IF NOT EXISTS (SELECT 1 FROM dbo.Orders)
BEGIN
    INSERT INTO dbo.Orders (
        Order_ID, Order_Date, [Year], [Month], [Quarter], Season,
        Customer_ID, Product_ID, Customer_Gender, Customer_Segment,
        Region, Country, Unit_Price, Quantity, Discount,
        Revenue, Cost, Profit, [Profit_Margin_%], Shipping_Cost,
        Shipping_Method, Shipping_Days, Payment_Method, Order_Status
    )
    SELECT s.Order_ID, s.Order_Date, s.[Year], s.[Month], s.[Quarter], s.Season,
           s.Customer_ID, p.Product_ID, s.Customer_Gender, s.Customer_Segment,
           s.Region, s.Country, s.Unit_Price, s.Quantity, s.Discount,
           s.Revenue, s.Cost, s.Profit, s.[Profit_Margin_%], s.Shipping_Cost,
           s.Shipping_Method, s.Shipping_Days, s.Payment_Method, s.Order_Status
    FROM dbo.EcommerceOrders_Staging AS s
    INNER JOIN dbo.Products AS p
       ON p.Category = s.Category
      AND p.Sub_Category = s.Sub_Category
      AND p.Product_Name = s.Product_Name;
END;
GO
SELECT 'Staging' AS TableName, COUNT(*) AS Rows FROM dbo.EcommerceOrders_Staging
UNION ALL SELECT 'Customers', COUNT(*) FROM dbo.Customers
UNION ALL SELECT 'Products', COUNT(*) FROM dbo.Products
UNION ALL SELECT 'Orders', COUNT(*) FROM dbo.Orders;
-- Expect 10,000 rows in both staging and Orders
