USE shopsphere_db;

SELECT source_channel, COUNT(*) AS total_orders, SUM(total_amount) AS revenue
FROM orders
GROUP BY source_channel
ORDER BY total_orders DESC;

SELECT order_status, COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

SELECT order_date, COUNT(*) AS orders_per_day, SUM(total_amount) AS daily_revenue
FROM orders
GROUP BY order_date
ORDER BY order_date;

SELECT order_year, order_month, COUNT(*) AS total_orders, SUM(total_amount) AS revenue
FROM orders
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

SELECT * FROM orders
ORDER BY total_amount DESC
LIMIT 5;