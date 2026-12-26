#!/usr/bin/env python3
"""Offline repository readiness audit for na77tech-creator/aikstockdata.

Stdlib only. Checks:
1. Presence of community, DX, and governance files from Waves 1-9.
2. Basic secret-leak regex scan (excluding .git/ and this script).
3. Makefile tab-indentation sanity check (if Makefile exists).

Exit code: 0 if no secret hits or Makefile indentation issues, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SELF_NAME = Path(__file__).name

EXPECTED_FILES = (
    # Governance & community
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "DATA_NOTICE.md",
    "CITATION.cff",
    "CHANGELOG.md",
    ".editorconfig",
    ".gitignore",
    "Makefile",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/data-issue.md",
    ".github/workflows/daily-smoke.yml",
    ".github/workflows/ci-offline.yml",
    # Examples
    "examples/README.md",
    "examples/quickstart.py",
    "examples/fetch_stock_safe.mjs",
    "examples/curl_recipes.sh",
    "examples/disclosures_watch.py",
    "examples/mcp_client_smoke.py",
    "examples/pandas_quickstart.py",
    "examples/browser_widget.html",
    "examples/download_snapshot.py",
    "examples/export_disclosures_csv.py",
    # Scripts & tests
    "scripts/validate_public_data.py",
    "scripts/check_doc_links.py",
    "scripts/audit_repo_readiness.py",
    "tests/test_examples.py",
    # Docs
    "docs/README.md",
    "docs/architecture.md",
    "docs/troubleshooting.md",
    "docs/spreadsheets-guide.md",
    "docs/mcp-tools-cheatsheet.md",
    "docs/cursor-claude-rules.md",
    "docs/github-community-checklist.md",
    "docs/blog-outline-ko.md",
    "docs/blog-outline-en.md",
)

EXCLUDED_DIRS = {".git", "__pycache__", "node_modules", "snapshots"}
BINARY_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf",
    ".zip", ".tar", ".gz", ".pyc", ".woff", ".woff2", ".ttf",
}

SECRET_PATTERNS = (
    ("api-key-sk", re.compile(r"(?<![A-Za-z0-9_])sk-[A-Za-z0-9_-]{20,}")),
    ("aws-access-key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("github-pat", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("private-key-header", re.compile(r"BEGIN [A-Z0-9 ]*PRIVATE KEY")),
)


def check_expected_files(root: Path) -> tuple[int, int]:
    ok_count = 0
    missing_count = 0
    print("=== File Presence Check ===")
    for rel in EXPECTED_FILES:
        exists = (root / rel).is_file()
        status = "[OK]     " if exists else "[MISSING]"
        print(f"{status} {rel}")
        if exists:
            ok_count += 1
        else:
            missing_count += 1
    print(f"Summary: {ok_count} OK, {missing_count} MISSING (non-fatal)\n")
    return ok_count, missing_count


def scan_secrets(root: Path) -> list[str]:
    print("=== Secret Leak Scan ===")
    findings: list[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if any(part in EXCLUDED_DIRS for part in rel_parts):
            continue
        if path.name == SELF_NAME and path.parent.name == "scripts":
            continue
        if path.suffix.lower() in BINARY_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = path.relative_to(root).as_posix()
        for line_no, line in enumerate(text.splitlines(), start=1):
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    findings.append(f"{rel}:{line_no} ({label})")
    if findings:
        for item in findings:
            print(f"[FAIL] Potential secret pattern: {item}")
    else:
        print("[OK] No secret patterns detected.")
    print()
    return findings


def check_makefile_tabs(root: Path) -> list[str]:
    makefile = root / "Makefile"
    print("=== Makefile Indentation Check ===")
    if not makefile.is_file():
        print("[SKIP] Makefile not found.\n")
        return []

    errors: list[str] = []
    in_recipe = False
    lines = makefile.read_text(encoding="utf-8", errors="replace").splitlines()
    for line_no, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if line.startswith("\t"):
            continue
        if line.startswith(" "):
            if in_recipe:
                errors.append(f"Makefile:{line_no}: recipe line starts with spaces instead of tab")
            continue
        # Non-indented line: target definition vs variable assignment
        if ":" in line and not line.startswith(".") and ":=" not in line and "?=" not in line:
            in_recipe = True
        elif line.startswith(".PHONY"):
            in_recipe = False
        elif "=" in line:
            in_recipe = False

    if errors:
        for err in errors:
            print(f"[FAIL] {err}")
    else:
        print("[OK] Makefile recipe indentation looks valid.")
    print()
    return errors


def main() -> int:
    check_expected_files(REPO_ROOT)
    secret_hits = scan_secrets(REPO_ROOT)
    makefile_errors = check_makefile_tabs(REPO_ROOT)
    if secret_hits or makefile_errors:
        print(
            f"AUDIT FAILED: {len(secret_hits)} secret hit(s), "
            f"{len(makefile_errors)} Makefile issue(s).",
            file=sys.stderr,
        )
        return 1
    print("AUDIT PASSED: no secret leaks or Makefile indentation errors found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
