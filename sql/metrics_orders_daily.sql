SELECT 
    order_dow AS day_of_week,
    COUNT(order_id) AS total_order,
    COUNT(DISTINCT user_id) as total_user,
    COUNT(order_id)/COUNT(DISTINCT user_id) as average_orders
FROM fact_orders 
GROUP BY order_dow
ORDER BY order_dow
