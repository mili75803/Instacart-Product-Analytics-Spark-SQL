SELECT
    order_dow AS day_of_week,
    COUNT(DISTINCT user_id) as dau
FROM fact_orders
GROUP BY day_of_week
ORDER BY day_of_week
