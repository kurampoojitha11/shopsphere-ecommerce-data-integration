# ShopSphere – E-Commerce Data Integration and Analytics

![Project](https://img.shields.io/badge/Project-E--Commerce%20Data%20Integration-blue)
![Database](https://img.shields.io/badge/Database-MySQL-orange)
![Language](https://img.shields.io/badge/Language-Python-yellow)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

## 1. Project Overview

**ShopSphere – E-Commerce Data Integration and Analytics** is a data engineering project designed to integrate e-commerce data from multiple sales channels into a centralized database.

ShopSphere operates through:
- Website
- Mobile application
- Third-party marketplaces

Each platform maintains separate information about customers, products, orders, payments, and deliveries. This creates challenges in maintaining consistent records and generating consolidated business reports.

This project aims to build a centralized data integration system that combines information from different sources, cleans and standardizes the data, stores it in a MySQL database, and generates meaningful business insights through SQL analysis and dashboards.

## 2. Business Problem

ShopSphere faces several data management challenges:

- Duplicate customer records across different platforms.
- Inconsistent product identifiers between website and mobile applications.
- Orders stored in separate systems.
- Payment and order status mismatches.
- Missing or inconsistent delivery information.
- Difficulty generating consolidated sales reports.
- Lack of a unified view of customer purchasing behaviour.

### Proposed Solution

The project addresses these challenges through a centralized data integration and analytics pipeline.

The solution includes:

1. Collecting data from multiple source datasets.
2. Profiling and understanding source data.
3. Mapping customer, product, and order identifiers.
4. Cleaning and transforming inconsistent records.
5. Integrating website and mobile orders.
6. Loading validated records into a centralized MySQL database.
7. Performing SQL-based business analysis.
8. Reconciling orders, payments, and deliveries.
9. Generating a management dashboard.

## 3. Project Objectives

- Build a unified view of e-commerce operations.
- Integrate data from multiple sales channels.
- Identify and remove confirmed duplicate records.
- Standardize customer and product identifiers.
- Improve data quality and consistency.
- Design a relational MySQL database.
- Establish primary key and foreign key relationships.
- Analyze sales, revenue, customers, and products.
- Detect payment and delivery discrepancies.
- Provide consolidated business insights through a dashboard.

## 4. System Architecture

The project follows a structured data engineering workflow:

**Source Data → Data Ingestion → Data Profiling → Data Integration → Data Cleaning → MySQL Database → SQL Analysis → Reconciliation → Dashboard**

Architecture diagrams are available in the `architecture/` directory.

| Diagram | Description |
|---|---|
| system_architecture.png | Overall system architecture |
| data_integration_flow.png | End-to-end data processing workflow |
| database_schema.png | Relational database structure |
| reconciliation_workflow.png | Order, payment, and delivery reconciliation |

## 5. Dataset Description

The project uses six source datasets.

| Dataset | Description |
|---|---|
| website_orders.csv | Orders placed through the website |
| mobile_orders.csv | Orders placed through the mobile application |
| customers.csv | Customer master information |
| products.csv | Product master information |
| payments.csv | Payment transaction records |
| deliveries.csv | Delivery and shipment information |

### Data Integration Challenges

The datasets may contain:

- Duplicate customer records.
- Different customer identifiers.
- Different product identifiers.
- Inconsistent date formats.
- Missing values.
- Invalid quantities or prices.
- Unmatched order references.
- Payment amount mismatches.
- Missing delivery records.

These conditions are handled through profiling, mapping, cleaning, validation, and reconciliation.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and integration |
| Pandas | Data cleaning and transformation |
| MySQL | Centralized relational database |
| SQL | Data validation and business analysis |
| Power BI | Management dashboard |
| Git | Version control |
| GitHub | Source code collaboration and project submission |

## 7. Project Workflow

### Stage 1 – Source Data Profiling
- Load all available source datasets.
- Inspect rows, columns, and data types.
- Identify missing values and duplicate records.
- Understand differences between website and mobile datasets.

### Stage 2 – Data Mapping and Integration
- Map customer identifiers.
- Map product identifiers.
- Standardize order identifiers.
- Integrate website and mobile order records.
- Maintain source-system information.

### Stage 3 – Data Cleaning and Transformation
- Remove confirmed duplicate records.
- Standardize dates and formats.
- Validate prices and quantities.
- Handle missing and invalid values.
- Separate rejected records for investigation.

### Stage 4 – Centralized Database Development
Create the `ShopSphere_Ecommerce_DB` MySQL database.

The database contains six main relational tables:

1. Customers
2. Products
3. Orders
4. Order_Items
5. Payments
6. Deliveries

Primary keys, foreign keys, and indexes are implemented to maintain data integrity and improve query performance.

### Stage 5 – SQL Business Analysis
Perform analysis to identify:

- Total orders by sales channel.
- Revenue by day and month.
- Top-selling products.
- Category-wise sales.
- Top customers by purchase value.
- Payment method performance.
- Failed and pending payments.
- Delivery status distribution.
- City-wise sales performance.
- Repeat customer behaviour.
- Low-stock products with high sales.

### Stage 6 – Reconciliation
Validate relationships between orders, payments, and deliveries.

Identify:
- Orders without payments.
- Payments without matching orders.
- Payment amount mismatches.
- Cancelled orders with successful payments.
- Paid orders without delivery information.
- Cancelled orders marked as delivered.

### Stage 7 – Management Dashboard
Develop a consolidated dashboard containing:

- Total orders.
- Total revenue.
- Website versus mobile sales.
- Monthly revenue trends.
- Top-performing products.
- Category-wise sales.
- Customer analysis.
- Payment status.
- Delivery status.
- Reconciliation exceptions.

## 8. Repository Structure

```text
ShopSphere_Ecommerce_Data_Integration/
│
├── data/
│   ├── raw/
│   ├── integrated/
│   ├── cleaned/
│   └── rejected/
│
├── integration/
│   ├── 01_source_data_profiling.py
│   ├── 02_customer_mapping.py
│   ├── 03_product_mapping.py
│   ├── 04_order_integration.py
│   └── 05_integration_validation.py
│
├── python/
│   ├── 01_data_exploration.py
│   ├── 02_data_cleaning.py
│   ├── 03_data_transformation.py
│   ├── 04_data_validation.py
│   └── 05_data_quality_summary.py
│
├── database/
│   ├── schema/
│   │   ├── database_schema.sql
│   │   └── database_schema.png
│   │
│   └── mysql/
│       ├── 01_create_database.sql
│       ├── 02_create_tables.sql
│       ├── 03_create_relationships.sql
│       ├── 04_load_data.sql
│       └── 05_create_indexes.sql
│
├── sql/
│   ├── 01_data_validation.sql
│   ├── 02_order_analysis.sql
│   ├── 03_customer_analysis.sql
│   ├── 04_product_analysis.sql
│   ├── 05_revenue_analysis.sql
│   ├── 06_payment_analysis.sql
│   ├── 07_delivery_analysis.sql
│   └── 08_business_insights.sql
│
├── reconciliation/
│   ├── 01_order_payment_matching.py
│   ├── 02_amount_mismatch_detection.py
│   ├── 03_order_delivery_matching.py
│   ├── 04_reconciliation_validation.py
│   └── reconciliation_summary.py
│
├── dashboard/
│   ├── ShopSphere_Dashboard.pbix
│   ├── dashboard_documentation.md
│   └── dashboard_screenshots/
│
├── reports/
│   ├── source_data_profiling_report.md
│   ├── data_mapping_report.md
│   ├── data_quality_report.md
│   ├── data_processing_report.md
│   ├── database_implementation_report.md
│   ├── business_analysis_report.md
│   ├── reconciliation_report.md
│   ├── testing_report.md
│   ├── project_report.md
│   └── individual_contributions.md
│
├── architecture/
│   ├── system_architecture.png
│   ├── data_integration_flow.png
│   ├── database_schema.png
│   ├── reconciliation_workflow.png
│   └── README.md
│
├── docs/
│   ├── project_introduction.md
│   ├── dataset_dictionary.md
│   ├── data_mapping.md
│   ├── database_documentation.md
│   ├── etl_process.md
│   ├── reconciliation_rules.md
│   ├── business_requirements.md
│   └── project_documentation.md
│
├── tests/
│   ├── test_data_cleaning.py
│   ├── test_data_integration.py
│   ├── test_database.py
│   └── test_reconciliation.py
│
├── screenshots/
│   ├── python_execution/
│   ├── integration_results/
│   ├── mysql_execution/
│   ├── sql_results/
│   ├── reconciliation_results/
│   └── final_dashboard/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Installation and Setup

### Prerequisites

Install the following software:

- Python 3.10 or later.
- MySQL Server.
- MySQL Workbench.
- Git.
- Power BI Desktop (for dashboard development).

### Step 1 – Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd ShopSphere_Ecommerce_Data_Integration
```

### Step 2 – Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 – Configure MySQL

Start MySQL Server and open MySQL Workbench.

Execute the SQL scripts in the following order:

```text
database/mysql/
    01_create_database.sql
    02_create_tables.sql
    03_create_relationships.sql
    04_load_data.sql
    05_create_indexes.sql
```

Ensure that the required cleaned datasets are available before loading production tables.

### Step 5 – Run the Data Processing Pipeline

Run the Python scripts in the required order after confirming their input paths and dependencies:

```bash
python integration/01_source_data_profiling.py
python integration/02_customer_mapping.py
python integration/03_product_mapping.py
python integration/04_order_integration.py
python integration/05_integration_validation.py
```

Then execute the cleaning and transformation scripts in the `python/` directory.

### Step 6 – Execute SQL Analysis

Open the SQL scripts in MySQL Workbench and execute the required validation and business analysis queries.

### Step 7 – Run Reconciliation

Execute the reconciliation scripts after the integrated orders, payments, and delivery records have been loaded and mapped.

### Step 8 – Open the Dashboard

Open `dashboard/ShopSphere_Dashboard.pbix` using Power BI Desktop once the dashboard file has been created.

**Note:** Execution order and file paths may need to be adjusted to match the final implementation.

## 10. Database Design

The centralized database uses a relational model.

| Table | Purpose |
|---|---|
| Customers | Stores customer details |
| Products | Stores product information |
| Orders | Stores unified order information |
| Order_Items | Stores products belonging to each order |
| Payments | Stores payment transactions |
| Deliveries | Stores delivery information |

The database uses:
- Primary keys to uniquely identify records.
- Foreign keys to establish relationships.
- Indexes to improve query performance.
- Data validation to maintain consistency.

Refer to `database/schema/database_schema.png` for the entity relationship diagram.

## 11. Data Quality and Reconciliation Rules

The project validates the following conditions:

| Validation | Expected action |
|---|---|
| Duplicate customer | Identify and remove confirmed duplicates |
| Unmapped product | Investigate product mapping |
| Missing customer reference | Flag for review |
| Invalid price | Reject or investigate |
| Invalid quantity | Reject or investigate |
| Payment without order | Report as unmatched payment |
| Order without payment | Report as missing payment |
| Amount mismatch | Flag for reconciliation |
| Missing delivery | Report as delivery exception |
| Status mismatch | Flag for investigation |

Rejected and unresolved records should be retained with their reasons rather than silently discarded.

## 12. Reports and Documentation

The `reports/` directory contains project deliverables, including:

- Source data profiling report.
- Data mapping report.
- Data quality report.
- Data processing report.
- Database implementation report.
- Business analysis report.
- Reconciliation report.
- Testing report.
- Final project report.
- Individual contribution report.

The `docs/` directory contains technical documentation for the project's data model, ETL process, business requirements, and reconciliation rules.

## 13. Testing and Validation

The `tests/` directory contains test scripts for:

- Data cleaning.
- Data integration.
- Database validation.
- Reconciliation logic.

The project should validate:
- Record counts before and after processing.
- Primary key uniqueness.
- Foreign key integrity.
- Customer and product mapping.
- Order and payment matching.
- Payment amount consistency.
- Delivery status consistency.

## 14. Team Contributions

The project is divided into four major responsibility areas:

| Role | Responsibilities |
|---|---|
| Data Integration Engineer | Source integration, identifier mapping, and unified datasets |
| Python Developer | Data cleaning, transformation, and validation |
| Database Engineer and SQL Analyst | MySQL database design, table relationships, data loading, SQL queries, and business analysis |
| Data Analyst | Business reporting, dashboard development, and insights |

All team members should understand the complete data pipeline and be able to explain their individual contributions.

## 15. Expected Project Deliverables

- Source data profiling.
- Customer and product mapping.
- Unified order datasets.
- Cleaned and transformed datasets.
- Centralized MySQL database.
- SQL validation and business analysis queries.
- Reconciliation scripts and exception reports.
- Management dashboard.
- Architecture diagrams.
- Technical documentation.
- Testing evidence and screenshots.
- Final project report and demonstration.

## 16. Future Enhancements

Possible improvements include:

- Automated incremental data ingestion.
- Scheduled ETL execution.
- Real-time order and payment synchronization.
- Cloud-based data storage.
- Advanced sales forecasting.
- Customer segmentation.
- Automated data quality monitoring.

## 17. Project Status

This repository is being developed as part of the ShopSphere E-Commerce Data Integration Hackathon.

Individual components and deliverables are updated as implementation progresses. Refer to the repository for the latest scripts, reports, screenshots, and dashboard artifacts.

---

**ShopSphere – E-Commerce Data Integration and Analytics**

*Building a unified view of e-commerce data through integration, database engineering, and analytics.*
