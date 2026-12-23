USE shopsphere_db;

SELECT payment_method, COUNT(*) AS total_payments, SUM(payment_amount) AS total_amount
FROM payments
GROUP BY payment_method
ORDER BY total_amount DESC;

SELECT payment_status, COUNT(*) AS total_payments, SUM(payment_amount) AS total_amount
FROM payments
GROUP BY payment_status;

SELECT o.order_id, o.order_status, o.total_amount,
       p.payment_id, p.payment_amount, p.payment_status
FROM orders o
LEFT JOIN payments p ON o.order_id = p.order_id
WHERE p.payment_id IS NULL;

SELECT o.order_id, o.total_amount, p.payment_amount,
       (o.total_amount - p.payment_amount) AS difference
FROM orders o
JOIN payments p ON o.order_id = p.order_id
WHERE o.total_amount != p.payment_amount;