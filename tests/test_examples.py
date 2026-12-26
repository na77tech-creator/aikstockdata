#!/usr/bin/env python3
"""Offline unit tests for helper functions in examples/ and scripts/.

Stdlib only, zero network calls. Missing modules or helpers are skipped gracefully.
"""

from __future__ import annotations

import importlib.util
import sys
import types
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def load_module(rel_path: str, module_name: str) -> types.ModuleType | None:
    path = REPO_ROOT / rel_path
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


def get_helper(rel_path: str, module_name: str, attr: str):
    mod = load_module(rel_path, module_name)
    if mod is None or not hasattr(mod, attr):
        return None
    return getattr(mod, attr)


class TestExportDisclosuresCsvHelpers(unittest.TestCase):
    def test_fmt_cell_null_vs_zero(self) -> None:
        fmt_cell = get_helper(
            "examples/export_disclosures_csv.py",
            "aiksd_export_disclosures_csv",
            "fmt_cell",
        )
        if fmt_cell is None:
            self.skipTest("export_disclosures_csv.fmt_cell not available")

        self.assertEqual(fmt_cell(None), "n/a")
        self.assertEqual(fmt_cell(""), "n/a")
        # Real numeric zero must be preserved, never turned into "n/a".
        self.assertEqual(fmt_cell(0), "0")
        self.assertEqual(fmt_cell(0.0), "0.0")
        self.assertEqual(fmt_cell(12345), "12345")
        self.assertEqual(fmt_cell("삼성전자"), "삼성전자")
        self.assertEqual(fmt_cell({"k": "가"}), '{"k": "가"}')

    def test_normalize_ticker_preserves_leading_zeros(self) -> None:
        normalize_ticker = get_helper(
            "examples/export_disclosures_csv.py",
            "aiksd_export_disclosures_csv_norm",
            "normalize_ticker",
        )
        if normalize_ticker is None:
            self.skipTest("export_disclosures_csv.normalize_ticker not available")

        ev_int = {"code": 5930}
        normalize_ticker(ev_int)
        self.assertEqual(ev_int["code"], "005930")

        ev_str = {"stock_code": "660"}
        normalize_ticker(ev_str)
        self.assertEqual(ev_str["stock_code"], "000660")

        ev_padded = {"ticker": "005930"}
        normalize_ticker(ev_padded)
        self.assertEqual(ev_padded["ticker"], "005930")

        # Booleans must not be coerced into "000001".
        ev_bool = {"code": True}
        normalize_ticker(ev_bool)
        self.assertIs(ev_bool["code"], True)


class TestDownloadSnapshotHelpers(unittest.TestCase):
    def test_parse_tickers(self) -> None:
        parse_tickers = get_helper(
            "examples/download_snapshot.py",
            "aiksd_download_snapshot",
            "parse_tickers",
        )
        if parse_tickers is None:
            self.skipTest("download_snapshot.parse_tickers not available")

        self.assertEqual(parse_tickers(None), [])
        self.assertEqual(parse_tickers(""), [])
        self.assertEqual(parse_tickers("005930, 000660, 005930"), ["005930", "000660"])

        with self.assertRaises(ValueError):
            parse_tickers("5930")
        with self.assertRaises(ValueError):
            parse_tickers("ABC123")


class TestMcpClientSmokeHelpers(unittest.TestCase):
    def test_parse_mcp_body_json_and_sse(self) -> None:
        parse_mcp_body = get_helper(
            "examples/mcp_client_smoke.py",
            "aiksd_mcp_client_smoke",
            "parse_mcp_body",
        )
        if parse_mcp_body is None:
            self.skipTest("mcp_client_smoke.parse_mcp_body not available")

        json_raw = '{"jsonrpc":"2.0","id":1,"result":{"tools":[]}}'
        sse_raw = 'event: message\ndata: {"jsonrpc":"2.0","id":1,"result":{"tools":[]}}\n\n'

        # parse_mcp_body in examples/mcp_client_smoke.py takes (raw, content_type).
        # Pass content_type when the helper accepts it; otherwise call with the payload alone.
        def call_parser(payload: str, content_type: str = ""):
            for attempt in (
                lambda: parse_mcp_body(payload, content_type),
                lambda: parse_mcp_body(payload),
                lambda: parse_mcp_body(payload.encode("utf-8")),
            ):
                try:
                    return attempt()
                except TypeError:
                    continue
            raise AssertionError("parse_mcp_body could not be called with the test payload")

        parsed_json = call_parser(json_raw, "application/json")
        self.assertEqual(parsed_json["result"]["tools"], [])

        parsed_sse = call_parser(sse_raw, "text/event-stream")
        self.assertEqual(parsed_sse["result"]["tools"], [])


class TestValidatePublicDataHelpers(unittest.TestCase):
    def test_is_num_or_none_rejects_booleans(self) -> None:
        is_num_or_none = get_helper(
            "scripts/validate_public_data.py",
            "aiksd_validate_public_data",
            "is_num_or_none",
        )
        if is_num_or_none is None:
            self.skipTest("validate_public_data.is_num_or_none not available")

        self.assertTrue(is_num_or_none(None))
        self.assertTrue(is_num_or_none(0))
        self.assertTrue(is_num_or_none(42))
        self.assertTrue(is_num_or_none(3.14))
        self.assertFalse(is_num_or_none(True))
        self.assertFalse(is_num_or_none(False))
        self.assertFalse(is_num_or_none("0"))
        self.assertFalse(is_num_or_none({}))


if __name__ == "__main__":
    unittest.main()
