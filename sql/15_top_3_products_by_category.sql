WITH product_revenue AS (
    SELECT
        c.category_name AS category,
        p.product_name AS product,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM categories c
    JOIN products p
        ON c.category_id = p.category_id
    JOIN order_items oi
        ON p.product_id = oi.product_id
    GROUP BY
        c.category_name,
        p.product_name
),

ranked_products AS (
    SELECT
        category,
        product,
        revenue,
        RANK() OVER (
            PARTITION BY category
            ORDER BY revenue DESC
        ) AS rank
    FROM product_revenue
)

SELECT
    category,
    product,
    revenue,
    rank
FROM ranked_products
WHERE rank <= 3
ORDER BY
    category,
    rank;