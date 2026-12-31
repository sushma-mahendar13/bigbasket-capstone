# Decisions Log

| ID | Decision | Rationale | Status |
| --- | --- | --- | --- |
| D-01 | Import `orders_raw.csv` as UTF-8 text | Prevent silent truncation or type coercion on dirty values | Accepted |
| D-02 | Quarantine invalid / extreme order values | Keep revenue and cancellation metrics free of data-quality noise | Accepted |
| D-03 | Use `>= 20` orders as reliable threshold | Avoid over-interpreting small-sample noise as trends | Accepted |
| D-04 | Commit text/code files only to GitHub `main` | Comply with submission rules (no CSV/DB/images/PDFs/links) | Accepted |