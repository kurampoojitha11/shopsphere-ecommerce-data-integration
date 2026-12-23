# ShopSphere E-Commerce Data Integration
## Complete Project Report

**Project:** Unified E-Commerce Order and Customer Data Platform  
**Client:** ShopSphere – Online Shopping Platform  
**Hackathon:** Day 03 – E-Commerce Data Integration Challenge

---

## 1. Project Introduction

ShopSphere is an e-commerce business that receives customer orders through multiple platforms, including its website, mobile application, and third-party marketplaces.

Each platform maintains separate information about customers, products, orders, payments, and deliveries. Due to this separation, the company faces difficulties in combining information, tracking transactions, and generating accurate business reports.

This project aims to develop a unified e-commerce data platform that integrates information from different sources into a centralized MySQL database. The integrated data is processed, validated, reconciled, and analyzed to provide meaningful business insights through SQL queries and a Power BI dashboard.

## 2. Problem Statement

ShopSphere faces several data management challenges:

- Duplicate customer records across different platforms.
- Inconsistent product identifiers between website and mobile applications.
- Separate order information across sales channels.
- Payment and order status mismatches.
- Delivery information maintained separately.
- Missing or inconsistent transaction details.
- Difficulty generating consolidated sales and management reports.

These problems affect data accuracy, operational efficiency, and business decision-making.

## 3. Project Objectives

The main objectives are:

1. Collect data from different e-commerce source systems.
2. Profile and understand the source datasets.
3. Integrate website and mobile application orders.
4. Match customer records across platforms.
5. Map inconsistent product identifiers.
6. Clean and transform the source datasets.
7. Handle duplicate records and missing values.
8. Develop a centralized MySQL database.
9. Establish primary and foreign key relationships.
10. Perform SQL-based business analysis.
11. Reconcile orders, payments, and deliveries.
12. Develop a Power BI management dashboard.
13. Generate reliable business reports and insights.

## 4. Project Scope

The project covers the following stages:

- Source data discovery and profiling.
- Customer and product mapping.
- Website and mobile order integration.
- Python-based data cleaning and transformation.
- Data quality validation.
- Centralized MySQL database development.
- SQL business analysis.
- Order and payment reconciliation.
- Missing delivery identification.
- Power BI dashboard development.
- Testing, documentation, and final demonstration.

## 5. Source Datasets

The project uses six major datasets.

| Dataset | Description |
|---|---|
| website_orders.csv | Contains orders received through the ShopSphere website |
| mobile_orders.csv | Contains orders received through the mobile application |
| customers.csv | Contains customer master information |
| products.csv | Contains product master information |
| payments.csv | Contains payment transaction details |
| deliveries.csv | Contains shipment and delivery information |

### 5.1 Website Orders

Contains website order identifiers, customer IDs, product IDs, order dates, quantities, unit prices, and order statuses.

### 5.2 Mobile Orders

Contains mobile order identifiers, customer mobile numbers, item codes, purchase dates, quantities, selling prices, and order statuses.

### 5.3 Customer Master

Contains customer IDs, customer names, email addresses, mobile numbers, cities, and registration dates.

### 5.4 Product Master

Contains product IDs, product names, categories, brands, prices, and stock quantities.

### 5.5 Payment Transactions

Contains payment IDs, order references, payment dates, payment methods, payment amounts, and payment statuses.

### 5.6 Delivery Information

Contains delivery IDs, order references, courier partners, dispatch dates, delivery dates, and delivery statuses.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data exploration, cleaning, transformation, and validation |
| Pandas | Data manipulation and processing |
| MySQL | Centralized relational database |
| SQL | Database operations, validation, and business analysis |
| Power BI | Interactive management dashboard |
| CSV | Source and processed data storage |
| Git | Version control |
| GitHub | Team collaboration and project repository |
| MySQL Workbench | Database development and management |

## 7. Project Architecture

The project follows an end-to-end data integration workflow.

### 7.1 Overall Workflow

**Source Datasets**

Website Orders + Mobile Orders + Customers + Products + Payments + Deliveries

↓

**Data Profiling and Discovery**

Understand dataset structures, formats, missing values, duplicates, and identifiers.

↓

**Data Mapping and Integration**

Match customer records, map product identifiers, and combine website and mobile orders.

↓

**Python Data Processing**

Perform cleaning, duplicate handling, missing value management, transformation, and validation.

↓

**Unified and Cleaned Datasets**

Prepare standardized datasets for centralized storage.

