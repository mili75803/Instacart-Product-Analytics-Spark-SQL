SELECT 
    department,
    AVG(reordered) as reorder_rate
FROM fact_order_items
JOIN dim_products
ON fact_order_items.product_id = dim_products.product_id
GROUP BY department
ORDER BY reorder_rate DESC