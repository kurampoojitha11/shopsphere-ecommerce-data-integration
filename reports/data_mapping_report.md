# Data Mapping and Integration Report

## 1. Introduction
ShopSphere receives data from different sales and operational systems. Each system uses different column names, identifiers, and formats.

Data mapping converts these different structures into a common format so that the records can be integrated and stored in one centralized database.

## 2. Objectives
- Identify common fields across source datasets.
- Map source columns to target database columns.
- Standardize customer, product, and order identifiers.
- Combine website and mobile orders.
- Map payment and delivery references.
- Maintain consistency across all integrated records.

## 3. Source-to-Target Mapping

### 3.1 Website Orders

| Source column | Target column | Transformation |
|---|---|---|
| website_order_id | order_id | Map to canonical order ID |
| customer_id | customer_id | Match customer master |
| product_id | product_id | Match product master |
| order_date | order_date | Standardize date |
| quantity | quantity | Convert to integer |
| unit_price | unit_price | Convert to decimal |
| order_status | order_status | Standardize status |
| — | source_system | Website |

### 3.2 Mobile Orders

| Source column | Target column | Transformation |
|---|---|---|
| mobile_order_id | order_id | Map to canonical order ID |
| customer_mobile | customer_id | Resolve through customer mapping |
| item_code | product_id | Resolve through product mapping |
| purchase_date | order_date | Standardize date |
| item_quantity | quantity | Convert to integer |
| selling_price | unit_price | Convert to decimal |
| status | order_status | Standardize status |
| — | source_system | Mobile App |

### 3.3 Customer Master

| Source column | Target column |
|---|---|
| customer_id | customer_id |
| customer_name | customer_name |
| email | email |
| mobile_number | mobile_number |
| city | city |
| registration_date | registration_date |

### 3.4 Product Master

| Source column | Target column |
|---|---|
| product_id | product_id |
| product_name | product_name |
| category | category |
| brand | brand |
| unit_price | unit_price |
| stock_quantity | stock_quantity |

### 3.5 Payment Transactions

| Source column | Target column |
|---|---|
| payment_id | payment_id |
| order_reference | order_id |
| payment_date | payment_date |
| payment_method | payment_method |
| payment_amount | payment_amount |
| payment_status | payment_status |

### 3.6 Delivery Information

| Source column | Target column |
|---|---|
| delivery_id | delivery_id |
| order_reference | order_id |
| courier_partner | courier_partner |
| dispatch_date | dispatch_date |
| delivery_date | delivery_date |
| delivery_status | delivery_status |

## 4. Unified Database Structure

The integrated data will be stored in six main tables:

1. Customers
2. Products
3. Orders
4. Order_Items
5. Payments
6. Deliveries

## 5. Identifier Mapping Strategy

### Customer Mapping
Website customer IDs and mobile customer numbers must resolve to the same customer master record where they represent the same person.

### Product Mapping
Mobile `item_code` values must be mapped to product master `product_id` values using an approved mapping file.

### Order Mapping
Website and mobile order references must be associated with canonical order IDs.

### Payment and Delivery Mapping
Payment and delivery `order_reference` values must be converted to valid canonical order IDs before final database loading.

**Important:** Unknown mappings must be flagged for review. They must not be guessed.

## 6. Data Standardization
- Dates: YYYY-MM-DD.
- Monetary values: decimal format.
- Quantities: integer values.
- Text: remove unnecessary leading and trailing spaces.
- Statuses: use consistent approved labels.
- Source channels: Website and Mobile App.

## 7. Mapping Challenges
- Different order ID formats.
- Mobile customer numbers instead of customer IDs.
- Mobile item codes instead of product IDs.
- Unmatched payment and delivery references.
- Inconsistent source field names.

## 8. Conclusion
Data mapping creates a common structure across all ShopSphere source systems. It is essential for accurate database relationships, business reporting, and reconciliation.

**Prepared by:** Project Team  
**Last updated:** 23 December 2026
