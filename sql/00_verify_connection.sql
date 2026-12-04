-- Check which server and database I'm using
-- `USE` switches the query context
SELECT @@SERVERNAME AS ServerName,
       DB_NAME() AS DatabaseBeforeSwitch,
       SERVERPROPERTY('ProductVersion') AS SQLServerVersion;
GO
IF DB_ID(N'Ecommerce Sales Analysis') IS NULL
    THROW 50001, 'Project database not found. Check its name in SSMS.', 1;
GO
USE [Ecommerce Sales Analysis];
GO
SELECT DB_NAME() AS ActiveDatabase;
-- Expect Ecommerce Sales Analysis
    