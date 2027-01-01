# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Version tags are intentionally omitted until formal releases are tagged.

## [Unreleased]

### Changed
- Docs/config aligned with the live site as of 2027-01-01: data terms `aiksd-public-1.2` (source licence KOGL Type 1 — attribution), prior-day settled close wording instead of `T+1`, User-Agent no longer required (any UA returns 200 since 2026-12-31), operator `SB Co., Ltd. (주식회사 에스비)`, and refreshed live coverage/file counts (2,780 listed · 2,774 quoted; 2,854 stock JSON files; 15 of 36 files ≥150 KB).

### Added
- Frontend CORS embed demo (`examples/browser_widget.html`) with `null` -> `"n/a"` formatting (preserving real `0`) and `stale` badge display.
- GitHub citation metadata (`CITATION.cff`, CFF 1.2.0) enabling the built-in "Cite this repository" panel.
- Cross-editor formatting defaults (`.editorconfig`) and repository task shortcuts (`Makefile`).
- Previously added developer-experience, validation, smoke-test, and governance files (`examples/`, `scripts/`, `docs/`, `.github/`).

## [2026-12-22] — Commit `dbbbc87`

### Fixed
- `examples/quickstart.py`: prevented `TypeError` crash when a stock entry has no quote (`close` or `volume` is `null`).
