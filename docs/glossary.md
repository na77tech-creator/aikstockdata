# Glossary / 용어집

Korean–English glossary of the domain terms used across `aikstockdata.com` (`na77tech-creator/aikstockdata`).

| Term (EN) | 용어 (KO) | Meaning / 뜻 |
| --- | --- | --- |
| T+1 confirmed close | T+1 확정 종가 | Official end-of-day closing price from Korea FSC, published the next business day; never real-time. / 금융위 공공데이터의 확정 종가. 실시간이 아니라 전 영업일 값입니다. |
| OpenDART / DART | 전자공시시스템 | FSS electronic disclosure system — the source of corporate filings. / 금융감독원 전자공시시스템. 공시 원문의 출처입니다. |
| receipt_time | 접수 시각 (HH:MM) | Exact filing receipt time collected separately (the public API gives only the date). / 공개 API에는 없는 접수 시각(시:분). |
| session | 장 구분 | Trading-session tag: `pre_open` (장전), `intraday` (장중), `after_close` (장마감 후). / 공시가 장중·장후 중 언제 접수됐는지 구분하는 태그. |
| coverage | 수록 범위 | `universe_n`, `published_n`, `excluded_n` in `index.json` — live counts, never hardcode them. / 대상·정상수집·제외 종목 수. 고정 종목 수를 하드코딩하지 않습니다. |
| null vs 0 | 결측값과 0 | Missing values are `null` (never coerced to 0); a real 0 stays 0. / 모르는 값은 null, 실제 0은 0입니다. |
| freshness / stale | 신선도 / 지연 | `index.json` freshness status (`fresh` / `delayed` / `stale`) plus `stale_after`. / 데이터가 낡았는지 판정하는 상태와 기준 날짜. |
| snapshot_id | 스냅샷 ID | Identifier of a publishing run (e.g. `20261226-150312`). / 발행 회차 식별자. |
| Remote MCP server | 원격 MCP 서버 | Stateless Streamable HTTP MCP endpoint at https://mcp.aikstockdata.com/mcp (12 read-only tools, no auth). / 인증 없이 쓰는 원격 MCP 서버. |
| disclosure impact | 공시 이후 주가 경로 | Median market-adjusted return at +1/+5/+20 trading days by filing type — a historical record, not a forecast. / 공시 유형별 이후 중앙값 통계. 예측이 아닙니다. |
| aiksd-public-1.1 | 데이터 이용 조건 | Published data license: free non-commercial use with attribution; commercial redistribution not permitted. Code is MIT. / 출처 표기 비영리 이용. 상업적 재배포 불허. |
