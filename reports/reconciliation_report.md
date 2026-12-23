# Reconciliation Report

## Day 03 – E-Commerce Data Integration Challenge

**Project:** Unified E-Commerce Order and Customer Data Platform  
**Client:** ShopSphere – Online Shopping Platform

---

## 1. Introduction

Reconciliation is the process of comparing records from different business systems to identify missing, unmatched, or inconsistent information.

In the ShopSphere E-Commerce Data Integration project, order information, payment transactions, and delivery details are maintained in separate datasets.

The reconciliation process ensures that order records are correctly associated with their payment and delivery information. It helps identify transaction mismatches and missing records before generating final business reports.

## 2. Objectives

The main objectives of reconciliation are:

- Match payment transactions with order records.
- Identify orders without payment records.
- Identify payments without matching orders.
- Detect payment amount mismatches.
- Identify cancelled orders with successful payments.
- Detect orders without delivery information.
- Identify inconsistencies between order and delivery statuses.
- Generate reconciliation reports for further investigation.

## 3. Datasets Used

The reconciliation process uses the following datasets:

| Dataset | Purpose |
|---|---|
| website_orders.csv | Website order information |
| mobile_orders.csv | Mobile application order information |
| payments.csv | Payment transaction information |
| deliveries.csv | Delivery and shipment information |

The integrated order dataset is used as the reference for matching payment and delivery records.

## 4. Reconciliation Workflow

The reconciliation process follows these stages:

1. Collect unified order records.
2. Collect payment transaction records.
3. Collect delivery information.
4. Standardize order references.
5. Match payments with orders.
6. Compare payment amounts and statuses.
7. Match delivery records with orders.
8. Identify missing and inconsistent records.
9. Generate exception reports.
10. Prepare a reconciliation summary.

## 5. Reconciliation Checks

### 5.1 Orders Without Payments

**Objective:** Identify orders that do not have a corresponding payment record.

These records may indicate incomplete transactions or missing payment information.

SQL Query:

```sql
SELECT o.order_id, o.order_status
FROM Orders o
LEFT JOIN Payments p
ON o.order_id = p.order_id
WHERE p.payment_id IS NULL;
```

Expected Output:
- Order ID
- Order Status

### 5.2 Payments Without Matching Orders

**Objective:** Identify payment transactions that do not have a corresponding order.

These records may indicate incorrect order references or missing order information.

SQL Query:

```sql
SELECT p.payment_id, p.order_id, p.payment_amount
FROM Payments p
LEFT JOIN Orders o
ON p.order_id = o.order_id
WHERE o.order_id IS NULL;
```

Expected Output:
- Payment ID
- Order ID
- Payment Amount

### 5.3 Payment Amount Mismatch

**Objective:** Compare the total payment amount with the calculated order amount.

SQL Query:

```sql
SELECT
    o.order_id,
    SUM(oi.quantity * oi.unit_price) AS order_amount,
    (
        SELECT SUM(p.payment_amount)
        FROM Payments p
        WHERE p.order_id = o.order_id
          AND LOWER(p.payment_status) = 'success'
    ) AS payment_amount
FROM Orders o
JOIN Order_Items oi
ON o.order_id = oi.order_id
GROUP BY o.order_id
HAVING ABS(
    SUM(oi.quantity * oi.unit_price) -
    (
        SELECT SUM(p.payment_amount)
        FROM Payments p
        WHERE p.order_id = o.order_id
          AND LOWER(p.payment_status) = 'success'
    )
) > 0.01;
```

Note: This query assumes successful payments represent the amounts to compare against the order total. Refunds, partial payments, and multiple successful payment attempts require additional business rules.

### 5.4 Cancelled Orders With Successful Payments

**Objective:** Identify orders marked as cancelled even though their payment status is successful.

SQL Query:

```sql
SELECT
    o.order_id,
    o.order_status,
    p.payment_status,
    p.payment_amount
FROM Orders o
JOIN Payments p
ON o.order_id = p.order_id
WHERE LOWER(o.order_status) = 'cancelled'
AND LOWER(p.payment_status) = 'success';
```

Expected Output:
- Order ID
- Order Status
- Payment Status
- Payment Amount

### 5.5 Orders Without Delivery Records

**Objective:** Identify orders that do not have corresponding delivery information.

SQL Query:

