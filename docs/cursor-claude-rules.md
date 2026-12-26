# AI Agent Rules for `aikstockdata`

Copy the block below into `.cursor/rules/aikstockdata.mdc` or your Claude Project instructions.

```text
When querying or writing code against AI K-Stock Data (aikstockdata.com):

1. No API keys or OAuth:
   - Remote MCP endpoint: https://mcp.aikstockdata.com/mcp (Streamable HTTP, stateless, no auth).
   - Public JSON base: https://aikstockdata.com/data/public/ (CORS enabled).
2. Send a custom User-Agent header in scripts (a default library user agent may be rejected with HTTP 403).
3. Treat KRX ticker codes as 6-digit strings (e.g., "005930", pandas dtype={"code": str}). Never cast to int.
4. Distinguish null from 0:
   - Missing/unavailable values are explicitly `null` (Python `None`). Format them as "n/a", never 0.
   - Real zero values (e.g., volume == 0) must remain 0.
5. Respect market timing & freshness:
   - Prices are confirmed T+1 closing prices from Korea FSC (not real-time).
   - Check `index.json` (`coverage`, `stale`/freshness) before claiming data is current.
   - Use `disclosures.json` `receipt_time` (HH:MM) and `session` (`pre_open`, `intraday`, `after_close`) so after-hours filings are not misread as the cause of that day's close.
6. Attribution & license:
   - Repository code is MIT.
   - Published data (`/data/public/*`) is `aiksd-public-1.1`: free for non-commercial use with attribution to `aikstockdata.com` (original FSS OpenDART filings always take precedence). No commercial redistribution.
   - Not investment advice.
```