↓

**MySQL Database**

Store customer, product, order, order item, payment, and delivery information.

↓

**SQL Business Analysis**

Analyze sales, customers, products, payments, and delivery performance.

↓

**Reconciliation**

Identify unmatched payments, amount mismatches, missing delivery records, and status inconsistencies.

↓

**Power BI Dashboard**

Present important KPIs and business insights through visualizations.

## 8. Data Integration and Processing

Data integration combines information from different business systems into a common structure.

### 8.1 Customer Mapping

Customer information from different sources is matched using available identifiers, particularly mobile numbers and customer IDs.

Duplicate customer records are investigated to avoid creating multiple records for the same customer.

### 8.2 Product Mapping

Website orders and mobile orders may use different product identifiers.

Mobile item codes are mapped to the corresponding product IDs in the product master using an approved mapping.

Unmatched product identifiers are recorded for investigation.

### 8.3 Order Integration

Website and mobile orders are transformed into a unified order structure.

Common fields include:

- Order ID
- Customer ID
- Product ID
- Order Date
- Quantity
- Unit Price
- Order Status
- Source System

### 8.4 Data Cleaning

Python is used to:

- Identify duplicate records.
- Handle missing values.
- Standardize column names.
- Convert date formats.
- Validate numeric fields.
- Check customer and product references.
- Generate cleaned datasets.

Original raw datasets are preserved, and cleaning is performed on processed copies.

## 9. Centralized Database Design

The project uses MySQL to store the integrated e-commerce information.

**Database Name:** ShopSphere_Ecommerce_DB

The database contains six main tables.

| Table | Purpose |
|---|---|
| Customers | Stores customer information |
| Products | Stores product master information |
| Orders | Stores unified order information |
| Order_Items | Stores products associated with each order |
| Payments | Stores payment transactions |
| Deliveries | Stores shipment and delivery details |

### 9.1 Primary Keys

Each table uses a primary key to uniquely identify its records.

- Customers: customer_id
- Products: product_id
- Orders: order_id
- Order_Items: order_item_id
- Payments: payment_id
- Deliveries: delivery_id

### 9.2 Foreign Key Relationships

The database establishes the following relationships:

- Orders.customer_id references Customers.customer_id.
- Order_Items.order_id references Orders.order_id.
- Order_Items.product_id references Products.product_id.
- Payments.order_id references Orders.order_id.
- Deliveries.order_id references Orders.order_id.

### 9.3 Database Benefits

- Centralized information storage.
- Improved data consistency.
- Reduced unnecessary duplication.
- Reliable relationships between business entities.
- Easier SQL querying and reporting.
- Better data validation.

## 10. SQL Business Analysis

SQL queries are used to answer important business questions.

The analysis covers:

### 10.1 Order Analysis

- Total orders received.
- Orders by sales channel.
- Order status distribution.
- Website versus mobile order comparison.

### 10.2 Customer Analysis

- Total customers.
- Customer-wise spending.
- Highest-spending customers.
- Repeat customers.
- City-wise customer activity.

### 10.3 Product Analysis

- Top-selling products.
- Category-wise sales.
- Product performance.
- Low-stock products.
- Inventory-related insights.

### 10.4 Payment Analysis

- Total payment transactions.
- Payment methods.
- Successful and failed payments.
- Payment amount analysis.

### 10.5 Delivery Analysis

- Total deliveries.
- Delivery status distribution.
- Pending deliveries.
- Delivered and returned orders.
- Missing delivery information.

## 11. Reconciliation and Exception Detection

Reconciliation compares information from different business systems to identify missing or inconsistent records.

The project includes the following checks:

| Reconciliation Check | Purpose |
|---|---|
| Orders without payments | Identify orders that have no matching payment |
| Payments without orders | Identify unmatched payment transactions |
| Payment amount mismatch | Compare order values with payment amounts |
| Cancelled order with successful payment | Identify inconsistent transaction statuses |
| Orders without delivery records | Identify missing delivery information |
| Cancelled order marked as delivered | Identify order and delivery status conflicts |

### Expected Reconciliation Outputs

- Matched order and payment records.
- Unmatched payment records.
- Orders without payments.
- Amount mismatch records.
- Missing delivery records.
- Status mismatch records.
- Reconciliation summary report.

The Reconciliation and Dashboard Analyst is responsible for the reconciliation work, with support from the Database Engineer and SQL Analyst for database queries and validation.

## 12. Power BI Management Dashboard

