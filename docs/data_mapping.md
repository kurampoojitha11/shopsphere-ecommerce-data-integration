# Data Mapping Documentation
## ShopSphere – Unified E-Commerce Data Integration Platform

### 1. Introduction
Data mapping defines how information from different source systems is converted into a common structure before integration.

ShopSphere receives website and mobile orders with different column names and identifiers. Mapping ensures that equivalent business fields are represented consistently.

### 2. Source-to-Target Mapping: Website Orders

| Source Column | Target Column | Description |
|---|---|---|
| website_order_id | order_id | Website order identifier mapped to the unified order identifier |
| customer_id | customer_id | Customer identifier |
| product_id | product_id | Product identifier |
| order_date | order_date | Standardized order date |
| quantity | quantity | Purchased quantity |
| unit_price | unit_price | Unit selling price |
| order_status | order_status | Standardized order status |
| — | source_system | Set to Website |

### 3. Source-to-Target Mapping: Mobile Orders

| Source Column | Target Column | Description |
|---|---|---|
| mobile_order_id | order_id | Mobile order identifier mapped to the unified order identifier |
| customer_mobile | customer_id | Resolve mobile number against the Customer Master |
| item_code | product_id | Map mobile item code against the Product Master |
| purchase_date | order_date | Standardized purchase date |
| item_quantity | quantity | Purchased quantity |
| selling_price | unit_price | Unit selling price |
| status | order_status | Standardized order status |
| — | source_system | Set to Mobile |

**Important:** Mobile customer and product mappings must be based on verified source records or an approved cross-reference table. Identifiers must not be guessed.

### 4. Customer Master Mapping

| Source Column | Target Column | Description |
|---|---|---|
| customer_id | customer_id | Customer identifier |
| customer_name | customer_name | Customer name |
| email | email | Customer email |
| mobile_number | mobile_number | Standardized mobile number |
| city | city | Customer city |
| registration_date | registration_date | Standardized registration date |

### 5. Product Master Mapping

| Source Column | Target Column | Description |
|---|---|---|
| product_id | product_id | Product identifier |
| product_name | product_name | Product name |
| category | category | Product category |
| brand | brand | Product brand |
| unit_price | unit_price | Standard product price |
| stock_quantity | stock_quantity | Available stock |

### 6. Payment Mapping

| Source Column | Target Column | Description |
|---|---|---|
| payment_id | payment_id | Payment identifier |
| order_reference | order_id | Map to unified order identifier |
| payment_date | payment_date | Standardized payment date |
| payment_method | payment_method | Payment method |
| payment_amount | payment_amount | Payment amount |
| payment_status | payment_status | Standardized payment status |

### 7. Delivery Mapping

| Source Column | Target Column | Description |
|---|---|---|
| delivery_id | delivery_id | Delivery identifier |
| order_reference | order_id | Map to unified order identifier |
| courier_partner | courier_partner | Courier name |
| dispatch_date | dispatch_date | Standardized dispatch date |
| delivery_date | delivery_date | Standardized delivery date |
| delivery_status | delivery_status | Standardized delivery status |

### 8. Standardization Rules

1. Standardize column names using lowercase and underscores.
2. Convert dates into a consistent date format.
3. Remove unnecessary spaces from text fields.
4. Standardize phone number formats before customer matching.
5. Convert prices and payment amounts into numeric values.
6. Standardize order and payment status values using approved categories.
7. Maintain consistent product identifiers.
8. Preserve source-system information for each order.

### 9. Customer Matching Rules
Customer records are matched using the following priority:

1. Existing customer ID, when available and verified.
2. Normalized mobile number.
3. Email address, after normalization and duplicate checks.

Potential matches must be reviewed before merging. Conflicting customer details should be retained for investigation rather than incorrectly combined.

### 10. Product Mapping Rules
- Website product IDs are matched with Product Master product IDs.
- Mobile item codes are mapped through an approved product cross-reference.
- Unmatched item codes are recorded as exceptions.
- Product mappings must be validated before database loading.

### 11. Unified Order Identifier
Each integrated order must have a unique identifier in the central Orders table.

The source order identifier and source system should be retained so that the original transaction can be traced.

Payment and delivery references must resolve to this same unified order identifier.

### 12. Conclusion
Data mapping creates a consistent structure across all ShopSphere datasets. It enables reliable integration, reduces identifier inconsistencies, and supports accurate database relationships and business reporting.
