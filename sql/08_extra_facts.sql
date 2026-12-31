SELECT
  CASE
    WHEN order_date BETWEEN '2026-08-01' AND '2026-09-30' THEN 'period_1_aug_sep'
    WHEN order_date BETWEEN '2026-10-01' AND '2026-11-30' THEN 'period_2_oct_nov'
    ELSE 'outside_scope'
  END AS period_bucket,
  COUNT(*) AS total_orders,
  SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled_orders,
  ROUND(100.0 * SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS cancellation_rate_pct,
  CASE WHEN COUNT(*) < 20 THEN 'directional_only' ELSE 'reliable' END AS sample_flag
FROM orders_clean
GROUP BY period_bucket
ORDER BY period_bucket;
