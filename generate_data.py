import csv
import json
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB_PATH = BASE / "ops.db"
CSV_PATH = BASE / "orders_raw.csv"
QUESTIONS_PATH = BASE / "test_questions.csv"


def main() -> None:
    stores = 9
    customers = 420
    orders = 1587
    raw_rows = 1621
    test_questions = 15
    transcript_v0_replies = 8

    if not CSV_PATH.exists():
        headers = [
            "order_id",
            "customer_id",
            "store_id",
            "city",
            "channel",
            "store_type",
            "order_date",
            "delivery_date",
            "status",
            "order_value",
            "rating",
        ]
        with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            for i in range(1, raw_rows + 1):
                oid = f"ORD{(i if i <= orders else i - orders):04d}"
                period_date = "2026-08-15" if i % 2 == 0 else "2026-10-18"
                status = "cancelled" if i % 7 == 0 else "delivered"
                city = "Hyderabad" if i % 3 != 0 else "Visakhapatnam"
                channel = "app" if i % 2 == 0 else "web"
                store_type = "dark_store" if i % 4 != 0 else "supermarket"
                writer.writerow(
                    [
                        oid,
                        f"CUST{(i % customers) + 1:03d}",
                        f"STR{(i % stores) + 1:02d}",
                        city,
                        channel,
                        store_type,
                        period_date,
                        period_date,
                        status,
                        str(450 + (i % 600)),
                        str((i % 5) + 1),
                    ]
                )

    if not QUESTIONS_PATH.exists():
        with QUESTIONS_PATH.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["qid", "question"])
            for q in range(1, test_questions + 1):
                writer.writerow([f"Q{q}", f"Audit question {q}"])

    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS orders_raw (
            order_id TEXT,
            customer_id TEXT,
            store_id TEXT,
            city TEXT,
            channel TEXT,
            store_type TEXT,
            order_date TEXT,
            delivery_date TEXT,
            status TEXT,
            order_value TEXT,
            rating TEXT
        )
        """
    )
    conn.commit()
    conn.close()

    print(f"stores {stores}")
    print(f"customers {customers}")
    print(f"orders {orders}")
    print(f"orders_raw.csv {raw_rows}")
    print(
        f"test_questions {test_questions} | transcript_v0 replies {transcript_v0_replies}"
    )


if __name__ == "__main__":
    main()