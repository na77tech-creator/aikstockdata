# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Version tags are intentionally omitted until formal releases are tagged.

## [Unreleased]

### Added
- Frontend CORS embed demo (`examples/browser_widget.html`) with `null` -> `"n/a"` formatting (preserving real `0`) and `stale` badge display.
- GitHub citation metadata (`CITATION.cff`, CFF 1.2.0) enabling the built-in "Cite this repository" panel.
- Cross-editor formatting defaults (`.editorconfig`) and repository task shortcuts (`Makefile`).
- Previously added developer-experience, validation, smoke-test, and governance files (`examples/`, `scripts/`, `docs/`, `.github/`).

## [2026-12-22] — Commit `dbbbc87`

### Fixed
- `examples/quickstart.py`: prevented `TypeError` crash when a stock entry has no quote (`close` or `volume` is `null`).
