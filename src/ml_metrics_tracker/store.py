"""SQLite observation store. Idempotent per collection run, never overwrites history."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    run_id TEXT PRIMARY KEY,
    collected_at TEXT NOT NULL,
    query TEXT NOT NULL,
    site_id TEXT NOT NULL DEFAULT 'MLU'
);
CREATE TABLE IF NOT EXISTS observations (
    run_id TEXT NOT NULL,
    item_id TEXT NOT NULL,
    seller_id TEXT,
    title TEXT,
    category_id TEXT,
    permalink TEXT,
    currency_id TEXT,
    price REAL,
    sold_quantity INTEGER,
    date_created TEXT,
    status TEXT,
    sold_quantity_quality TEXT NOT NULL,
    raw_json TEXT NOT NULL,
    PRIMARY KEY (run_id, item_id),
    FOREIGN KEY (run_id) REFERENCES runs(run_id)
);
CREATE INDEX IF NOT EXISTS idx_obs_item ON observations(item_id);
CREATE INDEX IF NOT EXISTS idx_runs_query_date ON runs(query, collected_at);
"""


def connect(db_path: str) -> sqlite3.Connection:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA foreign_keys=ON")
    conn.executescript(SCHEMA)
    return conn


def normalize(item: dict[str, Any]) -> dict[str, Any]:
    raw_sold = item.get("sold_quantity")
    valid_sold = type(raw_sold) is int and raw_sold >= 0
    raw_price = item.get("price")
    price = float(raw_price) if type(raw_price) in (int, float) and raw_price >= 0 else None
    seller = item.get("seller")
    seller_id = str(seller["id"]) if isinstance(seller, dict) and seller.get("id") is not None else None
    return {
        "item_id": str(item["id"]), "seller_id": seller_id, "title": item.get("title"),
        "category_id": item.get("category_id"), "permalink": item.get("permalink"),
        "currency_id": item.get("currency_id"), "price": price,
        "sold_quantity": raw_sold if valid_sold else None,
        "date_created": item.get("date_created"), "status": item.get("status"),
        "sold_quantity_quality": "numeric_unverified" if valid_sold else "unavailable",
        "raw_json": json.dumps(item, ensure_ascii=False, separators=(",", ":")),
    }


def save_run(conn: sqlite3.Connection, run_id: str, collected_at: str, query: str, items: list[dict[str, Any]]) -> None:
    with conn:
        conn.execute("INSERT INTO runs(run_id,collected_at,query) VALUES(?,?,?)", (run_id, collected_at, query))
        for item in items:
            x = normalize(item)
            conn.execute(
                """INSERT INTO observations
                (run_id,item_id,seller_id,title,category_id,permalink,currency_id,price,
                sold_quantity,date_created,status,sold_quantity_quality,raw_json)
                VALUES (:run_id,:item_id,:seller_id,:title,:category_id,:permalink,:currency_id,:price,
                :sold_quantity,:date_created,:status,:sold_quantity_quality,:raw_json)""",
                {"run_id": run_id, **x},
            )
