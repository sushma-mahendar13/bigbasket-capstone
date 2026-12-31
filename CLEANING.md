# Cleaning Log

## Periods & Scope
- Period 1: 2026-08-01 to 2026-09-30
- Period 2: 2026-10-01 to 2026-11-30
- Cluster: AP & Telangana (Hyderabad, Visakhapatnam, Vijayawada, Guntur, Warangal/Hanamkonda)
- Reliable group threshold: >= 20 orders

## Raw Import & Ground-Rule Fixes
- Import `orders_raw.csv` as UTF-8 with all columns treated as text.
- Deduplication: keep the first occurrence for duplicate `order_id` values.
- Currency cleanup: strip `₹`, commas, and extra spaces from `order_value` before numeric parsing.
- Quarantine rules: move rows with blank/unparseable `order_value`, negative `order_value`, `order_value > 100000`, or unparseable `order_date` into the quarantine log.
- Status normalization: trim whitespace, lowercase, and map `canceled` to `cancelled`.
- Date normalization: standardize `order_date` and `delivery_date` across `YYYY-MM-DD`, `DD/MM/YYYY`, and `DD-Mon-YYYY`.
- Rating cleanup: keep ratings within `1..5`; set out-of-range or invalid values to NULL/blank.

## City Normalization
- Hyderabad variants (`HYDERABAD`, `hyderabad`, `Hyderabad `, `Hyderbad`, `Hyd`) -> `Hyderabad`
- Visakhapatnam variants (`visakhapatnam`, `VISAKHAPATNAM`, `Vizag`, `Visakhapat`) -> `Visakhapatnam`

## Quarantine Summary
- Fill exact counts after running `generate_data.py` and `run_audit.py`:
  - Duplicates removed: 0
  - Quarantined (invalid/negative/>100000 value or bad date): 0
  - Clean rows retained: 0

## Reconciliation (Before vs After)
- Confirm every reconciliation difference is `0` (raw - duplicates - quarantined - clean = 0).
- Paste exact `RAW`, `DUPS`, `QUARANTINED`, `CLEAN`, `DELIVERED`, `CANCELLED`, `RATE_PCT`, `DELIVERED_REV`, `MEAN_VAL`, `MEDIAN_VAL`, and city x status counts from `run_audit.py`.