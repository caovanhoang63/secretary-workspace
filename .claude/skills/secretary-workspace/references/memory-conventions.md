# Memory conventions

Durable facts that should survive across sessions — stable IDs, naming
conventions, preferences, ongoing project context — belong in Claude Code's
per-project memory, not in `CLAUDE.md` or a script. Claude Code creates and
manages the memory directory automatically; these are the conventions for what to
put there and how.

## One fact per file
Each memory is a single file holding one fact, with frontmatter:

```markdown
---
name: <short-kebab-case-slug>
description: <one-line summary — used to decide relevance during recall>
metadata:
  type: user | feedback | project | reference
---

<the fact. For feedback/project, follow with **Why:** and **How to apply:** lines.
Link related memories with [[their-name]].>
```

## The `type` field
- **user** — who the user is (role, expertise, preferences).
- **feedback** — guidance on how Claude should work (corrections, confirmed
  approaches). Include the *why*.
- **project** — ongoing work, goals, or constraints not derivable from the code or
  git history. Convert relative dates to absolute.
- **reference** — pointers to external resources (URLs, dashboards, tickets).

## The index
Keep a one-line pointer per memory in the memory directory's `MEMORY.md` index
(`- [Title](file.md) — hook`). The index is loaded each session; the full files
are read on demand. Never put fact content in the index.

## Discipline
- **Don't duplicate the repo.** If code, git history, or `CLAUDE.md` already
  records it, don't memorize it. Memorize what was *non-obvious*.
- **Update, don't duplicate.** Before saving, check for a file that already covers
  it and edit that instead.
- **Prune what's wrong.** Delete memories that turn out to be stale or incorrect.
- **Verify before trusting.** A memory reflects what was true when written; if it
  names a file/flag/value, confirm it still exists before acting on it.
- **Link liberally** with `[[name]]` to connect related facts.
