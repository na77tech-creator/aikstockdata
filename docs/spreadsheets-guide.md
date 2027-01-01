# Spreadsheet Integration Guide (Google Sheets & Excel) / 스프레드시트 연동 가이드

AI K-Stock Data (https://aikstockdata.com) publishes keyless public **JSON** feeds (refreshed daily around 18:30 KST / 일 1회 18:30 KST 갱신, 전일 확정 종가·공시 기준).

## 1. Excel Power Query (추천 / Recommended)

1. Open Excel -> **Data (데이터)** -> **Get Data (데이터 가져오기)** -> **From Other Sources** -> **From Web (웹에서)**.
2. Paste one of the public JSON URLs:
   - https://aikstockdata.com/data/public/index.json
   - https://aikstockdata.com/data/public/today.json
   - https://aikstockdata.com/data/public/disclosures.json
   - https://aikstockdata.com/data/public/s/005930.json
3. In Power Query Editor, convert the record/list to a table and expand the fields you need.
4. **Preserve 6-digit KRX tickers as Text**: change the ticker column type to **Text** (`텍스트`), not Whole Number, so leading zeros (e.g. `"005930"`) are never stripped to `5930`.
5. Click **Close & Load (닫기 및 로드)**.

### Alternative: One-click CSV export for Excel (한글 깨짐 방지 UTF-8-BOM)

If you prefer a flat CSV file instead of Power Query:

```bash
python3 examples/export_disclosures_csv.py --out disclosures_today.csv
python3 examples/export_disclosures_csv.py --session after_close --out disclosures_after_close.csv
```

The output uses `utf-8-sig` (UTF-8 with BOM), so Korean text opens cleanly in Excel. Missing values are written as `n/a` while real numeric `0` values stay `0`.

## 2. Google Sheets

- **`IMPORTDATA(url)` note**: Google Sheets' built-in `IMPORTDATA` parses **CSV/TSV** only — it does **not** directly parse JSON endpoints like `today.json` or `disclosures.json`.
- **Recommended workflow**:
  1. **CSV import (no code)**: generate a CSV via `examples/export_disclosures_csv.py`, then in Google Sheets choose **File -> Import -> Upload**, and set ticker columns to **Plain text (`일반 텍스트`)** before editing.
  2. **Apps Script (automated JSON fetch)**: open **Extensions -> Apps Script** and use `UrlFetchApp.fetch("https://aikstockdata.com/data/public/index.json")` with `JSON.parse(...)` to write rows into a sheet. Always prefix or format 6-digit KRX codes as text (e.g. `setNumberFormat("@")`).

## 3. Data Notice & Attribution / 데이터 이용 안내

- Data refreshes once daily (typically ~18:30 KST, previous business day's settled close basis — not real-time quotes / 실시간 시세 아님).
- Always check `index.json` freshness/`stale` status before relying on a sheet for reporting.
- Client code is MIT-licensed; public data follows `aiksd-public-1.2` (non-commercial use with attribution to `aikstockdata.com`; no commercial redistribution).
- 출처 표기: `Data: aikstockdata.com (FSC Public Data Portal · FSS OpenDART, non-commercial use)`
