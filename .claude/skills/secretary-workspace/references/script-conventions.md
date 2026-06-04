# Script conventions

The `scripts/` directory holds the workspace's reusable utilities — the small
tools Claude writes once and reruns. `scripts/lib/` holds shared helpers imported
by more than one script.

## Conventions
- **Self-contained and dependency-light.** Prefer the language's standard library
  so a tool still runs on a half-broken machine with no network. Add a dependency
  only when it earns its place, and record it.
- **One clear purpose per file.** A script does one job; its name says what.
- **Descriptive names following the language's convention** — `snake_case.py` for
  Python, `kebab-case.sh` for shell. The name should tell an LLM what the file
  does without opening it.
- **Strongly typed and small.** Annotate types; keep files focused (aim well under
  ~200 lines). Split shared logic into `scripts/lib/`.
- **Docstring / header up top** stating what it does, that it is read-only or
  state-mutating, and how to run it.
- **Safe by default.** Read-only diagnostic scripts may run freely. Any script
  that mutates system or external state follows the Safety Protocol: show the
  effect and rollback, get a yes before it runs.
- **Resolve paths from the workspace root**, not the current directory, so a
  script works no matter where it's invoked from. Pattern (Python):
  `WORKSPACE_ROOT = Path(__file__).resolve().parent.parent`.

## Header template (Python)
```python
#!/usr/bin/env python3
"""One-line purpose.

Read-only: runs only non-destructive commands. Safe to run any time.
(or) Mutating: changes <X>; follows the Safety Protocol — confirm before running.

Usage:
    python3 scripts/<name>.py [args]
"""
```

## Where things go
- `scripts/` — utilities you invoke directly.
- `scripts/lib/` — shared helpers imported by scripts (not run directly).
- `diagnostics/` — read-only inspectors, separated so they're obviously safe.
