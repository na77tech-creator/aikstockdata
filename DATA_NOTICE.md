# Data Notice

How the code and the published data of **AI K-Stock Data (aikstockdata)** may be used.

## Code License

The code, schemas, and scripts in this repository are licensed under the **MIT License** (see `LICENSE`).

## Published Data Terms (`aiksd-public-1.2`)

Data published under `https://aikstockdata.com/data/public/` is provided under **`aiksd-public-1.2`**:

- **Free for non-commercial use with attribution** to `aikstockdata.com`.
- **Commercial redistribution is not permitted.**
- **Official canonical source & no unauthorized mirroring:** The sole official source of this published dataset is `https://aikstockdata.com/`. Do not republish, mirror, or rehost bulk copies of the site or `/data/public/` snapshots under another domain as an official or live copy; link back to `aikstockdata.com` instead.

Full terms: https://aikstockdata.com/licenses/aiksd-public-1.2.txt

## Primary Sources

- **Korea FSC Public Data Portal (금융위원회 공공데이터포털)** — daily closing prices and indices. The source data carries **KOGL Type 1 (공공누리 제1유형: 출처표시)**, and the source provider's guidance also applies.
- **FSS OpenDART (금융감독원 전자공시시스템)** — corporate disclosures and periodic filings, subject to the DART terms of use. The `HH:MM` receipt times and the `pre_open` / `intraday` / `after_close` session tags are collected separately by us and are not provided by the public API.

## Freshness & Missing Values

- Published once per trading day around **18:30 KST**. This is **not real-time** data: prices are the previous business day's settled close (전일 확정 종가).
- Missing values are explicitly **`null`** and never coerced to `0`. A real `0` (for example, no trade that day) stays `0`.
- Check [index.json](https://aikstockdata.com/data/public/index.json) for `coverage` and `freshness` (`status`, `delayed_after`, `stale_after`) before relying on a snapshot.

## Disclaimer

This is informational open data only and **not investment advice**. Where a summary and the original filing differ, the original DART filing takes precedence.
