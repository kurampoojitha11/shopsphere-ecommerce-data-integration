# Reconciliation Rules
## ShopSphere – Unified E-Commerce Data Integration Platform

### 1. Introduction
Reconciliation is the process of comparing related records from different datasets to identify missing information, mismatches, and inconsistencies.

In the ShopSphere project, reconciliation focuses on validating order, payment, and delivery information to ensure that transactions are consistent across different systems.

### 2. Objectives
- Verify that payment transactions belong to valid orders.
- Identify orders without payment records.
- Detect payment amount differences.
- Identify missing delivery information.
- Detect inconsistent order, payment, and delivery statuses.
- Generate exception reports for investigation.
- Improve transaction accuracy and reliability.

### 3. Reconciliation Sources

The following datasets are used:

| Dataset | Purpose |
|---|---|
| Orders | Contains unified website and mobile order records |
| Payments | Contains payment transaction details |
| Deliveries | Contains shipment and delivery information |

**Primary matching key:** `order_id`

The source `order_reference` in payment and delivery datasets must be mapped to the unified `order_id` before reconciliation.

### 4. Order-Payment Reconciliation Rules

#### Rule 1: Orders Without Payments
**Condition:** An order exists in the Orders table but no corresponding payment record exists.

**Purpose:** Identify orders without associated payment transactions.

**Expected Output:** List of order IDs without payment records.

#### Rule 2: Payments Without Matching Orders
**Condition:** A payment record exists, but its order reference does not match any valid order.

**Purpose:** Identify unmatched payment transactions.

**Expected Output:** List of payment IDs and unmatched order references.

#### Rule 3: Payment Amount Mismatch
**Condition:** The total valid payment amount differs from the expected order amount.

**Purpose:** Identify underpayments, overpayments, and other transaction differences.

**Expected Output:**
- Order ID
- Expected order amount
- Actual payment amount
- Amount difference

The calculation must consider multiple payments, failed transactions, refunds, and partial payments according to the business rules.

#### Rule 4: Cancelled Orders With Successful Payments
**Condition:** An order is marked as cancelled while its associated payment transaction is marked successful.

**Purpose:** Identify possible refund or cancellation-processing issues.

**Expected Output:** Cancelled orders with successful payment transactions.

### 5. Order-Delivery Reconciliation Rules

#### Rule 5: Paid Orders Without Delivery Records
**Condition:** A paid order does not have a corresponding delivery record.

**Purpose:** Identify orders that may require shipment or delivery follow-up.

**Expected Output:** Paid order IDs without delivery information.

#### Rule 6: Cancelled Orders Marked as Delivered
**Condition:** An order is marked as cancelled while its delivery status is marked delivered.

**Purpose:** Identify conflicting order and delivery statuses.

**Expected Output:** List of inconsistent order and delivery records.

### 6. Missing Date Validation

Delivery records are checked for missing dispatch and delivery dates.

| Validation Rule | Expected Handling |
|---|---|
| Missing dispatch date | Flag for investigation |
| Missing delivery date for an in-transit order | Accept as potentially valid |
| Missing delivery date for a delivered order | Flag as an exception |
| Delivery date earlier than dispatch date | Flag as an invalid date sequence |
| Missing delivery record for a paid order | Flag for follow-up |

Missing values should not be automatically deleted because they may represent valid business situations.

### 7. Reconciliation Output Categories

| Category | Description |
|---|---|
| Matched | Related records are successfully matched |
| Unmatched Order | Order has no corresponding payment or required delivery record |
| Unmatched Payment | Payment has no valid corresponding order |
| Amount Mismatch | Payment amount differs from expected order amount |
| Status Mismatch | Order, payment, or delivery statuses conflict |
| Missing Delivery | Required delivery information is unavailable |
| Date Exception | Missing or inconsistent dates require investigation |

### 8. Reconciliation Process

The reconciliation workflow follows these steps:

1. Read unified order records.
2. Read payment transaction records.
3. Read delivery information.
4. Map source references to unified order identifiers.
5. Match records using `order_id`.
6. Apply the defined reconciliation rules.
7. Separate matched records and exceptions.
8. Generate reconciliation reports.
9. Review and resolve identified exceptions.
10. Re-run validation after corrections.

### 9. Exception Handling

- Preserve original source records.
- Do not silently delete unmatched transactions.
- Record the reason for every exception.
- Investigate customer, product, and order identifier mapping problems.
- Maintain a record of corrective actions.
- Re-run reconciliation after corrections.
- Make exception information available for management reporting.

### 10. Expected Reconciliation Deliverables

The reconciliation process produces:

- Order-payment matching report.
- Unmatched payment report.
- Orders without payment report.
- Payment amount mismatch report.
- Order-delivery matching report.
- Missing delivery report.
- Order and delivery status mismatch report.
- Consolidated reconciliation summary.

### 11. Conclusion

The reconciliation process helps ShopSphere identify inconsistencies between orders, payments, and deliveries. By applying these rules, the platform improves transaction visibility, supports accurate reporting, and helps management identify operational issues.

**Project:** ShopSphere – Unified E-Commerce Data Integration Platform  
**Document:** Reconciliation Rules  
**Folder:** `docs/`
