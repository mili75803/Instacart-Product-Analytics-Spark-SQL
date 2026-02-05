--Daily Reorder rate

SELECT 
    fo.order_dow,
    AVG(foi.reordered) as reorder_rate
FROM fact_orders fo
JOIN fact_order_items foi
ON fo.order_id = foi.order_id
GROUP BY fo.order_dow
ORDER BY fo.order_dow