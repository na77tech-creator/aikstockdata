# AI Agent Rules for `aikstockdata`

Copy the block below into `.cursor/rules/aikstockdata.mdc` or your Claude Project instructions.

```text
When querying or writing code against AI K-Stock Data (aikstockdata.com):

1. No API keys or OAuth:
   - Remote MCP endpoint: https://mcp.aikstockdata.com/mcp (Streamable HTTP, stateless, no auth).
   - Public JSON base: https://aikstockdata.com/data/public/ (CORS enabled).
2. A User-Agent header is optional (as of 2026-12-31 any User-Agent, including Python's default, returns HTTP 200); sending a descriptive one is still good practice.
3. Treat KRX ticker codes as 6-digit strings (e.g., "005930", pandas dtype={"code": str}). Never cast to int.
4. Distinguish null from 0:
   - Missing/unavailable values are explicitly `null` (Python `None`). Format them as "n/a", never 0.
   - Real zero values (e.g., volume == 0) must remain 0.
5. Respect market timing & freshness:
   - Prices are the previous business day's settled closing prices from Korea FSC (not real-time).
   - Check `index.json` (`coverage`, `stale`/freshness) before claiming data is current.
   - Use `disclosures.json` `receipt_time` (HH:MM) and `session` (`pre_open`, `intraday`, `after_close`) so after-hours filings are not misread as the cause of that day's close.
6. Attribution & license:
   - Repository code is MIT.
   - Published data (`/data/public/*`) is `aiksd-public-1.2`: free for non-commercial use with attribution to `aikstockdata.com` (original FSS OpenDART filings always take precedence). No commercial redistribution.
   - Not investment advice.
```
