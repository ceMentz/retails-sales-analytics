SELECT
    sr.first_name,
    sr.last_name,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM sales_reps sr
JOIN orders o
    ON sr.sales_rep_id = o.sales_rep_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY
    sr.sales_rep_id,
    sr.first_name,
    sr.last_name
ORDER BY revenue DESC
LIMIT 10;