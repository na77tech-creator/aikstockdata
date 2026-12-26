# Security Policy

## Scope

AI K-Stock Data (`aikstockdata`) is a **read-only** public market-data service plus a stateless,
unauthenticated remote MCP server at `https://mcp.aikstockdata.com/mcp`.

- No user accounts, no API keys, no payment credentials are collected or stored.
- The public JSON datasets (`https://aikstockdata.com/data/public/`) are static files.
- Issues in scope: exposed secrets, injection or denial-of-service in the MCP endpoint or
  the publishing pipeline, and vulnerabilities in the code in this repository.

## Reporting a Vulnerability

Please use **GitHub Private Vulnerability Reporting** on this repository
(`Security` → `Report a vulnerability`), or contact the operator through
https://aikstockdata.com/.

We aim to acknowledge reports within **2 business days**.

Please do not open a public issue for security problems. Include the affected endpoint or
file, reproduction steps, and the potential impact.
