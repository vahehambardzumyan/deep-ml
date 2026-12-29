SELECT p.product_id, p.name ,COUNT(r.review_id) 
FROM products p
LEFT JOIN reviews r 
ON r.product_id = p.product_id
GROUP BY p.product_id, p.name;

