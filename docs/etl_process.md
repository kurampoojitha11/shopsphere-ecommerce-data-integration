# ETL Process Documentation
## ShopSphere – Unified E-Commerce Data Integration Platform

### 1. Introduction
ETL stands for Extract, Transform, and Load. It is the process of collecting data from different sources, converting it into a consistent format, and storing it in a target database.

The ShopSphere project uses a Python-based ETL workflow to integrate e-commerce data from multiple channels into MySQL.

### 2. ETL Architecture

The project follows this workflow:

**Source CSV Files → Extract → Profile → Map → Transform → Validate → Load into MySQL → SQL Analysis → Dashboard**

### 3. Extract

The extraction stage collects data from six source files:

- `website_orders.csv`
- `mobile_orders.csv`
- `customers.csv`
- `products.csv`
- `payments.csv`
- `deliveries.csv`

The files are stored in:

```text
data/raw/
```

The original source files are preserved to maintain data traceability.

### 4. Data Profiling

Before transformation, the datasets are examined to understand their structure and quality.

Profiling includes:

- Checking row and column counts.
- Identifying duplicate records.
- Detecting missing values.
- Checking column names and data types.
- Examining date formats.
- Identifying inconsistent identifiers.
- Reviewing order, payment, and delivery statuses.

### 5. Data Integration and Mapping

The integration stage combines information from different source systems.

Main activities:

1. Match customer records using verified customer identifiers.
2. Map mobile item codes to Product Master identifiers.
3. Standardize website and mobile order structures.
4. Assign a consistent unified order identifier.
5. Map payment references to unified orders.
6. Map delivery references to unified orders.
7. Preserve the original source-system information.

Unmatched customer, product, order, payment, or delivery references are recorded for investigation.

### 6. Transform

The transformation stage converts source data into a consistent format.

#### 6.1 Data Cleaning
- Remove unnecessary leading and trailing spaces.
- Identify duplicate records.
- Handle missing values according to business rules.
- Validate required fields.
- Check inconsistent identifiers.

#### 6.2 Data Standardization
- Standardize column names.
- Convert dates into a common format.
- Normalize phone number formatting.
- Convert prices and quantities into appropriate numeric types.
- Standardize status values.

#### 6.3 Data Structuring
Prepare the following target datasets:

- `customers_clean.csv`
- `products_clean.csv`
- `orders_clean.csv`
- `order_items_clean.csv`
- `payments_clean.csv`
- `deliveries_clean.csv`

Integrated order and customer datasets are maintained under `data/integrated/`.

### 7. Data Validation

Before loading, the transformed datasets are checked for:

- Unique primary identifiers.
- Valid customer references.
- Valid product references.
- Valid order references.
- Correct date formats.
- Valid numeric values.
- Missing mandatory fields.
- Duplicate business records.

Records that cannot safely be processed are placed in the rejected-records area with an appropriate reason.

### 8. Load

The loading stage stores validated records in the MySQL database:

`ShopSphere_Ecommerce_DB`

Target tables:

1. Customers
2. Products
3. Orders
4. Order_Items
5. Payments
6. Deliveries

Parent tables are loaded before dependent tables to maintain referential integrity.

### 9. SQL Analysis
After loading, SQL queries are used to analyze:

- Orders by sales channel.
- Revenue by product category.
- Top-selling products.
- Repeat customers.
- City-wise sales.
- Payment status.
- Delivery status.
- Low-stock products.

### 10. Reconciliation
Reconciliation checks identify differences between order, payment, and delivery records.

Examples include:

- Orders without payments.
- Payments without matching orders.
- Payment amount differences.
- Orders without delivery information.
- Inconsistent order and delivery statuses.

### 11. Dashboard
Validated database results are used in Power BI to present consolidated business information through charts, cards, and filters.

### 12. ETL Benefits
- Combines data from different channels.
- Improves consistency.
- Reduces manual data processing.
- Supports data quality checks.
- Provides centralized information.
- Enables reliable reporting.

### 13. Conclusion
The ETL process converts separate ShopSphere source files into a structured and integrated database. It creates a foundation for accurate analysis, reconciliation, and management reporting.
