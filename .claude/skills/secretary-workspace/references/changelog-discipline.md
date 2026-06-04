# Changelog discipline

`notes/changelog.md` is the audit trail. Every change Claude makes to the real
system or an external service goes here. It is what makes the workspace
reversible: if something breaks, the rollback step is already written down.

## Rules
- **Newest first.** New entries go at the top, under a date heading.
- **One entry per change.** Don't merge unrelated changes into one entry.
- **Three required parts:** what · why · rollback.
  - **What** — the exact change (commands, files, values touched).
  - **Why** — the reason / symptom that motivated it.
  - **Rollback** — the precise step to undo it (a backup path, an inverse
    command, a config value to restore).
- **Verified** — when you confirmed the change worked, say how (the check you
  re-ran, the output you saw). Optional but strongly preferred.
- **Trade-off / Note** — anything the future reader needs to know (a behavior
  given up, a follow-up still pending).

## Format
```markdown
## YYYY-MM-DD

### Short title — the headline change
- **What:** ...
- **Why:** ...
- **Trade-off:** ... (optional)
- **Verified:** ... (how you confirmed it)
- **Rollback:** ... (the exact undo step)
```

## Example
```markdown
## 2026-06-04

### `~/.config/foo/config.toml` — raised cache size 64 → 256 MB
- **What:** Set `cache.max_mb = 256` (was 64). Backed up the original to
  `backups/2026-06-04/config.toml.bak`.
- **Why:** App was thrashing its cache on large inputs; logs showed repeated
  evictions within one run.
- **Verified:** Re-ran the heavy job — no eviction warnings, runtime 4.2s → 1.8s.
- **Rollback:** `cp backups/2026-06-04/config.toml.bak ~/.config/foo/config.toml`
  and restart the app.
```

## What does NOT belong here
- Routine read-only diagnostics (running the snapshot, reading logs).
- Pure Q&A or research that changed nothing on the system.
- Anything still un-applied — log it when it's actually done, not when planned.
