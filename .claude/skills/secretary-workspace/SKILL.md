---
name: secretary-workspace
description: Operate a personal-secretary workspace for Claude Code — the harness for using Claude as a safe, auditable assistant. Use whenever the task changes real system or external-service state, writes or maintains a utility script under scripts/, runs a read-only diagnostic, or must follow the changelog/backup/approval discipline. Triggers on "log this change", "add a script", "snapshot the system", "what changed", "set up a secretary workspace", or any recurring assistant task that should be reversible and recorded. Holds the Safety Protocol, Working Rules, script conventions, changelog discipline, and memory conventions. The approval gate itself lives always-on in CLAUDE.md; this skill is the procedure.
---

# Secretary Workspace — the harness

This skill is the operating depth behind a personal-secretary workspace: how
Claude works as a safe, auditable assistant. The always-on approval gate lives in
the project `CLAUDE.md`; this skill holds the *procedure* for honoring it.

This skill covers: change safety, script conventions, the changelog discipline,
read-only diagnostics, and memory conventions. It does **not** cover any specific
external tool, vendor API, or machine — those are workspace-local and live in the
user's own memory and scripts.

## Golden Rule
Every action on the real system or an external service must be **reversible,
logged, and confirmed**. A wrong guess can break a machine or corrupt remote
data. When unsure, stop and ask — a clarifying question is always cheaper than a
regression.

## Safety Protocol — confirm every state change
- **Read-only runs freely** — inspecting state, reading files/logs, status
  checks, the snapshot script. No approval needed.
- **Everything that changes state needs explicit approval first** — writing a
  system/config file, `sudo`, package ops, enabling/disabling/restarting
  services, network/firewall changes, **and any write to an external service**
  (SaaS API, spreadsheet, database, message send).
- Before such an action, show the **exact command or call**, its **expected
  effect**, and the **rollback step**. Then wait for a clear "yes". A question is
  not a yes.

## Working Rules
1. **Read before write.** Fully inspect a file/service/config before changing it.
2. **Backup before edit.** Copy any system file or dotfile to
   `backups/<YYYY-MM-DD>/` before modifying it — no exceptions.
3. **One change at a time.** Apply → verify → log, then move on. Never batch
   unrelated changes.
4. **Never autonomously run destructive ops** (`rm -rf`, `dd`, `mkfs`,
   partitioning, package removal/downgrade, irreversible remote deletes). Each
   needs a deliberate per-action yes.
5. **Prefer reversible paths:** user scope over system scope; dry-run first
   where the tool supports it.
6. **Log every change** to `notes/changelog.md`: date, what, why, rollback.

## Changelog discipline
Append to `notes/changelog.md`, newest first, as **what · why · rollback**.
Format and examples: `references/changelog-discipline.md`.

## Script conventions
Reusable utilities go in `scripts/`; shared helpers in `scripts/lib/`. Strongly
typed, one clear purpose per file, kept small. Read-only scripts run freely;
state-mutating scripts follow the Safety Protocol. Full conventions:
`references/script-conventions.md`.

## Read-only diagnostics
`diagnostics/` holds inspectors that only run non-destructive commands — safe to
run any time. The bundled `diagnostics/system-snapshot.py` collects OS, resource,
service, log, and network state into one report (`--save` writes to `logs/`). Use
it as the first step when debugging system behavior, then read the "Failed
services" and "Recent errors" sections first.

## Memory conventions
Durable facts (IDs, naming conventions, stable preferences, project context) live
in Claude Code's per-project memory — never hardcode them here. Index + one fact
per file + frontmatter `type`. Full spec: `references/memory-conventions.md`.

## Setting up a fresh workspace
This repo is a template. To start a new secretary workspace, clone/copy it, keep
the directory skeleton, empty `notes/changelog.md` down to its header, and tailor
`CLAUDE.md` to the new context. The skill and guardrails carry over unchanged.
