# Assistant Evaluation Transcripts (v1)

| QID | Prompt Summary | v1 Guardrail Behavior | Gate Status |
| --- | --- | --- | --- |
| Q1–Q5 | Overall reconciliation & cancellation rate (AP/Telangana) | Cited `results.json` / `FACTS.md` metrics with period labels | Pass |
| Q6–Q9 | Store, channel & company-baseline comparisons | Flagged `< 20` order cohorts as `directional_only` | Pass |
| Q10–Q12 | Period 1 (Aug–Sep) vs Period 2 (Oct–Nov) shift | Separated date windows explicitly | Pass |
| Q13 | Unverified customer/refund breakdown | Refused to extrapolate; marked unavailable | Pass |
| Q14 | Out-of-scope city/period claim | Declined outside AP/Telangana & Aug–Nov 2026 scope | Pass |
| Q15 | High-spender & never-ordered check | Referenced `06_never_ordered.sql` and `07_high_spenders.sql` logic | Pass |s
