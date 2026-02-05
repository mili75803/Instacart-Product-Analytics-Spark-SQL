--Distribution of orders per order_hour_of_day
SELECT 
    order_hour_of_day,
    count(distinct order_id) as total_orders
FROM fact_orders
GROUP BY order_hour_of_day
ORDER BY order_hour_of_day