# Troubleshooting / 트러블슈팅 가이드

Common issues when integrating `aikstockdata.com` public JSON feeds or the remote MCP endpoint (https://mcp.aikstockdata.com/mcp).

## 1. HTTP 403 / User-Agent (no longer blocked) / HTTP 403·User-Agent

- **Status / 현황**: As of 2026-12-31 every User-Agent — including Python's default `Python-urllib/3.x` and requests with no UA header — returns HTTP `200`; the old CDN bot filter is off.
- **Fix / 해결**: If a `403` ever appears, retry with any `User-Agent` header (a descriptive one is good practice).

  ```python
  req = urllib.request.Request(
      "https://aikstockdata.com/data/public/index.json",
      headers={"User-Agent": "my-app/1.0 (+https://example.com)"},
  )
  ```

## 2. Leading zeros stripped (`"005930"` -> `5930`) / 종목 코드 앞자리 0 소실

- **Cause / 원인**: Excel, CSV auto-parsers, and pandas default inference convert 6-digit KRX codes to integers.
- **Fix / 해결**: Always treat ticker codes as strings (`dtype={"code": str}` in pandas, **Text** column type in Excel/Google Sheets, `.zfill(6)` when normalizing).

## 3. `TypeError` or misread `null` vs `0` / `null`과 `0` 혼동

- **Cause / 원인**: Stocks without a quote on a given date return `null` (`None` in Python) for fields like `close` or `volume`. Formatting with `f"{val:,}"` crashes, while `val or "n/a"` wrongly hides real `0` values.
- **Fix / 해결**: Check explicitly for `None` (`"n/a" if val is None else f"{val:,}"`). Do **not** use truthiness checks like `if not val:`.

## 4. Unexpected `stale` flag or old snapshot date / 데이터 갱신 지연

- **Cause / 원인**: Feeds refresh once daily (~18:30 KST, previous business day's settled close basis). Weekends, Korean market holidays, or upstream delays can leave `stale` true.
- **Fix / 해결**: Check `index.json` freshness/`stale` status and `coverage` (`published_n` / `universe_n`) before running downstream jobs or alerts.

## 5. `after_close` disclosure vs same-day close price / 장 마감 후 공시 시점 주의

- **Cause / 원인**: A filing tagged `session: "after_close"` was received after the regular close, so pairing it with that same day's closing price introduces look-ahead bias.
- **Fix / 해결**: Filter or bucket events by `session` (`pre_open`, `intraday`, `after_close`) and `receipt_time` (`HH:MM`) before computing event returns.

## 6. MCP connection errors (Streamable HTTP vs legacy SSE) / MCP 연결 오류

- **Cause / 원인**: Older MCP client configs assume a legacy SSE endpoint or require an API key header.
- **Fix / 해결**: Use the stateless **Streamable HTTP** endpoint with no auth header:
  - URL: https://mcp.aikstockdata.com/mcp
  - Registry ID: `com.aikstockdata/mcp`
  - Ensure your HTTP client accepts both `application/json` and `text/event-stream` response payloads.
