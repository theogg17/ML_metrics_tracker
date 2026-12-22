"""Command-line collector and explicitly conservative report."""
from __future__ import annotations

import argparse
import os
import sqlite3
import sys
import uuid
from datetime import datetime, timezone

from .api import MeliClient, MeliAPIError
from .store import connect, save_run


def collect(query: str, limit: int, db_path: str) -> None:
    client = MeliClient(os.getenv("MELI_ACCESS_TOKEN", ""), timeout=float(os.getenv("MLTRACKER_TIMEOUT", "15")))
    result = client.search(query, limit)
    summaries = result["results"]
    items = []
    errors = []
    for entry in summaries:
        item_id = entry.get("id")
        if not isinstance(item_id, str) or not item_id.startswith("MLU"):
            continue
        try:
            items.append(client.item(item_id))
        except (MeliAPIError, ValueError) as exc:
            errors.append((item_id, str(exc)))
    if not items:
        raise MeliAPIError(f"No item details collected; search results={len(summaries)}, detail errors={len(errors)}. No run saved.")
    conn = connect(db_path)
    try:
        run_id = str(uuid.uuid4())
        save_run(conn, run_id, datetime.now(timezone.utc).isoformat(), query, items)
        print(f"saved run={run_id}; items={len(items)}; errors={len(errors)}; database={db_path}")
        for item_id, message in errors:
            print(f"warning {item_id}: {message}", file=sys.stderr)
    finally:
        conn.close()


def report(query: str, db_path: str) -> None:
    conn = connect(db_path)
    try:
        row = conn.execute(
            "SELECT run_id,collected_at FROM runs WHERE query=? ORDER BY collected_at DESC LIMIT 1", (query,)
        ).fetchone()
        if row is None:
            print("No collection runs for this query yet.")
            return
        run_id, collected_at = row
        n, priced, counted, min_price, max_price, avg_price = conn.execute(
            """SELECT COUNT(*),COUNT(price),COUNT(sold_quantity),
                      MIN(price),MAX(price),AVG(price)
               FROM observations WHERE run_id=?""", (run_id,)
        ).fetchone()
        print(f"query={query}; timestamp={collected_at}; observed_listings={n}")
        print(f"numeric_price_coverage={priced}/{n}; numeric_sold_counter_coverage={counted}/{n}")
        print(f"price_range={min_price}..{max_price}; unweighted_mean={avg_price}")
        print("SALES STATUS: unavailable/unverified; no market-level or daily sales estimate.")
        print("NOTE: prices can represent different currencies, packs or variants; verify comparability before inference.")
    finally:
        conn.close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mercado Libre Uruguay observation collector")
    parser.add_argument("--db", default=os.getenv("MLTRACKER_DB", "data/ml_metrics.sqlite3"))
    commands = parser.add_subparsers(dest="command", required=True)
    p_collect = commands.add_parser("collect")
    p_collect.add_argument("--query", required=True)
    p_collect.add_argument("--limit", type=int, default=10)
    p_report = commands.add_parser("report")
    p_report.add_argument("--query", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "collect":
            collect(args.query, args.limit, args.db)
        else:
            report(args.query, args.db)
    except (MeliAPIError, ValueError, sqlite3.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
