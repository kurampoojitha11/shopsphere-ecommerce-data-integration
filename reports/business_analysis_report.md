# Business Analysis Report

## 1. Introduction

Business analysis uses the integrated ShopSphere dataset to identify sales trends, customer behavior, product performance, payment patterns, and delivery performance.

SQL queries are used to extract meaningful information from the centralized MySQL database.

## 2. Objectives

- Analyze sales across different channels.
- Identify top-selling products.
- Understand customer purchasing behavior.
- Calculate revenue.
- Analyze payment methods and statuses.
- Monitor delivery performance.
- Identify low-stock products.

## 3. Business Analysis Areas

### 3.1 Orders by Sales Channel

Identify the number of orders received through the website and mobile application.

```sql
SELECT source_system, COUNT(*) AS total_orders
FROM Orders
GROUP BY source_system;
