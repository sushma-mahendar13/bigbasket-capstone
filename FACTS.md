# Verified Facts Sheet

## Reconciliation & Control Totals
- Raw rows (`orders_raw.csv`): 0 (fill after running `generate_data.py` and `run_audit.py`)
- Duplicates removed: 0
- Quarantined rows: 0
- Clean rows: 0
- Reconciliation difference (`raw - dups - quarantined - clean`): 0

## Overall Order & Revenue Metrics
- Delivered orders: 0
- Cancelled orders: 0
- Cancellation rate (%): 0.0
- Delivered revenue: 0
- Mean order value: 0
- Median order value: 0

## Period Comparison (Period 1 vs Period 2)
- Period 1 (2026-08-01 to 2026-09-30) cancellation rate (%): pending SQL output
- Period 2 (2026-10-01 to 2026-11-30) cancellation rate (%): pending SQL output
- Note: Mark any segment with `< 20` orders as directional only.

## Breakdown References
- Store-level metrics: `sql/02_by_store.sql`
- Channel-level metrics: `sql/03_by_channel.sql`
- Store type x channel metrics: `sql/04_store_type_channel.sql`
- vs Company baseline: `sql/05_vs_company.sql`
- Customers who never ordered: `sql/06_never_ordered.sql`
- High spenders: `sql/07_high_spenders.sql`
- Extra audit facts: `sql/08_extra_facts.sql`