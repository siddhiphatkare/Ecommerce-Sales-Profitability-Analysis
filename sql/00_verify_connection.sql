SELECT @@SERVERNAME AS ServerName,
       DB_NAME() AS DatabaseBeforeSwitch,
       SERVERPROPERTY('ProductVersion') AS SQLServerVersion;
GO
IF DB_ID(N'Ecommerce Sales Analysis') IS NULL
    THROW 50001, 'Project database not found on the connected SQL Server.', 1;
GO
USE [Ecommerce Sales Analysis];
GO
SELECT DB_NAME() AS ActiveDatabase;
