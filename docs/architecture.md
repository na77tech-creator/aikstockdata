# AI K-Stock Data Architecture

This document summarizes the high-level runtime architecture and public data contracts for `aikstockdata.com` (`na77tech-creator/aikstockdata`).

```text
  FSC Public Data Portal (KRX)      FSS OpenDART (Disclosures)
               \                              /
                \                            /
                 v                          v
          [ Daily Batch Pipeline (~18:30 KST, prior-day settled close) ]
                 |
                 +--> Static Public JSON Feeds (CORS: *)
                 |      https://aikstockdata.com/data/public/
                 |        - index.json            (coverage, freshness / stale)
                 |        - today.json            (daily snapshot)
                 |        - disclosures.json      (events[], receipt_time, session)
                 |        - disclosures_intraday.json
                 |        - dart_receipt_times.json
                 |        - disclosure_impact.json
                 |        - s/{code}.json         (6-digit string code)
                 |        - s/{code}_history.json ([date, close, volume])
                 |
                 v
          [ Stateless Remote MCP Server (Streamable HTTP) ]
                 https://mcp.aikstockdata.com/mcp
                 (no API key, no signup, JSON-RPC 2.0)
                 |
        +--------+--------+------------------+
        |                 |                  |
        v                 v                  v
   Browser Apps     Python/Node/CLI     MCP Clients
  (CORS fetch)      (any User-Agent)   (Claude, Cursor, etc.)
```

## Key Components

### 1. Daily Static JSON Publishing (~18:30 KST)

- Market prices and OpenDART filings are aggregated once daily after the Korean market close (previous business day's settled close / end-of-day basis, **not** real-time quotes).
- Public JSON files are served under https://aikstockdata.com/data/public/ with `Access-Control-Allow-Origin: *`, allowing direct browser `fetch()` calls without a proxy.
- Automated clients may send a descriptive `User-Agent` header, but it is no longer required: as of 2026-12-31 any `User-Agent` (including Python's default `urllib` UA) returns HTTP `200`. If a `403` ever appears, retry with any `User-Agent`.

### 2. Stateless Remote MCP Endpoint

- Endpoint: https://mcp.aikstockdata.com/mcp
- Transport: Streamable HTTP (stateless JSON-RPC 2.0; no auth token or signup required).
- Registry ID: `com.aikstockdata/mcp` (domain-verified).
- Clients send `tools/list` and read-only `tools/call` requests directly over HTTPS and should handle both `application/json` and SSE (`text/event-stream`) responses.

### 3. DART `receipt_time` & Session Tagging

Each item in `disclosures.json` `events[]` tags OpenDART filings with `receipt_time` (`HH:MM`, KST) and a trading session label:

- `pre_open`: filed before the regular trading session opens.
- `intraday`: filed during regular market hours.
- `after_close`: filed after the regular market close — useful for preventing look-ahead bias when pairing disclosures with same-day close prices.

### 4. `null` vs `0` Contract & Freshness (`stale`)

- Missing quotes or unavailable metrics are serialized as `null` (never silently coerced to `0`). Client code should format `null`/`None` as `"n/a"` while preserving real numeric `0` values.
- `index.json` exposes `coverage` (`universe_n`, `published_n`, `excluded_n`) and freshness/`stale` status so consumers do not have to hardcode volatile stock counts or assume a feed is up to date.

### 5. Licensing Boundary

- Repository code and examples: **MIT License**.
- Public data feeds: **`aiksd-public-1.2`** (non-commercial use with attribution to `aikstockdata.com`; no commercial redistribution).
