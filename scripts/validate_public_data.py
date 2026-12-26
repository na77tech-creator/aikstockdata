#!/usr/bin/env python3
"""Zero-dependency validator for aikstockdata public JSON endpoints.

    python3 scripts/validate_public_data.py
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

BASE = "https://aikstockdata.com/data/public/"
UA = {"User-Agent": "aikstockdata-validator/1.0"}
VALID_SESSIONS = {"pre_open", "intraday", "after_close"}


def fetch_json(path: str, timeout: int = 10):
    req = urllib.request.Request(BASE + path.lstrip("/"), headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as res:
        if res.status != 200:
            raise RuntimeError(f"{path}: expected HTTP 200, got {res.status}")
        return json.loads(res.read().decode("utf-8"))


def is_num_or_none(val) -> bool:
    return val is None or (isinstance(val, (int, float)) and not isinstance(val, bool))


def main() -> int:
    errors: list[str] = []

    # 1) index.json
    try:
        idx = fetch_json("index.json")
        if not isinstance(idx, dict) or not idx:
            errors.append("index.json: expected non-empty JSON object")
        else:
            cov = idx.get("coverage")
            if not isinstance(cov, dict):
                errors.append("index.json: missing dict 'coverage'")
            else:
                pub = cov.get("published_n")
                uni = cov.get("universe_n")
                if isinstance(pub, int) and isinstance(uni, int):
                    if pub > uni:
                        errors.append(f"index.json: published_n ({pub}) > universe_n ({uni})")
                else:
                    errors.append(f"index.json: non-int coverage counts (published_n={pub!r}, universe_n={uni!r})")
            stale = idx.get("stale")
            freshness = idx.get("freshness") or idx.get("status")
            if isinstance(freshness, dict):
                freshness = freshness.get("status")
            print(f"[ok] index.json coverage={cov} freshness={freshness!r} stale={stale!r}")
    except Exception as exc:
        errors.append(f"index.json: {exc}")

    # 2) today.json
    try:
        today = fetch_json("today.json")
        if not isinstance(today, (dict, list)) or len(today) == 0:
            errors.append("today.json: expected non-empty JSON payload")
        else:
            print(f"[ok] today.json type={type(today).__name__} len={len(today)}")
    except Exception as exc:
        errors.append(f"today.json: {exc}")

    # 3) disclosures.json
    try:
        disc = fetch_json("disclosures.json")
        events = disc.get("events") if isinstance(disc, dict) else None
        if not isinstance(events, list):
            errors.append("disclosures.json: missing list 'events'")
        else:
            bad_sessions = []
            for i, ev in enumerate(events):
                if not isinstance(ev, dict):
                    errors.append(f"disclosures.json: events[{i}] is not an object")
                    continue
                sess = ev.get("session")
                if sess is not None and sess not in VALID_SESSIONS:
                    bad_sessions.append((i, sess))
            if bad_sessions:
                errors.append(f"disclosures.json: invalid session values sample={bad_sessions[:5]}")
            else:
                print(f"[ok] disclosures.json events={len(events)}")
    except Exception as exc:
        errors.append(f"disclosures.json: {exc}")

    # 4) s/005930.json
    try:
        s = fetch_json("s/005930.json")
        if not isinstance(s, dict):
            errors.append("s/005930.json: expected JSON object")
        else:
            quote = s.get("quote") if isinstance(s.get("quote"), dict) else {}
            close = quote.get("close", s.get("close"))
            volume = quote.get("volume", s.get("volume"))
            if s.get("code") != "005930":
                errors.append(f"s/005930.json: expected code=='005930', got {s.get('code')!r}")
            if not is_num_or_none(close):
                errors.append(f"s/005930.json: close must be number or null, got {close!r}")
            if not is_num_or_none(volume):
                errors.append(f"s/005930.json: volume must be number or null, got {volume!r}")
            print(f"[ok] s/005930.json code={s.get('code')!r} close={close!r} volume={volume!r}")
    except Exception as exc:
        errors.append(f"s/005930.json: {exc}")

    if errors:
        print("\n[FAIL] Validation errors:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\n[PASS] All aikstockdata public data checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
