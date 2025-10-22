CREATE TABLE dbo.order_items_noisy (
    OrderItemID INT PRIMARY KEY,
    OrderID INT NOT NULL,
    ProductID INT NOT NULL,
    Quantity INT NULL,
    UnitPrice DECIMAL(18,2) NULL,
    ShipCountry NVARCHAR(100) NULL
);
