WITH first_order AS (
    SELECT 
        user_id, 
        MIN(order_number) as first_order_number
    FROM fact_orders
    GROUP BY user_id
),
cohort AS (
    SELECT 
        o.user_id,
        o.order_dow as cohort_dow,
        f.first_order_number
    FROM fact_orders o
    JOIN first_order f 
    ON o.user_id = f.user_id
        AND o.order_number = f.first_order_number
),
activity AS (
    SELECT
        o.user_id,
        c.cohort_dow, 
        (o.order_number - c.first_order_number) as order_n_since_first_order
    FROM fact_orders o 
    JOIN cohort c
    ON o.user_id = c.user_id
)
SELECT 
    cohort_dow,
    order_n_since_first_order as n,
    COUNT(DISTINCT user_id) AS active_users
FROM activity
GROUP BY cohort_dow, order_n_since_first_order
ORDER BY cohort_dow, order_n_since_first_order