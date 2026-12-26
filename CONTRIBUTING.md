# Contributing / 기여 가이드

Thanks for helping improve **AI K-Stock Data (`aikstockdata`)**.

## Ground Rules / 기본 원칙

- **No API keys or secrets:** Keep examples and MCP setups keyless and unauthenticated. Never commit tokens, credentials, or `.env` files.
- **License boundary:** Code, schemas, and scripts in this repository are **MIT**. Published datasets (`/data/public/*`) follow **`aiksd-public-1.1`** (free non-commercial use with attribution; no commercial redistribution).
- **No hardcoded volatile counts:** Coverage changes every trading day. Reference `index.json` (`coverage.universe_n`, `coverage.published_n`) instead of typing fixed stock counts.
- **Explicit `null` handling:** Missing market values are `null` (never coerce to `0`). Format `None`/`null` as `"n/a"` while keeping genuine `0` as `0`.
- **Send a custom `User-Agent`** in scripts and examples — a default library user agent may still be rejected with HTTP 403 by CDN bot filters.

## Before Opening a PR / PR 제출 전 체크

1. Run `git diff --check` to catch whitespace or formatting issues.
2. Run relevant smoke/syntax checks (e.g., `python3 -m py_compile` for Python scripts, `bash -n` for shell scripts, `node --check` for JS/MJS).
3. Verify any new URL or field name against the live `aikstockdata.com` endpoints.

---

## 한국어 요약

- **무키·무비밀 원칙:** 모든 예제·문서는 API 키·가입 없이 바로 실행 가능해야 합니다.
- **라이선스 구분:** 저장소 코드는 MIT, 발행 데이터는 출처 표기 비영리 이용(`aiksd-public-1.1`)입니다.
- **변동 수치·결측치:** 종목 수를 고정 기입하지 않고 `index.json`을 참조하며, 결측값(`null`)을 `0`으로 바꾸지 않습니다.
- **User-Agent:** 스크립트·예제에는 고유한 `User-Agent` 헤더를 넣어 주세요. 기본 라이브러리 이름표는 CDN 봇 필터에서 HTTP 403을 받을 수 있습니다.
- **PR 전 점검:** `git diff --check`와 스크립트 문법·스모크 테스트를 통과한 뒤 제출해 주세요.
