# Changelog

Newest first. Headings: Added, Changed, Fixed, Hotfix, Removed. Rejected ideas go in `docs/decisions.md`.

## 2026-12-29
### Added
- `.gitignore` covering Python bytecode/venvs, `.env` files, and OS/editor noise.
- `requirements.txt` listing optional dependencies (`pandas`, `matplotlib`, `numpy`) for `analyze_and_plot.py`.
- Stdlib `unittest` suite in `tests/test_shell_emulator.py` covering `find_in_path` (including ignoring empty `PATH` segments).
- Tracking files: `CLAUDE.md`, `GEMINI.md`, `CHANGELOG.md`, `docs/decisions.md`, `docs/prompts/README.md`, and the prompt log for this cleanup pass.

### Changed
- `analyze_and_plot.py`: removed unused `datetime` import and unused `topic` variable; precomputed per-topic planned/actual days outside the daily loop; extracted `_save_and_close` helper calling `plt.close()` to avoid figure memory leaks; added `output_dir` / `show` parameters and `argparse` CLI flags (`--output-dir`, `--show`, defaulting to non-blocking save).
- `shell/shell_emulator.py`: changed routine startup/command/exit log calls from `logging.warning` to `logging.info`; narrowed external-command exception handler from `Exception` to `(OSError, subprocess.SubprocessError)`.
- `README.md`: removed excess blank lines and added repository contents and usage commands.
- `shell/readme.md`: fixed directory/command (`cd build-ur-own-x/shell`, `python3 shell_emulator.py`) and aligned feature list with actual code (moved unimplemented `$?`, `sys.stdout.flush()`, and `$PATH` expansion to Next Steps).
- `books/readme.md`: stripped Amazon tracking query parameters down to canonical `/dp/<ASIN>` links and formatted as a Markdown list.

### Fixed
- `analyze_and_plot.py`: date range now spans both planned and actual start/end dates (`min`/`max`) instead of only planned dates, preventing topics that finish late (e.g. `Microservices` on `2025-10-05` vs planned end `2025-09-21`) from being truncated from the progress chart and heatmap.
- `shell/shell_emulator.py`: `find_in_path` now skips empty `PATH` segments instead of resolving them against the current working directory.
