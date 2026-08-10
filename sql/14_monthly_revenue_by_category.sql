SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    c.category_name AS category,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id
JOIN categories c
    ON p.category_id = c.category_id
GROUP BY
    month,
    category
ORDER BY
    month,
    revenue DESC;