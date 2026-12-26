#!/usr/bin/env python3
"""Fetch index.json freshness and filter DART disclosures by ticker or session.

Standard library only. No API key.

    python3 examples/disclosures_watch.py --session after_close --limit 5
    python3 examples/disclosures_watch.py --ticker 005930 --limit 5
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request

BASE = "https://aikstockdata.com/data/public/"
UA = {"User-Agent": "aikstockdata-disclosures-watch/1.0"}
VALID_SESSIONS = ("pre_open", "intraday", "after_close")


def fetch_json(path: str, timeout: int = 10) -> dict:
    req = urllib.request.Request(BASE + path.lstrip("/"), headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as res:
        return json.loads(res.read().decode("utf-8"))


def first_non_empty(item: dict, keys: tuple[str, ...]) -> str:
    for k in keys:
        val = item.get(k)
        if val is not None and str(val).strip() != "":
            return str(val)
    return "n/a"


def main() -> int:
    parser = argparse.ArgumentParser(description="Filter daily Korean DART disclosures.")
    parser.add_argument("--ticker", help="6-digit KRX ticker string (e.g. 005930)")
    parser.add_argument("--session", choices=VALID_SESSIONS, help="Filter by trading session tag")
    parser.add_argument("--limit", type=int, default=20, help="Max rows to display")
    args = parser.parse_args()

    if args.ticker and not re.fullmatch(r"\d{6}", args.ticker):
        print(f"error: --ticker must be a 6-digit string, got {args.ticker!r}", file=sys.stderr)
        return 2

    try:
        index_data = fetch_json("index.json")
        disclosures = fetch_json("disclosures.json")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"error: failed to fetch data: {exc}", file=sys.stderr)
        return 1

    cov = index_data.get("coverage") or {}
    fresh = index_data.get("freshness")
    if isinstance(fresh, dict):
        fresh_status = fresh.get("status", "n/a")
        quote_as_of = fresh.get("quote_as_of", "n/a")
        stale_after = fresh.get("stale_after", "n/a")
    else:
        fresh_status = fresh if fresh is not None else "n/a"
        quote_as_of = index_data.get("quote_basis_date", "n/a")
        stale_after = "n/a"
    stale_flag = index_data.get("stale")

    print(
        f"[index] published_n={cov.get('published_n', 'n/a')} "
        f"universe_n={cov.get('universe_n', 'n/a')} "
        f"excluded_n={cov.get('excluded_n', 'n/a')} "
        f"freshness={fresh_status} "
        f"quote_as_of={quote_as_of} "
        f"stale_after={stale_after} "
        f"stale={stale_flag if stale_flag is not None else 'n/a'}"
    )
    if stale_flag is True or str(fresh_status).lower() == "stale":
        print("[warn] dataset reports stale status — verify snapshot date before relying on results.", file=sys.stderr)

    events = disclosures.get("events")
    if not isinstance(events, list):
        print("[warn] 'events' list missing in disclosures.json", file=sys.stderr)
        return 0

    rows = []
    for ev in events:
        if not isinstance(ev, dict):
            continue
        code = first_non_empty(ev, ("code", "ticker", "stock_code"))
        session = ev.get("session") or "n/a"
        if args.ticker and code != args.ticker:
            continue
        if args.session and session != args.session:
            continue
        receipt = first_non_empty(ev, ("receipt_time", "time"))
        name = first_non_empty(ev, ("name", "corp_name", "company"))
        title = first_non_empty(ev, ("title", "report_nm", "label", "summary"))
        rows.append((receipt, session, code, name, title))

    print(f"[disclosures] matched={len(rows)} (showing up to {max(args.limit, 0)})")
    for receipt, session, code, name, title in rows[: max(args.limit, 0)]:
        print(f"- {receipt} | {session} | {code} {name} | {title}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
