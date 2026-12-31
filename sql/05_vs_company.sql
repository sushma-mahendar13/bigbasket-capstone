WITH company_baseline AS (
  SELECT
    COUNT(*) AS company_orders,
    ROUND(100.0 * SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS company_cancel_rate_pct
  FROM orders_clean
)
SELECT
  o.store_id,
  COUNT(*) AS store_orders,
  ROUND(100.0 * SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS store_cancel_rate_pct,
  c.company_cancel_rate_pct,
  ROUND(
    (100.0 * SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0)) - c.company_cancel_rate_pct,
    2
  ) AS diff_vs_company_pp,
  CASE WHEN COUNT(*) < 20 THEN 'directional_only' ELSE 'reliable' END AS sample_flag
FROM orders_clean o
CROSS JOIN company_baseline c
GROUP BY o.store_id, c.company_cancel_rate_pct
ORDER BY diff_vs_company_pp DESC;
