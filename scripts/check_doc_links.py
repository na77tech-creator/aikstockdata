#!/usr/bin/env python3
"""Check local relative markdown links across repo docs (optional --online)."""
from __future__ import annotations

import argparse
import glob
import os
import re
import sys
import urllib.error
import urllib.request

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
DEFAULT_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "DATA_NOTICE.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "examples/README.md",
]
UA = {"User-Agent": "aikstockdata-doc-link-check/1.0"}


def check_online(url: str, timeout: int = 8) -> str | None:
    req = urllib.request.Request(url, headers=UA, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return None if res.status < 400 else f"HTTP {res.status}"
    except urllib.error.HTTPError as exc:
        if exc.code == 405:
            req_get = urllib.request.Request(url, headers=UA, method="GET")
            try:
                with urllib.request.urlopen(req_get, timeout=timeout) as res:
                    return None if res.status < 400 else f"HTTP {res.status}"
            except Exception as inner:
                return str(inner)
        return f"HTTP {exc.code}"
    except Exception as exc:
        return str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate markdown links.")
    parser.add_argument("--online", action="store_true", help="Also probe https:// links")
    args = parser.parse_args()

    files = list(DEFAULT_FILES) + sorted(glob.glob("docs/*.md"))
    existing = [f for f in files if os.path.isfile(f)]
    broken: list[tuple[str, str, str]] = []
    seen_online: dict[str, str | None] = {}

    for path in existing:
        base_dir = os.path.dirname(path) or "."
        text = open(path, encoding="utf-8").read()
        for raw_target in LINK_RE.findall(text):
            target = raw_target.strip().split()[0].strip("<>")
            if target.startswith(("#", "mailto:", "tel:")):
                continue
            if target.startswith(("http://", "https://")):
                if args.online:
                    if target not in seen_online:
                        seen_online[target] = check_online(target)
                    if seen_online[target]:
                        broken.append((path, target, seen_online[target]))
                continue
            local = target.split("#", 1)[0]
            if not local:
                continue
            resolved = os.path.normpath(os.path.join(base_dir, local))
            if not os.path.exists(resolved):
                broken.append((path, target, "missing local file"))

    print(f"[checked] files={len(existing)} online={args.online} broken={len(broken)}")
    for path, target, reason in broken:
        print(f"  - {path}: {target} ({reason})", file=sys.stderr)
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
