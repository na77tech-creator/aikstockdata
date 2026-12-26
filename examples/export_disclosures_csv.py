#!/usr/bin/env python3
"""Export aikstockdata.com disclosures.json events to an Excel-friendly CSV (UTF-8-BOM).

Stdlib only. Supports reading from the live feed or a local snapshot file.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

DISCLOSURES_URL = "https://aikstockdata.com/data/public/disclosures.json"
USER_AGENT = "aikstockdata-csv-export/1.0 (+https://github.com/na77tech-creator/aikstockdata)"
VALID_SESSIONS = ("pre_open", "intraday", "after_close")
TICKER_KEYS = ("code", "stock_code", "ticker", "symbol", "corp_code")


def fmt_cell(value: object) -> str:
    """Format missing values as 'n/a' while preserving real numeric 0."""
    if value is None or value == "":
        return "n/a"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def normalize_ticker(event: dict[str, object]) -> None:
    """Keep 6-digit numeric ticker codes zero-padded as strings."""
    for key in TICKER_KEYS:
        if key not in event:
            continue
        raw = event[key]
        if isinstance(raw, int) and not isinstance(raw, bool):
            event[key] = f"{raw:06d}"
        elif isinstance(raw, str) and raw.strip().isdigit() and len(raw.strip()) <= 6:
            event[key] = raw.strip().zfill(6)


def load_disclosures(input_path: str | None, timeout: float) -> dict[str, object]:
    if input_path:
        data = json.loads(Path(input_path).read_text(encoding="utf-8"))
    else:
        req = urllib.request.Request(
            DISCLOSURES_URL,
            headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object in disclosures.json")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert disclosures.json events into a UTF-8-BOM CSV file."
    )
    parser.add_argument(
        "--input",
        help="Optional local path to disclosures.json (defaults to live URL).",
    )
    parser.add_argument(
        "--session",
        choices=VALID_SESSIONS,
        help="Optional filter by session (pre_open, intraday, after_close).",
    )
    parser.add_argument(
        "--out",
        default=f"disclosures_{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')}.csv",
        help="Output CSV path (default: disclosures_YYYY-MM-DD.csv).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=20.0,
        help="HTTP timeout in seconds when fetching live URL (default: 20).",
    )
    args = parser.parse_args()

    try:
        payload = load_disclosures(args.input, timeout=args.timeout)
    except (OSError, urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: failed to load disclosures.json: {exc}", file=sys.stderr)
        return 1

    raw_events = payload.get("events")
    if not isinstance(raw_events, list):
        print("ERROR: disclosures.json missing 'events' list", file=sys.stderr)
        return 1

    events: list[dict[str, object]] = []
    for item in raw_events:
        if not isinstance(item, dict):
            continue
        row = dict(item)
        if args.session and row.get("session") != args.session:
            continue
        normalize_ticker(row)
        events.append(row)

    # Build deterministic column order from observed keys without inventing fake fields.
    fieldnames: list[str] = []
    preferred_order = ("date", "receipt_time", "session", "code", "stock_code", "ticker", "name", "title")
    seen: set[str] = set()
    for key in preferred_order:
        if any(key in ev for ev in events):
            fieldnames.append(key)
            seen.add(key)
    for ev in events:
        for key in ev.keys():
            if key not in seen:
                fieldnames.append(key)
                seen.add(key)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if not fieldnames:
        fieldnames = ["receipt_time", "session"]

    with out_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for ev in events:
            writer.writerow({k: fmt_cell(ev.get(k)) for k in fieldnames})

    print(f"Wrote {len(events)} row(s) to {out_path} (encoding=utf-8-sig)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
