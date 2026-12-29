# TODO

## Basic information

This file tracks what this project still needs: features to build and
implementation work to do. Every entry, in either section, must say:

- **Why** — why this is needed at all.
- **When** — when it is needed (the trigger, milestone or date that makes it due).
- **Timeline** — the expected timeline to do it once it is due.

Add new entries under the right section, keep the checkboxes honest, and move
finished entries to the bottom with the date they were done. Record the work in
the commits and in `CHANGELOG.md` where this repo has one.

## Features

Feature work: new capabilities this project should gain. One entry per feature.

<!--
### <Feature name>

- [ ] <What to build, in one or two lines.>
  - **Why:** <why this feature is needed>
  - **When:** <when it is needed — trigger, milestone or date>
  - **Timeline:** <expected timeline once due>
-->

_No feature entries yet._

## Implementation

Implementation work: building, fixing, cleaning up and improving what exists.
One entry per piece of work, each with why, when and timeline as above.

_No active implementation entries._

## Done

- [x] **Codebase cleanup, tech-debt removal and optimisation** (done 2026-12-29) —
  cleaned up this codebase end to end: removed dead code (`datetime` import,
  unused `topic` variable in `analyze_and_plot.py`), fixed date-range truncation
  and non-blocking figure saving in `analyze_and_plot.py`, fixed `find_in_path`
  empty `PATH` segment handling and log levels/exception narrowing in
  `shell/shell_emulator.py`, added `.gitignore`, `requirements.txt`, and stdlib
  tests (`tests/test_shell_emulator.py`), aligned `README.md`, `shell/readme.md`,
  and `books/readme.md`, and added tracking files (`CLAUDE.md`, `GEMINI.md`,
  `CHANGELOG.md`, `docs/decisions.md`, `docs/prompts/`). Verified with
  `python3 -m unittest discover -s tests -v` (4/4 pass), `py_compile`, and
  `check-tracking.sh origin/main`. Note: runtime chart regeneration via
  `analyze_and_plot.py` was not run because `pandas`/`matplotlib`/`numpy` are
  not installed in the local system Python.
  - **Why:** every idea here has gone through multiple iterations and changes
    without a dedicated cleanup pass, so debt and misalignment accumulate.
  - **When:** before the next feature iteration on this repo, or whenever an
    agent next picks this repo up — whichever comes first.
  - **Timeline:** one focused pass; small repos in a single sitting, larger
    ones split into reviewed commits on the same branch.
