#!/usr/bin/env bash
set -euo pipefail

BASE="https://aikstockdata.com/data/public"
MCP="https://mcp.aikstockdata.com/mcp"
UA="aikstockdata-curl-recipes/1.0"

# jq가 없으면 python3 -m json.tool로 출력할 수 있도록 fallback 제공
pretty() {
  if command -v jq >/dev/null 2>&1; then
    jq "$1"
  else
    echo "[note] jq not installed; falling back to raw JSON via python3 -m json.tool" >&2
    python3 -m json.tool
  fi
}

echo "=== 1) index.json (커버리지 & 최상위 키) ==="
curl -sS -A "$UA" "$BASE/index.json" | pretty '{keys: keys, coverage: .coverage, freshness: (.freshness // .status // .stale // null)}'

echo "=== 2) today.json (오늘 시장 요약) ==="
curl -sS -A "$UA" "$BASE/today.json" | pretty '.'

echo "=== 3) disclosures.json (장 마감 후 after_close 공시 샘플 5건) ==="
curl -sS -A "$UA" "$BASE/disclosures.json" | pretty '[.events[]? | select(.session == "after_close")][:5]'

echo "=== 4) s/005930.json (삼성전자 확정 종가·거래량) ==="
curl -sS -A "$UA" "$BASE/s/005930.json" | pretty '{code, close: (.quote.close // .close), volume: (.quote.volume // .volume), as_of: (.quote.as_of // .as_of // .date // null)}'

echo "=== 5) MCP tools/list (원격 12개 도구 확인) ==="
curl -sS -A "$UA" -X POST \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' \
  "$MCP" | pretty '.'
