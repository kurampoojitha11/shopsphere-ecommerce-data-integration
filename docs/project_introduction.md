# Project Documentation
## ShopSphere – Unified E-Commerce Data Integration Platform

### 1. Project Overview
ShopSphere is a unified e-commerce data integration project designed to combine information from multiple sales channels into a centralized MySQL database.

The project processes website orders, mobile orders, customer information, product details, payment transactions, and delivery information.

Python is used for data processing, MySQL for centralized storage, SQL for business analysis, and Power BI for dashboard visualization.

### 2. Project Architecture

The overall project follows this architecture:

```text
Website Orders ──────┐
Mobile Orders ───────┤
Customer Master ─────┤
Product Master ──────┼──> Source Data Profiling
Payment Data ────────┤             |
Delivery Data ───────┘             v
                            Data Integration
                                   |
                                   v
                          Python Data Processing
                                   |
                                   v
                           Data Validation
                                   |
                                   v
                            MySQL Database
                                   |
                    ┌──────────────┴──────────────┐
                    v                             v
              SQL Analysis                 Reconciliation
                    |                             |
                    └──────────────┬──────────────┘
                                   v
                              Power BI
                              Dashboard
```

### 3. Project Technology

| Technology | Application |
|---|---|
| Python | Data integration and transformation |
| Pandas | Data processing |
| MySQL | Relational database |
| SQL | Data retrieval and business analysis |
| Power BI | Business intelligence dashboard |
| Git | Version control |
| GitHub | Source code management and collaboration |

### 4. Source Datasets

The project processes six datasets:

| Dataset | Purpose |
|---|---|
| Website Orders | Website purchase information |
| Mobile Orders | Mobile application purchase information |
| Customers | Customer master details |
| Products | Product and inventory details |
| Payments | Payment transaction information |
| Deliveries | Shipment and delivery information |

### 5. Data Processing Workflow

#### Step 1: Source Data Collection
Collect the six source CSV files and store them in `data/raw/`.

#### Step 2: Data Profiling
Examine dataset structures, record counts, missing values, duplicate records, and inconsistent formats.

#### Step 3: Data Mapping
Map customer identifiers, product identifiers, order references, and common field names.

#### Step 4: Data Integration
Combine website and mobile order information into a unified structure.

#### Step 5: Data Cleaning
Use Python to standardize data formats, handle duplicates, validate missing values, and transform records.

#### Step 6: Database Creation
Create the `ShopSphere_Ecommerce_DB` database and the six required relational tables.

#### Step 7: Data Loading
Load validated customer and product master records before dependent order, payment, and delivery records.

#### Step 8: SQL Analysis
Execute SQL queries to generate business insights.

#### Step 9: Reconciliation
Compare order, payment, and delivery information to identify exceptions.

#### Step 10: Dashboard Development
Use Power BI to create consolidated business reports.

### 6. Database Design

The centralized database contains:

- Customers
- Products
- Orders
- Order_Items
- Payments
- Deliveries

Primary keys uniquely identify records, while foreign keys maintain relationships between related tables.

### 7. Business Analysis

The project supports:

- Order analysis by sales channel.
- Product performance analysis.
- Customer purchasing behavior.
- Revenue analysis.
- Payment transaction analysis.
- Delivery status analysis.
- Inventory-related insights.
- Business performance reporting.

### 8. Reconciliation

The reconciliation process identifies:

- Orders without payments.
- Payments without matching orders.
- Payment amount mismatches.
- Cancelled orders with successful payments.
- Paid orders without delivery records.
- Cancelled orders marked as delivered.

Exceptions are documented for further investigation.

### 9. Team Responsibilities

| Member | Role | Responsibilities |
|---|---|---|
| Kuram Poojitha | Data Integration Engineer | Source discovery, profiling, customer matching, product mapping, website/mobile order integration, and unified dataset generation |
| C Trisha | Python Developer | Python cleaning, transformation, duplicate handling, missing value management, data validation, and data-quality reporting |
| Twinkle Meska | Database Engineer and SQL Analyst | MySQL database creation, table design, primary and foreign keys, data loading, record validation, and SQL business analysis |
| Kaviya M | Reconciliation and Dashboard Analyst | Order-payment reconciliation, mismatch identification, missing delivery detection, reconciliation reporting, and Power BI dashboard development |

All members support integration testing, debugging, code review, GitHub collaboration, and final project presentation.

### 10. Repository Organization

The GitHub repository is organized into the following main folders:

```text
ShopSphere_Ecommerce_Data_Integration/
├── data/
│   ├── raw/
│   ├── integrated/
│   ├── cleaned/
│   └── rejected/
├── integration/
├── python/
├── database/
│   ├── schema/
│   └── mysql/
├── sql/
├── reconciliation/
├── dashboard/
├── reports/
├── architecture/
├── docs/
├── tests/
├── screenshots/
├── requirements.txt
├── .gitignore
└── README.md
```

### 11. Testing and Validation
Testing covers source data profiling, integration, cleaning, database relationships, data loading, SQL queries, reconciliation, and dashboard metrics.

Screenshots and execution evidence are organized in the `screenshots/` folder.

### 12. Expected Project Outcomes
- Centralized e-commerce database.
- Integrated website and mobile orders.
- Standardized customer and product information.
- Improved data quality.
- Reliable SQL business insights.
- Order, payment, and delivery exception reports.
- Consolidated Power BI dashboard.

### 13. Future Enhancements
- Integrate real-time order data.
- Add additional marketplace sources.
- Automate scheduled ETL workflows.
- Implement advanced sales forecasting.
- Add customer segmentation.
- Improve automated data-quality monitoring.

### 14. Conclusion
The ShopSphere project demonstrates an end-to-end data integration workflow using Python, MySQL, SQL, and Power BI. It combines fragmented e-commerce information into a centralized platform and supports data-driven business decisions.

**Project Name:** ShopSphere – Unified E-Commerce Data Integration Platform  
**Project Type:** E-Commerce Data Engineering and Analytics  
**Status:** In Progress
