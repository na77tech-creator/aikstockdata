#!/usr/bin/env python3
"""Zero-dependency Streamable HTTP MCP smoke test for aikstockdata."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

MCP_URL = "https://mcp.aikstockdata.com/mcp"
HEADERS = {
    "User-Agent": "aikstockdata-mcp-smoke/1.0",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
}


def parse_mcp_body(raw: str, content_type: str) -> dict:
    if "text/event-stream" in content_type.lower():
        for line in raw.splitlines():
            line = line.strip()
            if line.startswith("data:"):
                payload = line[5:].strip()
                if payload and payload != "[DONE]":
                    return json.loads(payload)
        raise ValueError(f"No JSON data line found in SSE response (len={len(raw)})")
    return json.loads(raw)


def rpc(method: str, params: dict | None = None, req_id: int = 1, timeout: int = 15) -> dict:
    body = {"jsonrpc": "2.0", "id": req_id, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(body).encode("utf-8"),
        headers=HEADERS,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as res:
        ctype = res.headers.get("Content-Type", "")
        raw = res.read().decode("utf-8")
        return parse_mcp_body(raw, ctype)


def main() -> int:
    try:
        listed = rpc("tools/list", req_id=1)
        if "error" in listed:
            print(f"[FAIL] tools/list error: {listed['error']}", file=sys.stderr)
            return 1
        tools = listed.get("result", {}).get("tools", [])
        names = [t.get("name") for t in tools if isinstance(t, dict)]
        print(f"[ok] tools/list count={len(names)} names={names}")

        called = rpc("tools/call", {"name": "get_market_summary", "arguments": {}}, req_id=2)
        if "error" in called:
            print(f"[FAIL] tools/call error: {called['error']}", file=sys.stderr)
            return 1
        content = called.get("result", {}).get("content", [])
        preview = json.dumps(content, ensure_ascii=False)[:240]
        print(f"[ok] tools/call get_market_summary preview={preview}...")
    except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
        print(f"[FAIL] MCP smoke test failed: {exc}", file=sys.stderr)
        return 1

    print("[PASS] Remote MCP endpoint responded cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
