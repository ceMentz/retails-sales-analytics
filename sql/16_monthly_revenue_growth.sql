WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', o.order_date) AS month,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY month
),

previous_month AS (
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_month
    FROM monthly_revenue
)

SELECT
    month,
    revenue,
    previous_month,
    ROUND(
        (
            (revenue - previous_month)
            / previous_month
        ) * 100,
        2
    ) AS growth
FROM previous_month
ORDER BY month;