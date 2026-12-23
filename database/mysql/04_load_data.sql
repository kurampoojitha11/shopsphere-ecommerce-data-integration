-- ShopSphere Staging Tables and Data Import

USE ShopSphere_Ecommerce_DB;

-- 1. Website Orders Staging
CREATE TABLE IF NOT EXISTS stg_website_orders (
    website_order_id VARCHAR(50),
    customer_id VARCHAR(50),
    product_id VARCHAR(50),
    order_date VARCHAR(50),
    quantity VARCHAR(30),
    unit_price VARCHAR(50),
    order_status VARCHAR(50)
);

-- 2. Mobile Orders Staging
CREATE TABLE IF NOT EXISTS stg_mobile_orders (
    mobile_order_id VARCHAR(50),
    customer_mobile VARCHAR(50),
    item_code VARCHAR(50),
    purchase_date VARCHAR(50),
    item_quantity VARCHAR(30),
    selling_price VARCHAR(50),
    status VARCHAR(50)
);

-- 3. Customers Staging
CREATE TABLE IF NOT EXISTS stg_customers (
    customer_id VARCHAR(50),
    customer_name VARCHAR(150),
    email VARCHAR(200),
    mobile_number VARCHAR(50),
    city VARCHAR(100),
    registration_date VARCHAR(50)
);

-- 4. Products Staging
CREATE TABLE IF NOT EXISTS stg_products (
    product_id VARCHAR(50),
    product_name VARCHAR(200),
    category VARCHAR(100),
    brand VARCHAR(100),
    unit_price VARCHAR(50),
    stock_quantity VARCHAR(30)
);

-- 5. Payments Staging
CREATE TABLE IF NOT EXISTS stg_payments (
    payment_id VARCHAR(50),
    order_reference VARCHAR(50),
    payment_date VARCHAR(50),
    payment_method VARCHAR(100),
    payment_amount VARCHAR(50),
    payment_status VARCHAR(50)
);

-- 6. Deliveries Staging
CREATE TABLE IF NOT EXISTS stg_deliveries (
    delivery_id VARCHAR(50),
    order_reference VARCHAR(50),
    courier_partner VARCHAR(150),
    dispatch_date VARCHAR(50),
    delivery_date VARCHAR(50),
    delivery_status VARCHAR(50)
);

-- Display staging tables
SHOW TABLES;

-- Verify imported record counts
SELECT 'Website Orders' AS dataset,
       COUNT(*) AS total_records
FROM stg_website_orders

UNION ALL

SELECT 'Mobile Orders', COUNT(*)
FROM stg_mobile_orders

UNION ALL

SELECT 'Customers', COUNT(*)
FROM stg_customers

UNION ALL

SELECT 'Products', COUNT(*)
FROM stg_products

UNION ALL

SELECT 'Payments', COUNT(*)
FROM stg_payments

UNION ALL

SELECT 'Deliveries', COUNT(*)
FROM stg_deliveries;

-- Preview imported data
SELECT * FROM stg_website_orders LIMIT 5;
SELECT * FROM stg_mobile_orders LIMIT 5;
SELECT * FROM stg_customers LIMIT 5;
SELECT * FROM stg_products LIMIT 5;
SELECT * FROM stg_payments LIMIT 5;
SELECT * FROM stg_deliveries LIMIT 5;
