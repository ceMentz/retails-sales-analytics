WITH store_revenue AS (
    SELECT
        s.country,
        s.store_name AS store,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM stores s
    JOIN orders o
        ON s.store_id = o.store_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        s.country,
        store
),

ranked_stores AS (
    SELECT
        country,
        store,
        revenue,
        RANK() OVER (
            PARTITION BY country
            ORDER BY revenue DESC
        ) AS rank
    FROM store_revenue
)

SELECT
    country,
    store,
    revenue
FROM ranked_stores
WHERE rank = 1
ORDER BY country;