SELECT 
    user_id, 
    order_id,
    order_number,
    DENSE_RANK() OVER (
        PARTITION BY user_id 
        ORDER BY order_number
    ) AS order_rank
FROM fact_orders
ORDER BY order_rank ASC