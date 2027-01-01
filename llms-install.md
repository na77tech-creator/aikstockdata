# Installing the aikstockdata MCP server (for AI agents & Cline)

aikstockdata is a **hosted remote MCP server** using the **Streamable HTTP** transport.
There is nothing to clone, build, or run locally, and no API key, sign-up, or OAuth is required.

## Server details

- Name: `aikstockdata` (official MCP Registry: `com.aikstockdata/mcp`)
- URL: `https://mcp.aikstockdata.com/mcp`
- Transport: Streamable HTTP
- Authentication: none
- Tools: 12

## Step 1: Add the server to Cline

Edit `cline_mcp_settings.json` — in the IDE extension: MCP Servers icon → Configure tab →
**Configure MCP Servers**; Cline CLI: `~/.cline/data/settings/cline_mcp_settings.json` — and add:

```json
{
  "mcpServers": {
    "aikstockdata": {
      "type": "streamableHttp",
      "url": "https://mcp.aikstockdata.com/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Or in the Cline UI: **MCP Servers → Remote Servers** tab → Server Name `aikstockdata`,
Server URL `https://mcp.aikstockdata.com/mcp`, Transport Type **Streamable HTTP** → **Add Server**.

Or with the Cline CLI:

```bash
cline mcp add aikstockdata https://mcp.aikstockdata.com/mcp --transport http --yes
```

Keep `"type": "streamableHttp"` (camelCase). If `type` is omitted, Cline falls back to the legacy
SSE transport, which this server does not offer.

## Step 2: Verify the installation

1. Confirm the server connects and lists these 12 tools:
   `get_today`, `search_stock`, `get_stock`, `get_rankings`, `get_market_summary`,
   `get_data_urls`, `get_earnings`, `get_history`, `get_disclosure_impact`,
   `get_earnings_calendar`, `get_disclosures`, `list_stocks`.
2. Run one read-only check — for example ask "오늘 한국 시장 어땠어?" or call `get_today`.

## Notes

- Data: KOSPI / KOSDAQ / KONEX previous business day's settled closing prices, DART disclosures with receipt times,
  earnings — free. Sources: Financial Services Commission public data portal and DART.
- License: `aiksd-public-1.2` — non-commercial use with attribution; commercial redistribution is
  not permitted. https://aikstockdata.com/licenses/aiksd-public-1.2.txt
- Informational only; no trading advice.
- Website: https://aikstockdata.com · Docs: https://github.com/na77tech-creator/aikstockdata ·
  Contact: na77tech@gmail.com
