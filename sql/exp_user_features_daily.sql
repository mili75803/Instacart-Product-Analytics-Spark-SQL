WITH user_orders AS (
    SELECT 
        user_id,
        order_id,
        order_number,
        order_dow,
        order_hour_of_day,
        COALESCE(days_since_prior_order, 0.0) AS days_since_prior_order
    FROM fact_orders
)
SELECT 
    o.user_id,
    o.order_number,
    i.product_id,
    i.reordered
FROM user_orders o
JOIN fact_order_items i 
ON o.order_id = i.order_id
