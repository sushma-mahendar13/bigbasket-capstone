import csv
import json
import sqlite3
import statistics
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSV_PATH = BASE / "orders_raw.csv"
DB_PATH = BASE / "ops.db"
OUT_JSON = BASE / "results.json"


def parse_value(raw: str):
    if raw is None:
        return None
    s = raw.strip().replace("₹", "").replace(",", "")
    if not s:
        return None
    try:
        val = float(s)
    except ValueError:
        return None
    if val < 0 or val > 100000:
        return None
    return val


def normalize_status(raw: str) -> str:
    s = (raw or "").strip().lower()
    if s == "canceled":
        return "cancelled"
    return s


def main() -> None:
    if not CSV_PATH.exists():
        print("orders_raw.csv not found; run generate_data.py first.")
        return

    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    raw_count = len(rows)
    seen_ids = set()
    dups = 0
    quarantined = 0
    clean_rows = []

    for r in rows:
        oid = (r.get("order_id") or "").strip()
        if oid in seen_ids:
            dups += 1
            continue
        seen_ids.add(oid)

        val = parse_value(r.get("order_value"))
        odate = (r.get("order_date") or "").strip()
        if val is None or not odate:
            quarantined += 1
            continue

        status = normalize_status(r.get("status"))
        clean_rows.append((oid, status, val))

    clean_count = len(clean_rows)
    diff = raw_count - dups - quarantined - clean_count

    delivered = sum(1 for _, s, _ in clean_rows if s == "delivered")
    cancelled = sum(1 for _, s, _ in clean_rows if s == "cancelled")
    total_orders = delivered + cancelled
    rate_pct = round((cancelled / total_orders) * 100, 2) if total_orders else 0.0

    delivered_vals = [v for _, s, v in clean_rows if s == "delivered"]
    all_vals = [v for _, _, v in clean_rows]
    delivered_rev = round(sum(delivered_vals), 2)
    mean_val = round(statistics.mean(all_vals), 2) if all_vals else 0.0
    median_val = round(statistics.median(all_vals), 2) if all_vals else 0.0

    conn = sqlite3.connect(DB_PATH)
    conn.execute("DROP TABLE IF EXISTS orders_clean")
    conn.execute(
        "CREATE TABLE orders_clean (order_id TEXT PRIMARY KEY, status TEXT, order_value REAL)"
    )
    conn.executemany(
        "INSERT OR REPLACE INTO orders_clean VALUES (?, ?, ?)", clean_rows
    )
    conn.commit()
    conn.close()

    print(
        f"RAW={raw_count} DUPS={dups} QUARANTINED={quarantined} CLEAN={clean_count} DIFF={diff}"
    )
    print(
        f"DELIVERED={delivered} CANCELLED={cancelled} RATE_PCT={rate_pct} "
        f"DELIVERED_REV={delivered_rev} MEAN_VAL={mean_val} MEDIAN_VAL={median_val}"
    )

    if OUT_JSON.exists():
        data = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        data["reconciliation"] = {
            "raw": raw_count,
            "duplicates_removed": dups,
            "quarantined": quarantined,
            "clean": clean_count,
            "difference": diff,
        }
        data["metrics"] = {
            "delivered_orders": delivered,
            "cancelled_orders": cancelled,
            "cancellation_rate_pct": rate_pct,
            "delivered_revenue": delivered_rev,
            "mean_order_value": mean_val,
            "median_order_value": median_val,
        }
        data["status"] = "audited"
        OUT_JSON.write_text(json.dumps(data, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()