SELECT
    p.product_name AS product,
    SUM(
        (oi.quantity * oi.unit_price)
        - (oi.quantity * p.cost_price)
    ) AS profit
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY profit DESC;