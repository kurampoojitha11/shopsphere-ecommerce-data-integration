# Testing Report
## Project: ShopSphere – Unified E-Commerce Data Integration Platform

### 1. Introduction
This report documents the testing approach for the ShopSphere E-Commerce Data Integration project. Testing is performed to verify that data from website orders, mobile orders, customer records, product records, payment transactions, and delivery information is correctly integrated, cleaned, stored, and analyzed.

### 2. Testing Objectives
- Verify that all source datasets can be read successfully.
- Check for duplicate records and missing values.
- Validate customer and product mapping.
- Verify that website and mobile orders are integrated correctly.
- Ensure that cleaned data follows the required formats.
- Verify MySQL tables, primary keys, and foreign keys.
- Validate data loading into the database.
- Test SQL queries used for business analysis.
- Identify payment, order, and delivery mismatches.
- Ensure that dashboard figures match the underlying data.

### 3. Testing Scope

| Testing Area | Description |
|---|---|
| Source Data Testing | Verify the structure and availability of input CSV files. |
| Data Profiling Testing | Check record counts, columns, duplicates, and missing values. |
| Integration Testing | Verify website and mobile order integration. |
| Data Cleaning Testing | Check duplicate handling, missing values, and format standardization. |
| Database Testing | Verify tables, primary keys, foreign keys, and relationships. |
| Data Loading Testing | Confirm that processed records are loaded correctly. |
| SQL Testing | Validate business analysis queries and their results. |
| Reconciliation Testing | Identify unmatched orders, payments, and deliveries. |
| Dashboard Testing | Verify that dashboard metrics represent the source data accurately. |

### 4. Test Cases

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC01 | Check availability of source CSV files | Required files should be available | Pending verification |
| TC02 | Check source dataset column names | Columns should match the expected structure | Pending verification |
| TC03 | Identify duplicate customer records | Duplicate records should be identified | Pending verification |
| TC04 | Check missing values | Missing values should be reported and handled according to rules | Pending verification |
| TC05 | Validate customer matching | Customer records should be matched using reliable identifiers | Pending verification |
| TC06 | Validate product mapping | Website product IDs and mobile item codes should map correctly | Pending verification |
| TC07 | Integrate website and mobile orders | Both channels should appear in the unified order dataset | Pending verification |
| TC08 | Validate date formats | Dates should follow a consistent format | Pending verification |
| TC09 | Validate order records | Each order should have a valid unique order identifier | Pending verification |
| TC10 | Verify MySQL table creation | Required database tables should exist | Pending verification |
| TC11 | Verify primary and foreign keys | Database relationships should be correctly enforced | Pending verification |
| TC12 | Verify data loading | Valid processed records should be inserted into the correct tables | Pending verification |
| TC13 | Test SQL business queries | Queries should return accurate results | Pending verification |
| TC14 | Identify payments without matching orders | Unmatched payment references should be reported | Pending verification |
| TC15 | Identify orders without payments | Orders with no matching payment should be reported | Pending verification |
| TC16 | Validate payment amount matching | Amount differences should be identified | Pending verification |
| TC17 | Validate delivery information | Missing or inconsistent delivery records should be reported | Pending verification |
| TC18 | Validate dashboard figures | Dashboard metrics should match validated database results | Pending verification |

### 5. Data Quality Testing

The following checks are included in the data quality testing process:

- **Duplicate Check:** Identify repeated records using suitable business keys.
- **Missing Value Check:** Identify empty or NULL values in important columns.
- **Format Check:** Validate dates, phone numbers, prices, and identifiers.
- **Uniqueness Check:** Ensure that primary key values are unique.
- **Referential Integrity Check:** Ensure that foreign key values refer to valid parent records.
- **Consistency Check:** Verify that order, payment, and delivery statuses do not contain unexplained conflicts.

Missing values should not automatically be deleted. Their handling depends on the field and business rules. For example, a missing delivery date may be valid when an order is still in transit.

### 6. Database Testing

The MySQL database `ShopSphere_Ecommerce_DB` is tested for the following:

1. Verify that the database is created successfully.
2. Verify the existence of the six required tables:
   - Customers
   - Products
   - Orders
   - Order_Items
   - Payments
   - Deliveries
3. Verify primary key constraints.
4. Verify foreign key relationships.
5. Check whether duplicate primary key records are rejected.
6. Check whether invalid foreign key references are rejected.
7. Verify the number of records loaded into each table.
8. Run sample SELECT queries to confirm that stored records can be retrieved.

