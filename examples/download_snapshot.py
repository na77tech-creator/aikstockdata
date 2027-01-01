#!/usr/bin/env python3
"""Download a dated offline snapshot of aikstockdata.com public JSON feeds.

Stdlib only. Sends a descriptive User-Agent header (recommended; since 2026-12-31 any UA returns 200).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE_URL = "https://aikstockdata.com/data/public"
DEFAULT_FILES = ("index.json", "today.json", "disclosures.json")
USER_AGENT = "aikstockdata-snapshot/1.0 (+https://github.com/na77tech-creator/aikstockdata)"
TICKER_RE = re.compile(r"^\d{6}$")


def parse_tickers(raw: str | None) -> list[str]:
    if not raw:
        return []
    tickers: list[str] = []
    seen: set[str] = set()
    for part in raw.split(","):
        code = part.strip()
        if not code:
            continue
        if not TICKER_RE.match(code):
            raise ValueError(f"Invalid 6-digit KRX ticker: {code!r}")
        if code not in seen:
            seen.add(code)
            tickers.append(code)
    return tickers


def fetch_and_validate_json(url: str, timeout: float) -> tuple[int, bytes, object]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        status = int(resp.status)
        body = resp.read()
    try:
        parsed = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid JSON from {url}: {exc}") from exc
    return status, body, parsed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download an offline snapshot of aikstockdata.com public JSON files."
    )
    parser.add_argument(
        "--tickers",
        help="Optional comma-separated 6-digit KRX tickers (e.g. 005930,000660).",
    )
    parser.add_argument(
        "--out-dir",
        default="snapshots",
        help="Root output directory (default: snapshots).",
    )
    parser.add_argument(
        "--date",
        default=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
        help="Subdirectory date label (default: today in UTC, YYYY-MM-DD).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=20.0,
        help="Per-request HTTP timeout in seconds (default: 20).",
    )
    args = parser.parse_args()

    try:
        tickers = parse_tickers(args.tickers)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    targets: list[tuple[str, str]] = [(name, f"{BASE_URL}/{name}") for name in DEFAULT_FILES]
    for code in tickers:
        rel = f"s/{code}.json"
        targets.append((rel, f"{BASE_URL}/{rel}"))

    snapshot_dir = Path(args.out_dir) / args.date
    snapshot_dir.mkdir(parents=True, exist_ok=True)

    started_at = dt.datetime.now(dt.timezone.utc).isoformat()
    entries: list[dict[str, object]] = []
    failures = 0

    for rel_path, url in targets:
        dest = snapshot_dir / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            status, body, _ = fetch_and_validate_json(url, timeout=args.timeout)
            dest.write_bytes(body)
            digest = hashlib.sha256(body).hexdigest()
            entries.append(
                {
                    "path": rel_path,
                    "url": url,
                    "http_status": status,
                    "bytes": len(body),
                    "sha256": digest,
                    "ok": True,
                }
            )
            print(f"OK   {rel_path} ({status}, {len(body)} bytes)")
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
            failures += 1
            http_status = exc.code if isinstance(exc, urllib.error.HTTPError) else None
            entries.append(
                {
                    "path": rel_path,
                    "url": url,
                    "http_status": http_status,
                    "bytes": 0,
                    "sha256": None,
                    "ok": False,
                    "error": str(exc),
                }
            )
            print(f"FAIL {rel_path}: {exc}", file=sys.stderr)

    manifest = {
        "source": "https://aikstockdata.com/",
        "base_url": BASE_URL,
        "started_at_utc": started_at,
        "completed_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "snapshot_date": args.date,
        "total_files": len(entries),
        "failed_files": failures,
        "files": entries,
    }
    manifest_path = snapshot_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Manifest written to {manifest_path}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
