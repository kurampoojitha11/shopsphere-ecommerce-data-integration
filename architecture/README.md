# ShopSphere Architecture Diagrams

Architecture and data-model diagrams for the ShopSphere E-Commerce Data Integration project. Together they show how data moves from the source systems into the central MySQL database (`ShopSphere_Ecommerce_DB`), how it is checked, and how it is reconciled.

## Contents

| File | What it shows |
|---|---|
| `system_architecture.png` | Platform overview: data sources, ingestion, Python integration and ETL, the central MySQL database, analytics, data quality, reconciliation and operations. |
| `data_integration_flow.png` | The six processing stages: source intake, profiling, mapping and integration, cleaning and transformation, loading into MySQL, and analysis. Includes the paths for rejected data, quality metrics and reconciliation exceptions. |
| `database_schema.png` | The six core tables (Customers, Products, Orders, Order_Items, Payments, Deliveries) with primary keys, foreign keys and relationships. |
| `shopSphere_ecommerce_db.png` | The whole database as built in MySQL Workbench: the six core tables plus the five staging tables (`stg_customers`, `stg_products`, `stg_mobile_orders`, `stg_payments`, `stg_deliveries`). |
| `reconciliation_workflow.png` | How orders, payments and deliveries are cross-checked and how exceptions are classified for review. |

## System architecture

![System architecture](system_architecture.png)

Source files are preserved as received. Only standardised, validated records are loaded into the central database. Quality checks, reconciliation and governance run alongside the main flow.

## Data integration flow

![Data integration flow](data_integration_flow.png)

1. **Source intake:** website orders, mobile app orders, customers, products, payments and deliveries.
2. **Profile:** row counts, columns and types, nulls, duplicates and source keys.
3. **Map and integrate:** map mobile identifiers to common IDs, resolve product codes, match customers by mobile number and create a unified order key.
4. **Clean and transform:** standardise dates and statuses, validate prices and quantities, remove confirmed duplicates and separate rejected rows.
5. **Load MySQL:** parent tables first, then orders and order items, then payments and deliveries, keeping `source_system`.
6. **Analyse:** SQL reports, reconciliation, dashboard metrics and business insights.

## Database schema

![Database schema](database_schema.png)

- Primary keys: `customer_id`, `product_id`, `order_id`, `order_item_id`, `payment_id`, `delivery_id`.
- Foreign keys: `orders.customer_id` references `customers`; `order_items.order_id` references `orders`; `order_items.product_id` references `products`; `payments.order_id` references `orders`; `deliveries.order_id` references `orders`.
- `orders.source_system` records whether an order came from the website or the mobile app.

The full database diagram, including the staging tables, is in `shopSphere_ecommerce_db.png`.

## Reconciliation workflow

![Reconciliation workflow](reconciliation_workflow.png)

The workflow covers the six reconciliation checks required by the project:

1. Orders without a payment record.
2. Payments without a matching order.
3. Order and payment amount mismatches.
4. Cancelled orders with a successful payment.
5. Paid orders with no delivery record.
6. Deliveries marked delivered for cancelled orders.

## Reading the diagrams

- **Blue and teal** alternate between neighbouring boxes to keep them visually separate. They carry no meaning.
- **Gold:** quality checks, review and mismatch results.
- **Red:** rejected data and exceptions that need investigation.
- **Grey:** governance, reporting and operations.
- **Schema diagrams** (MySQL Workbench): the yellow key marks a primary key, the red diamond marks a foreign key, and crow's-foot lines show one-to-many relationships.

## Design notes

1. **Staging first.** The `stg_` tables hold source records as loaded. Cleaned and mapped data goes into the six core tables only after validation.
2. **No guessed mappings.** Customer and product mappings must come from the integration team's mapping output. Records that cannot be mapped are rejected with a reason.
3. **Exceptions are kept.** Unmatched payment references, missing deliveries, amount mismatches and status conflicts go into an exception report for review. They are never silently discarded.

## Current status

- Website orders are not loaded yet. Only the mobile-order staging table (`stg_mobile_orders`) exists. Website-order ingestion and the final unified order load depend on receiving the website-orders source file.

## Repository location

Place these files in the `architecture/` folder at the root of the repository.
