SELECT
    TO_CHAR(o.order_date, 'Day') AS weekday,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY weekday
ORDER BY revenue DESC;