#!/usr/bin/env python3
"""Safe pandas loading example for aikstockdata public JSON endpoints.

Requires: pip install pandas
"""
from __future__ import annotations

import json
import urllib.request

import pandas as pd

BASE = "https://aikstockdata.com/data/public/"
UA = {"User-Agent": "aikstockdata-pandas-quickstart/1.0"}


def fetch_json(path: str, timeout: int = 10):
    req = urllib.request.Request(BASE + path.lstrip("/"), headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as res:
        return json.loads(res.read().decode("utf-8"))


def main() -> None:
    index_data = fetch_json("index.json")
    fresh = index_data.get("freshness")
    fresh_status = fresh.get("status") if isinstance(fresh, dict) else fresh
    print("coverage:", index_data.get("coverage"), "stale:", index_data.get("stale"), "freshness:", fresh_status)

    # 1) 일별 종가 시계열 -> DataFrame (결측값은 NaN으로 유지, 0으로 채우지 않음)
    hist = fetch_json("s/005930_history.json")
    cols = hist.get("columns") or ["date", "close", "volume", "open", "high", "low"]
    rows = hist.get("rows") or []
    if rows:
        df = pd.DataFrame(rows, columns=cols)
        df["code"] = str(hist.get("code", "005930"))  # 반드시 문자열 유지
        df["date"] = pd.to_datetime(df["date"].astype(str), format="%Y%m%d", errors="coerce")
        print(df.tail(5).to_string(index=False))
        print("missing close count (kept as NaN):", int(df["close"].isna().sum()))
        print("count:", hist.get("count"), "period:", hist.get("period"))
    else:
        print("history keys:", list(hist.keys()), "count:", hist.get("count"))

    # 2) CSV 직접 읽을 때는 반드시 dtype={"code": str} 지정
    # df_csv = pd.read_csv(url, dtype={"code": str}, storage_options={"User-Agent": UA["User-Agent"]})


if __name__ == "__main__":
    main()
