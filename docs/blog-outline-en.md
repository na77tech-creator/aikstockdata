# Why I Built a Keyless Korean Stock & DART Disclosures MCP Server with Static JSON

- **Target Platforms:** Dev.to, Hashnode
- **Target Keywords:** korean stock market api free, keyless mcp server, dart disclosures api, krx stock data python

## Outline (H2)

1. **The Auth Wall in Korean Market Data**
   - Official APIs (FSS OpenDART, Korea FSC) require API keys and return Korean field names.
   - Existing MCP servers proxy live brokerage keys, blocking first-time LLM tests.
2. **Why Static Daily JSON + Stateless Remote MCP?**
   - Pre-generated JSON/CSV published once per trading day around 18:30 KST with `Access-Control-Allow-Origin: *`.
   - Thin Streamable HTTP MCP layer (https://mcp.aikstockdata.com/mcp) exposing 12 read-only tools with zero auth or signup.
3. **The Missing Signal: DART Receipt Time (`HH:MM`)**
   - OpenDART search API only returns filing dates, not timestamps.
   - Tagging `pre_open` / `intraday` / `after_close` prevents LLMs from misattributing after-hours filings to that day's closing price.
4. **Honest Data Engineering: `null` vs `0` and Computed `stale` Status**
   - Never coerce missing values to `0`.
   - Expose coverage and freshness in `index.json` so agents verify snapshot age automatically.
5. **Try It in 30 Seconds**
   - Connect via `claude mcp add --transport http aikstockdata https://mcp.aikstockdata.com/mcp`.
   - Link to `examples/quickstart.py`, `examples/disclosures_watch.py`, and `scripts/validate_public_data.py`.
6. **Constraints & License**
   - Previous business day's settled closes (not real-time); MIT code + `aiksd-public-1.2` non-commercial data with attribution.

## Canonical Links

- Site: https://aikstockdata.com/
- Data Catalog: https://aikstockdata.com/data/public/index.json
- GitHub (MIT): https://github.com/na77tech-creator/aikstockdata
