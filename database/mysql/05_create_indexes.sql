-- ShopSphere Database Index Creation

USE ShopSphere_Ecommerce_DB;

-- Customers indexes
CREATE INDEX idx_customers_city
ON Customers(city);

-- Products indexes
CREATE INDEX idx_products_category
ON Products(category);

-- Orders indexes
CREATE INDEX idx_orders_customer_id
ON Orders(customer_id);

CREATE INDEX idx_orders_order_date
ON Orders(order_date);

CREATE INDEX idx_orders_source_system
ON Orders(source_system);

-- Payments indexes
CREATE INDEX idx_payments_payment_status
ON Payments(payment_status);

-- Deliveries indexes
CREATE INDEX idx_deliveries_delivery_status
ON Deliveries(delivery_status);

-- Verify indexes
SHOW INDEX FROM Customers;
SHOW INDEX FROM Products;
SHOW INDEX FROM Orders;
SHOW INDEX FROM Payments;
SHOW INDEX FROM Deliveries;
