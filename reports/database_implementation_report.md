# Database Implementation Report

## 1. Introduction

The ShopSphere E-Commerce Data Integration project uses MySQL as its centralized relational database.

The database stores customer, product, order, payment, and delivery information from multiple sales channels.

## 2. Database Details

**Database Name:** ShopSphere_Ecommerce_DB

**Database Management System:** MySQL

## 3. Database Tables

The database contains six main tables.

### 3.1 Customers

Stores customer master information.

| Column | Data Type | Constraint |
|---|---|---|
| customer_id | VARCHAR(20) | Primary Key |
| customer_name | VARCHAR(100) | NOT NULL |
| email | VARCHAR(150) | |
| mobile_number | VARCHAR(20) | |
| city | VARCHAR(100) | |
| registration_date | DATE | |

### 3.2 Products

Stores product master information.

| Column | Data Type | Constraint |
|---|---|---|
| product_id | VARCHAR(20) | Primary Key |
| product_name | VARCHAR(150) | NOT NULL |
| category | VARCHAR(100) | |
| brand | VARCHAR(100) | |
| unit_price | DECIMAL(12,2) | |
| stock_quantity | INT | |

### 3.3 Orders

Stores unified order information.

| Column | Data Type | Constraint |
|---|---|---|
| order_id | VARCHAR(30) | Primary Key |
| customer_id | VARCHAR(20) | Foreign Key |
| order_date | DATE | |
| source_system | VARCHAR(30) | |
| order_status | VARCHAR(50) | |

### 3.4 Order_Items

Stores individual products associated with orders.

| Column | Data Type | Constraint |
|---|---|---|
| order_item_id | INT | Primary Key, Auto Increment |
| order_id | VARCHAR(30) | Foreign Key |
| product_id | VARCHAR(20) | Foreign Key |
| quantity | INT | NOT NULL |
| unit_price | DECIMAL(12,2) | NOT NULL |

### 3.5 Payments

Stores payment transaction information.

| Column | Data Type | Constraint |
|---|---|---|
| payment_id | VARCHAR(30) | Primary Key |
| order_id | VARCHAR(30) | Foreign Key |
| payment_date | DATE | |
| payment_method | VARCHAR(50) | |
| payment_amount | DECIMAL(12,2) | |
| payment_status | VARCHAR(50) | |

### 3.6 Deliveries

Stores shipment and delivery information.

| Column | Data Type | Constraint |
|---|---|---|
| delivery_id | VARCHAR(30) | Primary Key |
| order_id | VARCHAR(30) | Foreign Key |
| courier_partner | VARCHAR(100) | |
| dispatch_date | DATE | |
| delivery_date | DATE | |
| delivery_status | VARCHAR(50) | |

## 4. Relationships

- Customers to Orders: One-to-Many.
- Orders to Order_Items: One-to-Many.
- Products to Order_Items: One-to-Many.
- Orders to Payments: One-to-Many.
- Orders to Deliveries: One-to-Many.

## 5. Database Implementation Steps

1. Create the ShopSphere_Ecommerce_DB database.
2. Create the six main tables.
3. Define primary keys.
4. Define foreign key relationships.
5. Create indexes for frequently queried columns.
6. Prepare and validate cleaned datasets.
7. Load parent records before dependent records.
8. Verify record counts and relationships.

## 6. Database Validation

Validation includes:

- Checking table structures.
- Checking primary keys.
- Checking foreign key relationships.
- Verifying loaded record counts.
- Identifying duplicate identifiers.
- Checking for orphan records.

## 7. Benefits

- Centralized storage.
- Reduced data duplication.
- Improved data consistency.
- Easier business analysis.
- Better payment and delivery tracking.
- Reliable reporting.

## 8. Conclusion

The centralized MySQL database provides a structured foundation for storing and analyzing ShopSphere's e-commerce information.
