-- Drop tables if they already exist to prevent duplicate key/unique constraint errors
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS deliveries;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

-- 1. Create Customer Table
CREATE TABLE IF NOT EXISTS customers (
    CustomerID INTEGER PRIMARY KEY AUTOINCREMENT,
    FullName TEXT NOT NULL,
    PhoneNumber TEXT NOT NULL,
    Address TEXT NOT NULL
);

-- 2. Create Product Table
CREATE TABLE IF NOT EXISTS products (
    ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
    ProductName TEXT NOT NULL,
    UnitPrice REAL NOT NULL
);

-- 3. Create Order Table
CREATE TABLE IF NOT EXISTS orders (
    OrderID INTEGER PRIMARY KEY AUTOINCREMENT,
    OrderDate DATE DEFAULT (DATE('now')),
    CustomerID INTEGER,
    TotalAmount REAL NOT NULL DEFAULT 0.0,
    FOREIGN KEY (CustomerID) REFERENCES customers(CustomerID) ON DELETE CASCADE
);

-- 4. Create Order Items (Junction Table for contains/places)
CREATE TABLE IF NOT EXISTS order_items (
    OrderItemID INTEGER PRIMARY KEY AUTOINCREMENT,
    OrderID INTEGER,
    ProductID INTEGER,
    Quantity INTEGER NOT NULL,
    ItemTotal REAL NOT NULL,
    FOREIGN KEY (OrderID) REFERENCES orders(OrderID) ON DELETE CASCADE,
    FOREIGN KEY (ProductID) REFERENCES products(ProductID)
);

-- 5. Create Delivery Table
CREATE TABLE IF NOT EXISTS deliveries (
    DeliveryID INTEGER PRIMARY KEY AUTOINCREMENT,
    OrderID INTEGER UNIQUE, -- 1-to-1 relationship with Order
    DeliveryAddress TEXT NOT NULL,
    DeliveryDate DATE DEFAULT (DATE('now', '+1 day')),
    FOREIGN KEY (OrderID) REFERENCES orders(OrderID) ON DELETE CASCADE
);

-- 6. Create Payment Table
CREATE TABLE IF NOT EXISTS payments (
    PaymentID INTEGER PRIMARY KEY AUTOINCREMENT,
    OrderID INTEGER,
    PaymentMethod TEXT NOT NULL, -- Cash, Mobile Money, Bank Transfer
    AmountPaid REAL NOT NULL,
    FOREIGN KEY (OrderID) REFERENCES orders(OrderID) ON DELETE CASCADE
);

-- --- SEED DUMMY DATA ---

-- Insert Products
INSERT INTO products (ProductName, UnitPrice) VALUES 
('Kay Ice Standard Sachet Box', 8.50),
('Kay Ice Bottled Water Case (500ml)', 15.00),
('Kay Ice Premium Dispenser Bottle', 22.00);

-- Insert Customers
INSERT INTO customers (FullName, PhoneNumber, Address) VALUES 
('Adusei Benedict', '0244558899', 'East Legon, Accra'),
('Owusu Prince', '0501122334', 'Dzorwulu, Accra'),
('Nsoh Robert', '0207766554', 'Adum, Kumasi'),
('Boateng Prince', '0277334455', 'Airport Residential Area, Accra'),
('Nana Poku', '0555998811', 'Anaji, Takoradi');

-- Insert Orders
INSERT INTO orders (OrderID, OrderDate, CustomerID, TotalAmount) VALUES 
(1, '2026-07-10', 1, 40.50),
(2, '2026-07-12', 2, 22.00),
(3, '2026-07-13', 3, 150.00),
(4, '2026-07-14', 4, 34.00),
(5, '2026-07-15', 5, 0.0);

-- Insert Order Items matching totals
INSERT INTO order_items (OrderID, ProductID, Quantity, ItemTotal) VALUES 
(1, 1, 3, 25.50), -- 3 x 8.50
(1, 2, 1, 15.00), -- 1 x 15.00
(2, 3, 1, 22.00), -- 1 x 22.00
(3, 2, 10, 150.00), -- 10 x 15.00
(4, 1, 4, 34.00); 

-- Insert Deliveries
INSERT INTO deliveries (OrderID, DeliveryAddress, DeliveryDate) VALUES 
(1, 'East Legon, Accra', '2026-07-11'),
(2, 'Dzorwulu, Accra', '2026-07-13'),
(3, 'Adum, Kumasi', '2026-07-14'),
(4, 'Airport Residential Area, Accra', '2026-07-15');

-- Insert Payments
INSERT INTO payments (OrderID, PaymentMethod, AmountPaid) VALUES 
(1, 'Mobile Money', 40.50),
(2, 'Cash', 22.00),
(3, 'Bank Transfer', 150.00);