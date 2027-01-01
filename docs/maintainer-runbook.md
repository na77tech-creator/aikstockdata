# Maintainer Runbook / 메인테이너 런북

Day-to-day checks for `na77tech-creator/aikstockdata`. Everything here is free and keyless.

일일 점검 목록입니다. 모두 무료·무키로 실행합니다.

## 1. Daily smoke check / 일일 스모크 점검

Run after the ~18:30 KST publish (or any time):

```bash
python3 scripts/validate_public_data.py
python3 examples/mcp_client_smoke.py
python3 scripts/check_doc_links.py
python3 -m unittest discover -s tests -v
python3 scripts/audit_repo_readiness.py
```

- `validate_public_data.py` — `index.json` coverage, `disclosures.json` session values, `s/005930.json` `null`/number contract.
- `mcp_client_smoke.py` — `tools/list` (12 tools) and `tools/call get_market_summary`.
- `check_doc_links.py` — broken relative links in the main docs.
- `unittest` — offline helper tests (no network).
- `audit_repo_readiness.py` — expected files, secret-pattern scan, Makefile tabs.

GitHub Actions also runs `.github/workflows/daily-smoke.yml` (19:15 KST, Mon–Fri) and the offline CI in `.github/workflows/ci-offline.yml`.

## 2. PR review checklist / PR 리뷰 체크리스트

1. One resource or one change per PR; no hardcoded stock counts (read `index.json`).
2. `null` vs `0` handled correctly (missing → `"n/a"`, real `0` stays `0`).
3. Descriptive `User-Agent` header in new HTTP code (recommended, not required — any UA returns 200 as of 2026-12-31).
4. No API keys, tokens, credentials, or `.env` files.
5. `git diff --check` and the syntax/smoke checks above pass.
6. Claims about the data match the live endpoints (previous business day's settled close, not real-time).

## 3. License boundary check / 라이선스 경계

- Code, schemas, and examples: **MIT**.
- Published data (`/data/public/*`): **`aiksd-public-1.2`** — free non-commercial use with attribution to `aikstockdata.com`; commercial redistribution is not permitted.
- Data sources: Korea FSC Public Data Portal (KOGL Type 1: attribution) and FSS OpenDART.
- Never describe the data as "commercial use allowed" or "real-time".

## 4. Release notes / 변경 기록

- Add user-visible changes to `CHANGELOG.md` under `[Unreleased]`.
- No formal version tags until they are actually released.

## 5. Security / 보안

- Report privately via GitHub Private Vulnerability Reporting (see `SECURITY.md`).
- Never paste secrets into issues; rotate anything that was exposed.