### 7. SQL Query Testing

SQL queries are tested to validate the business requirements.

| Query Area | Testing Purpose |
|---|---|
| Order Analysis | Verify order counts by sales channel and order status. |
| Customer Analysis | Identify repeat customers and city-wise sales. |
| Product Analysis | Identify top-selling products and low-stock products. |
| Revenue Analysis | Calculate sales and revenue using valid order records. |
| Payment Analysis | Analyze payment methods, successful payments, and failures. |
| Delivery Analysis | Identify delivered, pending, and returned orders. |
| Business Insights | Verify combined business metrics and trends. |

The query results should be checked against the underlying records and agreed business rules.

### 8. Reconciliation Testing

Reconciliation testing checks whether related business records are consistent.

The following scenarios are included:

- Orders without matching payment records.
- Payments without matching orders.
- Payment amounts that do not match order amounts.
- Cancelled orders with successful payments.
- Paid orders without delivery records.
- Cancelled orders marked as delivered.

Known unmatched references, such as the payment reference `W9999` identified during earlier data inspection, should be checked against the final integrated order dataset.

Reconciliation exceptions should be reported for investigation rather than silently removed.

### 9. Dashboard Testing

The Power BI dashboard should be checked for:

- Correct total order count.
- Correct revenue calculations.
- Website versus mobile order comparison.
- Top-selling products.
- Customer and city-wise sales.
- Payment status distribution.
- Delivery status distribution.
- Correct filtering and interaction between visuals.

Dashboard values should be compared with validated SQL query results.

### 10. Defect and Issue Tracking

Any issue identified during testing should be recorded with:

| Field | Description |
|---|---|
| Issue ID | Unique issue reference |
| Issue Description | Details of the problem |
| Affected Component | Dataset, Python script, MySQL, SQL, or dashboard |
| Severity | High, Medium, or Low |
| Corrective Action | Steps taken to resolve the issue |
| Status | Open, In Progress, or Resolved |

### 11. Testing Evidence

Screenshots and execution evidence should be maintained in the following folders:

```text
screenshots/
├── python_execution/
├── integration_results/
├── mysql_execution/
├── sql_results/
├── reconciliation_results/
└── final_dashboard/
```

Recommended evidence includes:

- Source dataset profiling output.
- Python cleaning and transformation results.
- Unified dataset preview.
- MySQL database and table creation.
- Successful data loading verification.
- Primary and foreign key verification.
- SQL query execution results.
- Reconciliation output.
- Final Power BI dashboard.

### 12. Testing Responsibilities

| Team Member | Testing Responsibility |
|---|---|
| Kuram Poojitha – Data Integration Engineer | Verify source data profiling, customer matching, product mapping, and order integration. |
| C Trisha – Python Developer | Verify data cleaning, transformation, duplicate handling, missing values, and validation scripts. |
| Twinkle Meska – Database Engineer and SQL Analyst | Verify MySQL tables, constraints, data loading, record counts, and SQL query results. |
| Kaviya M – Reconciliation and Dashboard Analyst | Verify reconciliation rules, mismatch reports, and Power BI dashboard metrics. |

All team members should review the integrated workflow and support final testing.

### 13. Testing Status

Testing is considered complete only after the relevant test cases have been executed, results reviewed, and defects addressed.

| Testing Phase | Current Status |
|---|---|
| Source Data Testing | Verification required |
| Data Profiling | Initial profiling performed; final counts need confirmation |
| Data Integration | Pending final validation |
| Data Cleaning | Pending final validation |
| Database Testing | Pending execution evidence |
| SQL Testing | Pending execution evidence |
| Reconciliation Testing | Pending execution evidence |
| Dashboard Testing | Pending execution evidence |

*Note: Test cases and expected results are documented here. The statuses must be updated based on actual execution. This report does not claim that unverified tests have passed.*

### 14. Conclusion

Testing is an important part of the ShopSphere E-Commerce Data Integration project. It helps ensure that data from multiple sales channels is accurate, consistent, and reliable.

The testing process covers source data validation, integration, cleaning, database implementation, SQL analysis, reconciliation, and dashboard verification. Completing these checks will improve data quality and provide reliable information for business decision-making.

**Project:** ShopSphere – Unified E-Commerce Data Integration Platform  
**Document:** Testing Report  
**Status:** In Progress
