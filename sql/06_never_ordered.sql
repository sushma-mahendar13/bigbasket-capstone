SELECT
  c.customer_id,
  c.city,
  COUNT(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders_clean o
  ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.city
HAVING COUNT(o.order_id) = 0
ORDER BY c.customer_id;
