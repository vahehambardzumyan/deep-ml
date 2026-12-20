-- Repeat buyers by completed orders
SELECT  customer_id , 
        Count(order_id) as completed_orders , 
        SUM(amount) as total_spent  
FROM orders
WHERE status = 'completed'
GROUP BY  customer_id
HAVING  
    COUNT(order_id) >= 2
    AND SUM(amount) >= 100;


