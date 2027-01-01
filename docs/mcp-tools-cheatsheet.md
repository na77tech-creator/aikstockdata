# MCP Tools Cheatsheet (`aikstockdata`)

- **Remote Endpoint:** https://mcp.aikstockdata.com/mcp
- **Transport:** Streamable HTTP (stateless JSON-RPC, no auth, no API key)
- **Official MCP Registry ID:** `com.aikstockdata/mcp`

> **Verify live input schemas:** Run `./examples/curl_recipes.sh` (section 5: `tools/list`) to inspect exact parameter names and required flags directly from the running server.

| Tool | What It Returns |
| --- | --- |
| `get_today` | Daily Korean market digest (index moves, breadth, 52-week high/low counts, top disclosures & growth) |
| `search_stock` | Find a 6-digit ticker from Korean/English name fragment or code (excludes ETFs) |
| `get_stock` | Single stock snapshot by 6-digit code: prior-day settled close, change, market cap, latest financials |
| `get_rankings` | Measured DART financial rankings (`kind='growth'` or `kind='quiet'`) |
| `get_market_summary` | KOSPI/KOSDAQ index close, change, % and advance/decline breadth only |
| `list_stocks` | Filtered stock list (turnaround, 52-week highs/lows, rankings, optional market-cap bounds) |
| `get_earnings` | DART earnings including preliminary (`잠정`) results filed ~2 weeks early |
| `get_earnings_calendar` | Who filed vs not-yet filed against statutory deadlines, plus newly arrived filings |
| `get_history` | Accumulated daily closes, period high/low, drawdown from high, and volume multiple |
| `get_disclosure_impact` | Median market-adjusted return at +1/+5/+20 trading days per filing type (check `h20_status`) |
| `get_disclosures` | DART filings with receipt time (`HH:MM`) and `session` (`pre_open`/`intraday`/`after_close`) |
| `get_data_urls` | Direct URLs for every public JSON/CSV dataset (no signup, no API key) |
