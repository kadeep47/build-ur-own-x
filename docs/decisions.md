# Decisions

Append-only, newest first. Features added, changed, rejected or removed, pivots and design choices. Read this before proposing a feature. To reverse a decision, add a new entry; don't edit the old one.

## 2026-12-29: Scope of codebase cleanup and deferred renames
- **Status:** changed
- **Context:** Cleanup pass on PR #10 (`chore/2026-12-28_main/codebase-cleanup-tech-debt`), prompt log [`docs/prompts/2026-12-29_codebase-cleanup-tech-debt.md`](prompts/2026-12-29_codebase-cleanup-tech-debt.md).
- **Options considered:**
  1. Broad refactor (rename `programing_lang/` → `programming_lang/`, rewrite `shell_emulator.py` to add `$?` and `shlex` quoting, regenerate all 5 PNG charts).
  2. Focused cleanup (fix dead code/bugs, align docs with actual behavior, add `.gitignore`, `requirements.txt`, minimal stdlib tests, and tracking files; keep existing directory names and tracked PNGs untouched).
- **Decision:** Option 2.
- **Why:** Keeps PR #10 small, low-risk, and strictly faithful to cleanup rather than adding unrequested features or breaking existing folder links. Generated PNGs are not regenerated because `pandas`/`matplotlib`/`numpy` are not installed in the local system Python environment.
- **Revisit when:** Next feature pass on `shell/` (implement `$?`, `sys.stdout.flush()`, quoting) or when `learning_progress.csv` is updated in an environment with `requirements.txt` installed. Also revisit renaming `programing_lang/` if links are updated at the same time.