Power BI is used to develop a management dashboard that presents important business information visually.

### Suggested Dashboard KPIs

| KPI | Description |
|---|---|
| Total Orders | Total number of orders received |
| Total Customers | Number of unique customers |
| Total Revenue | Revenue calculated from valid sales records |
| Total Products | Number of products available |
| Successful Payments | Number of successful payment transactions |
| Failed Payments | Number of failed payment transactions |
| Pending Deliveries | Number of deliveries awaiting completion |
| Delivered Orders | Number of successfully delivered orders |

### Suggested Visualizations

- Orders by sales channel.
- Monthly sales trends.
- Category-wise revenue.
- Top-selling products.
- Customer-wise sales.
- Payment status distribution.
- Delivery status distribution.
- Low-stock product summary.
- Reconciliation exception summary.

The dashboard is intended to help management understand overall business performance and identify operational issues.

## 13. Team Structure and Responsibilities

The project is divided among four members, with each member responsible for a specific stage of the data integration workflow.

### Member 1 – Kuram Poojitha

**Role: Data Integration Engineer**

Responsibilities:

- Source data discovery.
- Source data profiling.
- Customer matching.
- Product mapping.
- Website and mobile order integration.
- Unified dataset generation.

### Member 2 – C Trisha

**Role: Python Developer**

Responsibilities:

- Python-based data cleaning.
- Data transformation.
- Duplicate handling.
- Missing value management.
- Data validation.
- Data quality reporting.

### Member 3 – Twinkle Meska

**Role: Database Engineer and SQL Analyst**

Responsibilities:

- MySQL database creation.
- Database table design.
- Primary and foreign key relationships.
- Data loading.
- Record validation.
- SQL business analysis.

### Member 4 – Kaviya M

**Role: Reconciliation and Dashboard Analyst**

Responsibilities:

- Order and payment reconciliation.
- Mismatch identification.
- Missing delivery detection.
- Reconciliation reporting.
- Power BI dashboard development.

### Shared Team Responsibilities

All four members are responsible for:

- Understanding the complete project workflow.
- Supporting integration and debugging.
- Reviewing data accuracy and final outputs.
- Maintaining individual GitHub commits.
- Participating in project testing.
- Preparing and supporting the final project demonstration.

## 14. Testing and Validation

Testing is performed throughout the project to ensure the accuracy and reliability of the integrated platform.

The testing activities include:

1. Source dataset validation.
2. Customer and product mapping validation.
3. Website and mobile order integration testing.
4. Data cleaning and transformation testing.
5. Duplicate and missing value checks.
6. MySQL table and relationship validation.
7. Database record count verification.
8. SQL query result validation.
9. Payment and order reconciliation testing.
10. Dashboard data validation.

Actual test results and screenshots are documented in the testing report.

## 15. Expected Project Deliverables

The project deliverables include:

- Raw source datasets.
- Source profiling results.
- Customer and product mapping outputs.
- Unified order datasets.
- Cleaned datasets.
- Python integration and processing scripts.
- MySQL database creation scripts.
- Database tables and relationships.
- SQL business analysis queries.
- Reconciliation scripts and reports.
- Power BI management dashboard.
- Architecture diagrams.
- Testing documentation.
- Project reports.
- GitHub repository and README.
- Screenshots and final demonstration.

## 16. Expected Business Benefits

The proposed platform provides the following benefits:

- Centralized e-commerce data management.
- Improved customer record consistency.
- Standardized product and order information.
- Better visibility into sales performance.
- Improved payment monitoring.
- Better delivery tracking.
- Identification of transaction mismatches.
- Improved inventory monitoring.
- More reliable management reporting.
- Better data-driven business decisions.

## 17. Project Status

The project is being implemented through multiple stages.

The final report should be updated with:

- Actual dataset counts.
- Completed integration and cleaning results.
- Confirmed database loading results.
- Executed SQL analysis results.
- Actual reconciliation findings.
- Completed dashboard screenshots.
- Final testing outcomes.

Only verified execution results should be marked as completed or successful.

## 18. Conclusion

The ShopSphere E-Commerce Data Integration project provides an end-to-end approach to combining information from multiple e-commerce platforms.

Through data discovery, integration, Python-based processing, MySQL database development, SQL analysis, reconciliation, and dashboard development, the project aims to establish a unified and reliable data platform.

The collaboration of all four team members supports the development of a centralized solution that improves data consistency, transaction monitoring, business reporting, and management decision-making.
