-- ShopSphere Table Creation

USE ShopSphere_Ecommerce_DB;

-- 1. Customers Table
CREATE TABLE IF NOT EXISTS Customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150),
    mobile_number VARCHAR(20),
    city VARCHAR(100),
    registration_date DATE
);

-- 2. Products Table
CREATE TABLE IF NOT EXISTS Products (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100),
    brand VARCHAR(100),
    unit_price DECIMAL(12,2),
    stock_quantity INT
);

-- 3. Orders Table
CREATE TABLE IF NOT EXISTS Orders (
    order_id VARCHAR(30) PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL,
    order_date DATE,
    source_system VARCHAR(30),
    order_status VARCHAR(50),

    CONSTRAINT fk_orders_customer
    FOREIGN KEY (customer_id)
    REFERENCES Customers(customer_id)
);

-- 4. Order Items Table
CREATE TABLE IF NOT EXISTS Order_Items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    product_id VARCHAR(20) NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,

    CONSTRAINT fk_order_items_order
    FOREIGN KEY (order_id)
    REFERENCES Orders(order_id),

    CONSTRAINT fk_order_items_product
    FOREIGN KEY (product_id)
    REFERENCES Products(product_id)
);

-- 5. Payments Table
CREATE TABLE IF NOT EXISTS Payments (
    payment_id VARCHAR(30) PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    payment_date DATE,
    payment_method VARCHAR(50),
    payment_amount DECIMAL(12,2),
    payment_status VARCHAR(50),

    CONSTRAINT fk_payments_order
    FOREIGN KEY (order_id)
    REFERENCES Orders(order_id)
);

-- 6. Deliveries Table
CREATE TABLE IF NOT EXISTS Deliveries (
    delivery_id VARCHAR(30) PRIMARY KEY,
    order_id VARCHAR(30) NOT NULL,
    courier_partner VARCHAR(100),
    dispatch_date DATE,
    delivery_date DATE,
    delivery_status VARCHAR(50),

    CONSTRAINT fk_deliveries_order
    FOREIGN KEY (order_id)
    REFERENCES Orders(order_id)
);

-- Display all created tables
SHOW TABLES;
