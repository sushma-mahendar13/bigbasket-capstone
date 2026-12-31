# Executive Memo

To: Sridevi Gadde
Subject: BigBasket Cancellations Audit (AP & Telangana) — Summary & Next Steps

This memo summarizes the audit structure for BigBasket order cancellations across Andhra Pradesh and Telangana covering Period 1 (2026-08-01 to 2026-09-30) and Period 2 (2026-10-01 to 2026-11-30). All raw records are imported as UTF-8 text, deduplicated by `order_id`, normalized for status/dates/cities, and quarantined for invalid or extreme order values so reconciliation differences stay at zero. Verified figures are maintained in `FACTS.md` and `results.json` after executing `generate_data.py` and `run_audit.py`. Segments with fewer than 20 orders are treated as directional only.

## Short Answers

### 1. What drove the audit scope?
Separating genuine operational cancellations from data-quality issues (duplicates, bad dates, invalid totals) before recommending store or channel actions.

### 2. How is the assistant kept grounded?
By restricting answers to verified SQL outputs, enforcing the 4-gate audit in `TESTING.md`, and logging `v1` to `v2` instruction changes.

### 3. What remains before final sign-off?
Populating final SQL counts in `FACTS.md` and `results.json` and confirming no raw data, images, or PDFs are committed.