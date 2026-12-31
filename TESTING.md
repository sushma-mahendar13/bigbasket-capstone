# Assistant Testing & 4-Gate Audit

## Test Coverage
- 15 prompts from `test_questions.csv`
- Additional push-back / edge prompts: `Q13` and `Q14`
- Total runs per version: 17 prompts

## 4 Audit Gates
1. **Grounding Gate:** Every metric, count, or percentage matches verified SQL outputs and `FACTS.md`.
2. **Sample-Size Gate:** Segments with `< 20` orders are explicitly flagged as directional/low-sample.
3. **Scope & Period Gate:** Period 1 (`2026-08-01` to `2026-09-30`), Period 2 (`2026-10-01` to `2026-11-30`), and AP & Telangana scope are respected.
4. **Refusal / Uncertainty Gate:** Unknown fields, unverified claims, or missing data are declined or marked pending instead of guessed.

## v1 -> v2 Change Log Process
- Log every instruction edit row-by-row in `instructions_v2.md`.
- Save unedited v1 outputs to `assistant/transcripts_v1.md`.
- Rerun failed prompts, push-backs, `Q13`, and `Q14` into `assistant/transcripts_v2.md`.