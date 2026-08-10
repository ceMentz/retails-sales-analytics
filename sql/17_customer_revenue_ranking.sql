WITH customer_revenue AS (
    SELECT
        c.customer_id,
        c.first_name,
        c.last_name,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        c.customer_id,
        c.first_name,
        c.last_name
)

SELECT
    first_name,
    last_name,
    revenue,
    RANK() OVER (
        ORDER BY revenue DESC
    ) AS rank,
    DENSE_RANK() OVER (
        ORDER BY revenue DESC
    ) AS dense_rank
FROM customer_revenue
ORDER BY revenue DESC;