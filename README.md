# Secretary Workspace

A **template for using Claude Code as a personal secretary** — a safe, auditable
assistant that answers questions, runs your recurring tasks, writes small utility
scripts, and keeps an honest record of every change it makes.

This is *just the harness*: the guardrails, the changelog discipline, the script
conventions, and a read-only diagnostics tool. It ships with no vendor APIs and
no machine-specific config — you layer your own on top.

## Why

Out of the box, an AI assistant will happily change your system or your remote
data without leaving a trail. This template fixes that with three habits baked in:

1. **Ask before changing anything real.** System or external-service writes
   require explicit approval, with the command, its effect, and the rollback
   shown first. Read-only diagnostics run freely.
2. **Write down what changed.** Every change lands in `notes/changelog.md` as
   *what · why · rollback*, so it's always reversible.
3. **Keep tooling tidy.** Reusable scripts live in `scripts/`; read-only
   inspectors in `diagnostics/`; backups and logs are git-ignored.

## What's inside

```
secretary-workspace/
├── CLAUDE.md                  # always-on guardrails + router (loaded every session)
├── .claude/skills/secretary-workspace/
│   ├── SKILL.md               # the operating procedure (loaded on demand)
│   └── references/            # changelog / script / memory conventions
├── scripts/                   # your reusable utilities (scripts/lib/ = shared)
├── diagnostics/
│   └── system-snapshot.py     # read-only OS/service/log/network snapshot
├── notes/changelog.md         # the audit trail (seeded, empty)
├── backups/                   # pre-change backups (git-ignored)
└── logs/                      # diagnostic output (git-ignored)
```

`CLAUDE.md` carries the always-on rules; the **`secretary-workspace`** skill
carries the depth and loads only when relevant — so a plain question stays cheap.

## Use it

This is a **GitHub template repository**. Click **"Use this template"** (or fork),
then:

1. Clone your copy and open it with Claude Code.
2. Tailor `CLAUDE.md` to your context (what you'll mostly ask for, any extra
   guardrails). Leave the always-on guardrail section intact.
3. Start asking. Add scripts to `scripts/` as the assistant builds them; watch
   `notes/changelog.md` fill in as real changes get made.

Try it immediately:

```bash
python3 diagnostics/system-snapshot.py
```

## Customizing

- **Add domain knowledge** (your IDs, conventions, tools) via Claude Code's
  per-project memory — see `references/memory-conventions.md`. Don't hardcode
  durable facts into `CLAUDE.md`.
- **Add personas** by extending the router in `CLAUDE.md` and pointing each to its
  own skill. This template ships the secretary/assistant persona only.

## Requirements

- [Claude Code](https://docs.claude.com/en/docs/claude-code)
- Python 3.9+ for the diagnostics script (standard library only)
