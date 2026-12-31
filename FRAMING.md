
 # Framing & Scope

## Business Objective
Audit BigBasket order cancellations across Andhra Pradesh and Telangana to separate genuine operational/service issues from data-quality noise, and build a grounded assistant for leadership queries.

## Geographic & Time Scope
- Region: AP & Telangana (Hyderabad, Visakhapatnam, Vijayawada, Guntur, Warangal/Hanamkonda)
- Period 1: 2026-08-01 to 2026-09-30
- Period 2: 2026-10-01 to 2026-11-30
- Minimum reliable group size: >= 20 orders

## Key Questions
- How did cancellation rates and delivered revenue shift between Period 1 and Period 2?
- Which stores, channels, store-type x channel pairs, and customer segments drive cancellations?
- Which customers have never ordered or represent high-spend risk?

## Guardrails & Constraints
- Ground every claim in verified SQL outputs and reconciled counts.
- Flag small samples (< 20 orders) as directional only.
- Do not upload raw data (`orders_raw.csv`, `ops.db`), images, PDFs, videos, or notebooks to GitHub.