```sql
SELECT
    o.order_id,
    o.order_status
FROM Orders o
LEFT JOIN Deliveries d
ON o.order_id = d.order_id
WHERE d.delivery_id IS NULL;
```

Expected Output:
- Order ID
- Order Status

Note: Some cancelled orders may not require delivery. These must be interpreted according to business rules.

### 5.6 Cancelled Orders Marked as Delivered

**Objective:** Identify orders whose order status is cancelled but whose delivery status is marked as delivered.

SQL Query:

```sql
SELECT
    o.order_id,
    o.order_status,
    d.delivery_status
FROM Orders o
JOIN Deliveries d
ON o.order_id = d.order_id
WHERE LOWER(o.order_status) = 'cancelled'
AND LOWER(d.delivery_status) = 'delivered';
```

Expected Output:
- Order ID
- Order Status
- Delivery Status

## 6. Initial Exceptions Identified

During the initial inspection of the available source datasets, the following observations were made:

| Dataset | Observation | Required Action |
|---|---|---|
| Payments | Payment reference W9999 was identified as unmatched against the available order references | Investigate the reference |
| Deliveries | Some dispatch and delivery dates are missing | Validate against delivery status |
| Orders | Website order dataset contains a duplicate record in the initial profiling | Investigate and handle confirmed duplicate |
| Mobile Orders | Mobile order identifiers differ from website order identifiers | Apply approved order mapping |

These are initial observations. Final reconciliation results must be confirmed after integration and database loading.

## 7. Reconciliation Exception Categories

| Exception Type | Description | Recommended Action |
|---|---|---|
| Missing Payment | Order has no payment record | Investigate transaction |
| Unmatched Payment | Payment has no matching order | Verify order reference |
| Amount Mismatch | Payment amount differs from order amount | Review payment and order details |
| Status Mismatch | Order and payment statuses conflict | Verify transaction status |
| Missing Delivery | Order has no delivery record | Check fulfilment requirements |
| Delivery Status Conflict | Cancelled order is marked as delivered | Investigate delivery records |

## 8. Reconciliation Report Outputs

The reconciliation process is expected to generate:

- Matched order and payment records.
- Orders without payments.
- Payments without matching orders.
- Payment amount mismatch records.
- Cancelled orders with successful payments.
- Orders without delivery records.
- Order and delivery status mismatch records.
- Final reconciliation summary.

## 9. Reconciliation Summary

The following summary should be completed after executing the reconciliation checks.

| Reconciliation Check | Total Exceptions | Status |
|---|---:|---|
| Orders Without Payments | To be updated | Pending |
| Payments Without Orders | To be updated | Pending |
| Payment Amount Mismatches | To be updated | Pending |
| Cancelled Orders With Successful Payments | To be updated | Pending |
| Orders Without Delivery Records | To be updated | Pending |
| Cancelled Orders Marked as Delivered | To be updated | Pending |

*Note: Exception counts must be filled using actual execution results. They should not be estimated.*

## 10. Team Responsibilities

### Kaviya M – Reconciliation and Dashboard Analyst

Responsibilities:

- Perform order and payment reconciliation.
- Identify unmatched transactions.
- Detect amount and status mismatches.
- Identify missing delivery records.
- Prepare reconciliation reports.
- Summarize reconciliation exceptions.
- Use reconciliation results in the Power BI dashboard.

### Twinkle Meska – Database Engineer and SQL Analyst

Supporting responsibilities:

- Provide the centralized MySQL database structure.
- Ensure order, payment, and delivery tables are available.
- Develop SQL queries for reconciliation checks in collaboration with the analyst.
- Validate database relationships and query results.
- Support investigation of unmatched records.

## 11. Importance of Reconciliation

Reconciliation helps ShopSphere:

- Improve transaction accuracy.
- Identify missing payments.
- Detect incorrect payment references.
- Monitor payment and order status consistency.
- Identify missing delivery information.
- Reduce errors in financial reports.
- Improve operational transparency.
- Support reliable business decisions.

## 12. Conclusion

Reconciliation is an important stage of the ShopSphere E-Commerce Data Integration project. It verifies consistency between orders, payments, and deliveries by identifying unmatched records, amount differences, and status conflicts.

The reconciliation results help the business identify operational problems and improve transaction reliability. These results are also useful for creating management reports and visualizing exceptions in the Power BI dashboard.
