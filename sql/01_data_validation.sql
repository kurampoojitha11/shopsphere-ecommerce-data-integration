USE shopsphere_db;

SELECT COUNT(*) AS total_customers FROM customers;
SELECT COUNT(*) AS total_products FROM products;
SELECT COUNT(*) AS total_orders FROM orders;
SELECT COUNT(*) AS total_order_items FROM order_items;
SELECT COUNT(*) AS total_payments FROM payments;
SELECT COUNT(*) AS total_deliveries FROM deliveries;

SELECT customer_id, COUNT(*) AS cnt
FROM customers GROUP BY customer_id HAVING cnt > 1;

SELECT order_id, COUNT(*) AS cnt
FROM orders GROUP BY order_id HAVING cnt > 1;

SELECT * FROM orders
WHERE customer_id NOT IN (SELECT customer_id FROM customers);

SELECT * FROM orders
WHERE product_id NOT IN (SELECT product_id FROM products);

SELECT * FROM payments
WHERE order_id NOT IN (SELECT order_id FROM orders);

SELECT * FROM deliveries
WHERE order_id NOT IN (SELECT order_id FROM orders);

SELECT * FROM customers WHERE email IS NULL OR mobile_number IS NULL;
SELECT * FROM orders WHERE total_amount IS NULL OR total_amount <= 0;