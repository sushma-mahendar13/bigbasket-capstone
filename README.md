# BigBasket Cancellations Audit & Grounded Assistant (AP & Telangana)

## Folder Tree
- README.md
- CLEANING.md
- FRAMING.md
- FACTS.md
- TESTING.md
- MEMO.md
- DECISIONS.md
- AI_LOG.md
- results.json
- generate_data.py
- run_audit.py
- sql/
  - 01_periods.sql
  - 02_by_store.sql
  - 03_by_channel.sql
  - 04_store_type_channel.sql
  - 05_vs_company.sql
  - 06_never_ordered.sql
  - 07_high_spenders.sql
  - 08_extra_facts.sql
- assistant/
  - instructions_v1.md
  - instructions_v2.md
  - transcripts_v1.md
  - transcripts_v2.md

## Run Order
1. Run `python generate_data.py` in the repo root without modifying it, and verify the 5 expected output lines (`stores 9`, `customers 420`, `orders 1587`, `orders_raw.csv 1621`, `test_questions 15 | transcript_v0 replies 8`).
2. Import `orders_raw.csv` as UTF-8 with all columns as text, apply ground-rule cleaning/quarantine, and run `python run_audit.py` so every SQL query in `sql/` executes against `ops.db`.
3. Fill verified counts, control totals, and reconciliation checks (`0` difference) into `CLEANING.md`, `FACTS.md`, and `results.json`.
4. Run `assistant/instructions_v1.md` on all 17 prompts (15 from `test_questions.csv` plus Q13 and Q14) and save unedited replies to `assistant/transcripts_v1.md`.
5. Audit replies against the 4 gates in `TESTING.md`, update to `assistant/instructions_v2.md` with row-per-change logs, and rerun failed prompts, push-backs, Q13, and Q14 into `assistant/transcripts_v2.md`.
6. Finalize `MEMO.md` (<= 400 words to Sridevi Gadde plus 3 short answers < 100 words each), `DECISIONS.md`, and `AI_LOG.md`.
7. Push text files only to the public GitHub repository `main` branch (do not commit data files, images, PDFs, videos, notebooks, or links) and submit the repository link on the LMS.