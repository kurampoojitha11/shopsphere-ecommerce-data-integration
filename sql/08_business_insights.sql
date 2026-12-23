USE shopsphere_db;

-- Best performing channel
SELECT source_channel, COUNT(*) AS total_orders, SUM(total_amount) AS revenue
FROM orders
GROUP BY source_channel
ORDER BY revenue DESC
LIMIT 1;

-- Top 5 customers
SELECT c.customer_name, c.city, COUNT(o.order_id) AS total_orders,
       SUM(o.total_amount) AS total_spent
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_name, c.city
ORDER BY total_spent DESC
LIMIT 5;

-- Top 5 products
SELECT p.product_name, p.category, SUM(o.quantity) AS units_sold,
       SUM(o.total_amount) AS revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name, p.category
ORDER BY revenue DESC
LIMIT 5;

-- Best city by revenue
SELECT c.city, COUNT(o.order_id) AS total_orders, SUM(o.total_amount) AS revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY revenue DESC
LIMIT 1;

-- Low stock alert
SELECT product_id, product_name, category, stock_quantity
FROM products
WHERE stock_quantity < 20
ORDER BY stock_quantity;

-- Cancelled and returned orders
SELECT order_status, COUNT(*) AS total_orders, SUM(total_amount) AS amount
FROM orders
WHERE order_status IN ('Cancelled', 'Returned')
GROUP BY order_status;