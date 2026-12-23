# Data Processing Report

## 1. Introduction

Data processing involves cleaning, transforming, validating, and preparing raw source datasets for integration into the centralized ShopSphere database.

The process ensures that data from the website, mobile application, customer master, product master, payment system, and delivery system follows a consistent structure.

## 2. Objectives

- Clean raw datasets.
- Handle missing and duplicate records.
- Standardize column names and data types.
- Convert inconsistent date formats.
- Validate customer and product identifiers.
- Prepare clean datasets for MySQL loading.

## 3. Data Processing Workflow

### Step 1: Data Collection

Collect the six source datasets and store them in the raw data folder.

### Step 2: Data Exploration

Examine:
- Number of records.
- Column names.
- Data types.
- Missing values.
- Duplicate records.
- Unique identifiers.

### Step 3: Data Cleaning

Perform the following operations:

- Remove confirmed duplicate records.
- Standardize column names.
- Handle missing values based on business rules.
- Correct inconsistent date formats.
- Validate numeric fields.
- Identify invalid customer and product references.

### Step 4: Data Transformation

Transform source data into a common structure.

Examples:
- website_order_id and mobile_order_id become order_id.
- purchase_date becomes order_date.
- item_quantity becomes quantity.
- selling_price becomes unit_price.

### Step 5: Data Validation

Check:
- Required fields are available.
- Identifiers are valid.
- Dates follow the expected format.
- Prices and quantities are valid.
- Foreign key references can be resolved.

### Step 6: Data Loading Preparation

Save validated datasets in the cleaned folder before loading them into MySQL.

## 4. Data Processing Outputs

| Output File | Description |
|---|---|
| customers_clean.csv | Cleaned customer information |
| products_clean.csv | Cleaned product information |
| orders_clean.csv | Unified order information |
| order_items_clean.csv | Order and product details |
| payments_clean.csv | Cleaned payment transactions |
| deliveries_clean.csv | Cleaned delivery information |
| rejected_records.csv | Records requiring further investigation |

## 5. Data Processing Principles

- Original raw datasets must remain unchanged.
- Cleaning must be performed on copies.
- Unresolved records must be documented.
- Missing values must be handled using business rules.
- Data must be validated before database loading.

## 6. Conclusion

The data processing stage prepares consistent and reliable datasets for centralized storage. It reduces inconsistencies and supports accurate reporting and reconciliation.
