
-- =====================================================
-- PROJECT: ShopSphere E-Commerce Data Integration
-- FILE: database_schema.sql
-- PURPOSE: Complete database schema creation
-- =====================================================

-- 1. Create Database
CREATE DATABASE IF NOT EXISTS ShopSphere_Ecommerce_DB;

USE ShopSphere_Ecommerce_DB;

-- =====================================================
-- 2. CUSTOMERS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS Customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150),
    mobile_number VARCHAR(20),
    city VARCHAR(100),
    registration_date DATE
) ENGINE=InnoDB;

-- =====================================================
-- 3. PRODUCTS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS Products (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100),
    brand VARCHAR(100),
    unit_price DECIMAL(12,2),
    stock_quantity INT
) ENGINE=InnoDB;

-- =====================================================
-- 4. ORDERS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS Orders (
    order_id VARCHAR(30) PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL,
    order_date DATE,
    source_system VARCHAR(30),
    order_status VARCHAR(50),

    CONSTRAINT fk_orders_customers
        FOREIGN KEY (customer_id)
        REFERENCES Customers(customer_id)
) ENGINE=InnoDB;

-- =====================================================
-- 5. ORDER_ITEMS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS Order_Items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    product_id VARCHAR(20) NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,

    CONSTRAINT fk_orderitems_orders
        FOREIGN KEY (order_id)
        REFERENCES Orders(order_id),

    CONSTRAINT fk_orderitems_products
        FOREIGN KEY (product_id)
        REFERENCES Products(product_id)
) ENGINE=InnoDB;

-- =====================================================
-- 6. PAYMENTS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS Payments (
    payment_id VARCHAR(30) PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    payment_date DATE,
    payment_method VARCHAR(50),
    payment_amount DECIMAL(12,2),
    payment_status VARCHAR(50),

    CONSTRAINT fk_payments_orders
        FOREIGN KEY (order_id)
        REFERENCES Orders(order_id)
) ENGINE=InnoDB;

-- =====================================================
-- 7. DELIVERIES TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS Deliveries (
    delivery_id VARCHAR(30) PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    courier_partner VARCHAR(100),
    dispatch_date DATE,
    delivery_date DATE,
    delivery_status VARCHAR(50),

    CONSTRAINT fk_deliveries_orders
        FOREIGN KEY (order_id)
        REFERENCES Orders(order_id)
) ENGINE=InnoDB;

-- =====================================================
-- 8. VERIFY DATABASE AND TABLES
-- =====================================================

USE ShopSphere_Ecommerce_DB;

SHOW TABLES;

DESCRIBE Customers;
DESCRIBE Products;
DESCRIBE Orders;
DESCRIBE Order_Items;
DESCRIBE Payments;
DESCRIBE Deliveries;

-- =====================================================
-- END OF DATABASE SCHEMA
-- =====================================================
