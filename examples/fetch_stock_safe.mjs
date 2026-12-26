/**
 * fetch_stock_safe.mjs — defensive fetch for one Korean stock (6-digit code).
 *
 *   node examples/fetch_stock_safe.mjs 005930
 *   node examples/fetch_stock_safe.mjs 005930 --json
 *
 * Node.js 18+ (global fetch). No dependencies, no API key.
 */
import { pathToFileURL } from "node:url";

const BASE = "https://aikstockdata.com/data/public/";
const USER_AGENT = "aikstockdata-node/1.0";
const RETRY_STATUS = new Set([429, 500, 502, 503, 504]);

/**
 * Fetch one stock JSON with retry/backoff.
 * @param {string} code 6-digit KRX ticker code as a string (e.g. "005930").
 */
export async function getKoreanStock(code, { retries = 3, timeoutMs = 10000 } = {}) {
  const ticker = String(code);
  if (!/^\d{6}$/.test(ticker)) {
    throw new Error(`ticker must be a 6-digit string, got ${JSON.stringify(code)}`);
  }

  const url = `${BASE}s/${ticker}.json`;
  let attempt = 0;

  for (;;) {
    let res;
    try {
      res = await fetch(url, {
        headers: { "User-Agent": USER_AGENT, Accept: "application/json" },
        signal: AbortSignal.timeout(timeoutMs),
      });
    } catch (err) {
      if (attempt >= retries) throw err;
      const wait = Math.min(1000 * 2 ** attempt, 8000);
      attempt += 1;
      await new Promise((resolve) => setTimeout(resolve, wait));
      continue;
    }

    if (res.ok) return res.json();

    if (!RETRY_STATUS.has(res.status) || attempt >= retries) {
      throw new Error(`${url} -> HTTP ${res.status}`);
    }

    const wait = Math.min(1000 * 2 ** attempt, 8000);
    attempt += 1;
    await new Promise((resolve) => setTimeout(resolve, wait));
  }
}

/** null means "not provided" — never render it as 0. */
function num(v) {
  return v == null ? "n/a" : Number(v).toLocaleString("en-US");
}

async function main() {
  const args = process.argv.slice(2);
  const asJson = args.includes("--json");
  const code = args.find((a) => !a.startsWith("--")) ?? "005930";

  const stock = await getKoreanStock(code);
  const quote = stock.quote ?? {};

  if (asJson) {
    console.log(JSON.stringify(stock, null, 2));
    return;
  }

  console.log(`${stock.code} ${stock.name_ko ?? stock.name_en ?? ""}`);
  console.log(`close:  ${num(quote.close)}${quote.change_pct == null ? "" : ` (${quote.change_pct > 0 ? "+" : ""}${quote.change_pct}%)`}`);
  console.log(`volume: ${num(quote.volume)}`);
  console.log(`as_of:  ${quote.as_of ?? stock.as_of ?? "n/a"}`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch((err) => {
    console.error(`error: ${err.message}`);
    process.exitCode = 1;
  });
}
