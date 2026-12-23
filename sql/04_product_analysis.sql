USE shopsphere_db;

SELECT p.product_id, p.product_name, p.category, p.brand,
       COALESCE(SUM(o.quantity), 0) AS units_sold,
       COALESCE(SUM(o.total_amount), 0) AS revenue
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id
GROUP BY p.product_id, p.product_name, p.category, p.brand
ORDER BY revenue DESC;

SELECT category, COUNT(*) AS total_products,
       AVG(unit_price) AS avg_price,
       SUM(stock_quantity) AS total_stock
FROM products
GROUP BY category;

SELECT brand, COUNT(*) AS total_products
FROM products
GROUP BY brand
ORDER BY total_products DESC;

SELECT product_id, product_name, stock_quantity
FROM products
WHERE stock_quantity < 20
ORDER BY stock_quantity;