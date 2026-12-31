SELECT
  channel,
  COUNT(*) AS total_orders,
  SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled_orders,
  ROUND(100.0 * SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS cancellation_rate_pct,
  ROUND(SUM(CASE WHEN status = 'delivered' THEN order_value ELSE 0 END), 2) AS delivered_revenue,
  CASE WHEN COUNT(*) < 20 THEN 'directional_only' ELSE 'reliable' END AS sample_flag
FROM orders_clean
GROUP BY channel
ORDER BY cancellation_rate_pct DESC, total_orders DESC;
