# ShopSphere – Power BI Dashboard Documentation

## 1. Project Overview

**Project Name:** Unified E-Commerce Order and Customer Data Platform  
**Client:** ShopSphere – Online Shopping Platform  
**Dashboard Tool:** Microsoft Power BI Desktop  
**Database:** MySQL  
**Project Type:** E-Commerce Data Integration and Business Intelligence

The ShopSphere Power BI Dashboard provides business insights into orders, customers, products, payments, revenue, and deliveries.

The dashboard uses cleaned and integrated e-commerce datasets to help management understand sales performance, customer behavior, product performance, and operational issues.

## 2. Dashboard Objectives

- Monitor total orders and revenue.
- Analyze customer purchasing patterns.
- Identify top-performing products.
- Track payment success, pending, and failed transactions.
- Monitor delivery performance.
- Identify operational issues and business opportunities.

## 3. Data Sources

The dashboard is designed to use the following cleaned datasets:

| Dataset | Description |
|---|---|
| customers_clean.csv | Cleaned customer information |
| products_clean.csv | Product details and prices |
| orders_clean.csv | Integrated order information |
| order_items_clean.csv | Order quantities and line totals |
| payments_clean.csv | Payment transactions |
| deliveries_clean.csv | Delivery information |

**Data preparation:** Duplicate records were removed, date formats were standardized, and invalid or unresolved references were identified.

## 4. Dashboard Pages

### Page 1 – Executive Overview

Displays the overall business performance.

Key metrics:
- Total Orders
- Total Revenue
- Total Customers
- Total Products
- Successful Payments

Visualizations:
- Revenue by month
- Orders by status
- Revenue by source system
- Overall business KPI cards

### Page 2 – Sales Analysis

Analyzes order and sales performance.

Visualizations:
- Daily or monthly sales trend
- Revenue by product category
- Orders by status
- Sales by order source

### Page 3 – Customer Analysis

Provides insights into customer activity.

Visualizations:
- Customers by city
- Orders by customer
- Revenue by customer
- Customer registration trends

### Page 4 – Product Analysis

Analyzes product performance.

Visualizations:
- Top-selling products
- Revenue by product
- Sales by category
- Product stock quantity

### Page 5 – Payment Analysis

Monitors payment transactions.

Visualizations:
- Payments by status
- Payment amount by method
- Successful, failed, and pending payments
- Unmatched payment references

### Page 6 – Delivery Analysis

Monitors order delivery operations.

Visualizations:
- Deliveries by status
- Orders by courier partner
- Delivered versus in-transit orders
- Orders without delivery records
- Unresolved mobile order references

## 5. Key Performance Indicators (KPIs)

| KPI | Description |
|---|---|
| Total Orders | Number of unique orders |
| Total Revenue | Sum of order line totals |
| Total Customers | Number of unique customers |
| Total Products | Number of unique products |
| Successful Payments | Count of successful transactions |
| Pending Payments | Count of pending transactions |
| Failed Payments | Count of failed transactions |
| Delivered Orders | Number of delivered orders |
| Pending Deliveries | Number of orders not yet delivered |

**Important:** Revenue should be calculated from order items, not by blindly summing all payment amounts. Payment status and unresolved order references should be considered separately.

## 6. Data Quality and Limitations

The current mobile_orders.csv file contains rejected-record information instead of valid mobile order transactions.

Therefore:
- The integrated order dataset currently contains 10 unique website orders.
- Mobile transactions are not included in the sales analysis.
- Mobile payment and delivery references are marked as unresolved.
- PAY014 is an orphan payment because its order reference W9999 does not exist.
- Duplicate customer and website order records were identified and removed.
- W1006 has no delivery record in the supplied dataset.

These limitations should be displayed transparently rather than presenting incomplete information as confirmed business results.

## 7. Business Insights

The dashboard is intended to help management:

- Understand revenue and sales trends.
- Identify popular products and categories.
- Recognize customer purchasing patterns.
- Monitor payment failures and pending transactions.
- Detect missing delivery information.
- Improve data quality and operational efficiency.

## 8. Conclusion

The ShopSphere Power BI Dashboard converts integrated e-commerce data into meaningful business insights. It supports better decision-making by providing a consolidated view of sales, customers, products, payments, and deliveries.

The dashboard can be expanded when valid mobile order data becomes available.
