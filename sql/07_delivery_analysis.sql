USE shopsphere_db;

SELECT delivery_status, COUNT(*) AS total_deliveries
FROM deliveries
GROUP BY delivery_status
ORDER BY total_deliveries DESC;

SELECT courier_partner, COUNT(*) AS total_deliveries
FROM deliveries
WHERE courier_partner IS NOT NULL AND courier_partner != ''
GROUP BY courier_partner
ORDER BY total_deliveries DESC;

SELECT o.order_id, o.customer_id, o.order_status
FROM orders o
LEFT JOIN deliveries d ON o.order_id = d.order_id
WHERE d.delivery_id IS NULL;

SELECT o.order_id, o.order_status, d.delivery_status, d.courier_partner
FROM orders o
JOIN deliveries d ON o.order_id = d.order_id
WHERE o.order_status = 'Delivered' AND d.delivery_status != 'Delivered';