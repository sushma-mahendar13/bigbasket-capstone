SELECT
  customer_id,
  COUNT(*) AS order_count,
  ROUND(SUM(CASE WHEN status = 'delivered' THEN order_value ELSE 0 END), 2) AS delivered_spend,
  SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled_orders
FROM orders_clean
GROUP BY customer_id
HAVING SUM(CASE WHEN status = 'delivered' THEN order_value ELSE 0 END) >= 2000
ORDER BY delivered_spend DESC, order_count DESC;
