# Support

This repository provides open-source examples, schemas, and documentation for **AI K-Stock Data** (https://aikstockdata.com/).

## Before Opening an Issue

1. Check the live feed overview and data license (`aiksd-public-1.2`) at [aikstockdata.com](https://aikstockdata.com/).
2. Review [`docs/troubleshooting.md`](docs/troubleshooting.md) for common fixes:
   - `User-Agent` questions (no longer blocked — any UA returns 200 as of 2026-12-31)
   - Leading zeros stripped from 6-digit KRX tickers (`"005930"` -> `5930`)
   - Distinguishing `null` (`"n/a"`) from real numeric `0`
   - `stale` status during weekends, market holidays, or upstream delays
   - Streamable HTTP (`https://mcp.aikstockdata.com/mcp`) vs legacy SSE MCP client settings

## Where to Report or Ask

- **Missing or incorrect stock/disclosure values**: open an issue using [Data Issue (`.github/ISSUE_TEMPLATE/data-issue.md`)](.github/ISSUE_TEMPLATE/data-issue.md).
- **MCP endpoint or example script bugs**: open an issue using [Bug Report (`.github/ISSUE_TEMPLATE/bug_report.md`)](.github/ISSUE_TEMPLATE/bug_report.md).
- **New public fields, MCP tools, or examples**: open an issue using [Feature Request (`.github/ISSUE_TEMPLATE/feature_request.md`)](.github/ISSUE_TEMPLATE/feature_request.md).
- **Security vulnerabilities**: please follow [`SECURITY.md`](SECURITY.md) rather than posting publicly.

## Scope & License

- This project is maintained on a best-effort, community basis with no paid support tiers.
- Repository code is MIT-licensed; public data feeds follow `aiksd-public-1.2` (non-commercial use with attribution to `aikstockdata.com`).
