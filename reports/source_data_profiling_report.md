# Source Data Profiling Report

## 1. Project Overview
**Project:** ShopSphere – E-Commerce Data Integration  
**Purpose:** To examine the structure, quality, and consistency of source datasets before integrating them into a centralized database.

## 2. Business Background
ShopSphere sells products through its website, mobile application, and third-party marketplaces. Its business information is maintained in separate datasets, making it difficult to generate consolidated reports.

Source profiling helps identify missing values, duplicate records, inconsistent formats, and identifier mismatches before data processing begins.

## 3. Source Datasets

| Dataset | Important columns | Purpose |
|---|---|---|
| Website Orders | website_order_id, customer_id, product_id, order_date, quantity, unit_price, order_status | Website transactions |
| Mobile Orders | mobile_order_id, customer_mobile, item_code, purchase_date, item_quantity, selling_price, status | Mobile transactions |
| Customers | customer_id, customer_name, email, mobile_number, city, registration_date | Customer details |
| Products | product_id, product_name, category, brand, unit_price, stock_quantity | Product information |
| Payments | payment_id, order_reference, payment_date, payment_method, payment_amount, payment_status | Payment transactions |
| Deliveries | delivery_id, order_reference, courier_partner, dispatch_date, delivery_date, delivery_status | Delivery tracking |

## 4. Initial Dataset Profiling

The following five datasets were available during the initial inspection. The Website Orders dataset was still awaited.

| Dataset | Initial records | Columns | Observation |
|---|---:|---:|---|
| Mobile Orders | 16 | 7 | Mixed date formats and different item identifiers |
| Customers | 16 | 6 | Customer ID C001 appeared more than once |
| Products | 14 | 6 | Product IDs differ from mobile item codes |
| Payments | 20 | 6 | Reference W9999 was unmatched during initial inspection |
| Deliveries | 19 | 6 | Two missing dispatch dates and eight missing delivery dates |
| Website Orders | Not available | 7 expected | Awaiting source file |

*These are initial observations, not final database import counts.*

## 5. Dataset Observations

### 5.1 Mobile Orders
- Contains 16 records and 7 columns.
- Uses `mobile_order_id`, `customer_mobile`, and `item_code`.
- Different date formats require standardization.
- Mobile item codes must be mapped to product master IDs.
- Customer mobile numbers must be matched to valid customer records.

### 5.2 Customers
- Contains 16 records and 6 columns.
- Customer ID C001 appeared more than once.
- Duplicate records must be investigated using customer name, email, mobile number, and other available details.
- Records should not be deleted without confirming the duplicate.

### 5.3 Products
- Contains 14 records.
- Product IDs follow a different format from mobile item codes.
- A verified product mapping is required before integration.

### 5.4 Payments
- Contains 20 records.
- Payment reference W9999 was unmatched during initial inspection.
- Payment references must be mapped to valid canonical order IDs.

### 5.5 Deliveries
- Contains 19 records.
- Two records had missing dispatch dates.
- Eight records had missing delivery dates.
- Missing delivery dates must be checked against delivery status. An order still in transit may legitimately have no delivery date.

## 6. Profiling Activities
The team should perform:
1. Record and column count verification.
2. Data type inspection.
3. Missing-value identification.
4. Duplicate detection.
5. Date format validation.
6. Numeric value validation.
7. Status and category analysis.
8. Customer and product reference checks.
9. Order, payment, and delivery reference checks.

## 7. Challenges Identified
- Different source column names.
- Different customer and product identifiers.
- Inconsistent date formats.
- Possible duplicate customer records.
- Unmatched payment references.
- Missing delivery dates.
- Website Orders dataset not yet available during initial profiling.

## 8. Conclusion
Initial profiling identified several data quality and integration challenges. These issues must be addressed through mapping, cleaning, validation, and reconciliation before loading the final database.

**Prepared by:** ShopSphere Project Team  
**Last updated:** 23 December 2026
