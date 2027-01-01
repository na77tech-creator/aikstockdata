# Examples Index

Quick, keyless examples for reading `aikstockdata.com` public JSON datasets and verifying the remote MCP endpoint.

| File | Language | Command | Purpose |
| --- | --- | --- | --- |
| `quickstart.py` | Python 3 (stdlib) | `python3 examples/quickstart.py` | Basic stock lookup with `None`-safe formatting (`n/a` vs `0`) |
| `fetch_stock_safe.mjs` | Node.js | `node examples/fetch_stock_safe.mjs` | Defensive `fetch` with timeout, backoff retry, and 6-digit ticker validation |
| `curl_recipes.sh` | Bash + `curl` (`jq` optional) | `./examples/curl_recipes.sh` | Recipes for `index.json`, `today.json`, `disclosures.json`, `s/005930.json`, and MCP `tools/list` |
| `disclosures_watch.py` | Python 3 (stdlib) | `python3 examples/disclosures_watch.py --session after_close --limit 5` | Checks `index.json` freshness and filters DART filings by ticker or session |
| `mcp_client_smoke.py` | Python 3 (stdlib) | `python3 examples/mcp_client_smoke.py` | Verifies the remote MCP endpoint (`tools/list` + `get_market_summary`) over JSON or SSE |
| `pandas_quickstart.py` | Python 3 (`pandas`) | `python3 examples/pandas_quickstart.py` | Safe DataFrame loading: `dtype={"code": str}`, `NaN` vs `0` |

## Shared Rules

- Send a descriptive `User-Agent` header (recommended; since 2026-12-31 any User-Agent returns HTTP 200).
- Keep KRX ticker codes as 6-digit strings (e.g., `"005930"`).
- Treat missing/`null` values as `"n/a"`, not `0`.
