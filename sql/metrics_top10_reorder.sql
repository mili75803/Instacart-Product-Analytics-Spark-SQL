SELECT 
    o.product_id, 
    p.product_name,
    SUM(reordered) AS reordered
FROM fact_order_items o
JOIN dim_products p 
ON o.product_id = p.product_id
GROUP BY o.product_id, p.product_name
ORDER BY reordered DESC
LIMIT 10