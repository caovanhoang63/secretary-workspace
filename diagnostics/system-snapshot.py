#!/usr/bin/env python3
"""Read-only system snapshot for debugging a Linux machine.

Runs only non-destructive commands (no writes, no sudo). Safe to run any time.
Collects OS, resource, service, log, and network state into one report. Commands
that aren't installed (e.g. a compositor-specific tool on a server) are skipped
gracefully, so the same script works across desktops and servers.

Usage:
    python3 diagnostics/system-snapshot.py            print report to stdout
    python3 diagnostics/system-snapshot.py --save     also write to logs/
"""

import argparse
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = WORKSPACE_ROOT / "logs"
COMMAND_TIMEOUT_SECONDS = 15

# A check: section title, list of read-only commands, max lines to keep.
# max_lines <= 0 keeps the full output.
Check = tuple[str, list[list[str]], int]

CHECKS: list[Check] = [
    ("Host & uptime", [["hostnamectl"], ["uptime"]], 0),
    ("OS & kernel", [["uname", "-a"]], 0),
    ("Memory", [["free", "-h"]], 0),
    ("Disk usage", [["df", "-hT", "-x", "tmpfs", "-x", "devtmpfs"]], 0),
    ("Top memory consumers",
     [["ps", "-eo", "pid,comm,pmem,pcpu", "--sort=-pmem"]], 11),
    ("Failed services (system)",
     [["systemctl", "--failed", "--no-pager", "--no-legend"]], 0),
    ("Failed services (user)",
     [["systemctl", "--user", "--failed", "--no-pager", "--no-legend"]], 0),
    ("Recent errors (journal, this boot)",
     [["journalctl", "-p", "3", "-b", "--no-pager", "-n", "40"]], 0),
    ("Network interfaces", [["ip", "-brief", "address"]], 0),
    ("Routes", [["ip", "route"]], 0),
    ("DNS", [["resolvectl", "status"]], 0),
]


def run_command(command: list[str]) -> str:
    """Run one read-only command; never raises, returns output or a marker."""
    if shutil.which(command[0]) is None:
        return f"(skipped: '{command[0]}' not installed)"
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=COMMAND_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return f"(timed out after {COMMAND_TIMEOUT_SECONDS}s)"
    except OSError as error:
        return f"(error running command: {error})"
    output = (result.stdout + result.stderr).strip()
    return output or "(no output)"


def limit_lines(text: str, max_lines: int) -> str:
    """Trim text to max_lines, appending a count of what was hidden."""
    if max_lines <= 0:
        return text
    lines = text.splitlines()
    if len(lines) <= max_lines:
        return text
    hidden = len(lines) - max_lines
    return "\n".join(lines[:max_lines]) + f"\n... ({hidden} more lines)"


def render_check(check: Check) -> str:
    """Render one check as a titled section."""
    title, commands, max_lines = check
    bar = "=" * 72
    parts = [bar, f"  {title}", bar]
    for command in commands:
        if len(commands) > 1:
            parts.append(f"$ {' '.join(command)}")
        parts.append(limit_lines(run_command(command), max_lines))
    return "\n".join(parts)


def build_report() -> str:
    """Collect every check into a single text report."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = f"SYSTEM SNAPSHOT  --  {timestamp}"
    sections = [render_check(check) for check in CHECKS]
    footer = "Review 'Failed services' and 'Recent errors' sections first."
    return "\n\n".join([header, *sections, footer]) + "\n"


def save_report(report: str) -> Path:
    """Write the report to a timestamped file under logs/."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = LOGS_DIR / f"snapshot-{stamp}.txt"
    path.write_text(report, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only system snapshot.")
    parser.add_argument(
        "--save",
        action="store_true",
        help="also write the report to logs/snapshot-<timestamp>.txt",
    )
    args = parser.parse_args()

    report = build_report()
    sys.stdout.write(report)

    if args.save:
        path = save_report(report)
        sys.stdout.write(f"\nSaved to: {path}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
