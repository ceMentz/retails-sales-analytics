SELECT
    s.country AS country,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM stores s
JOIN orders o
    ON s.store_id = o.store_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY s.country
ORDER BY revenue DESC;