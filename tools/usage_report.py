#!/usr/bin/env python3
"""Count how a project uses Hardware-Copilot, from Claude Code session logs.

Read-only. Python 3.10+ standard library only. Reads the session logs
(`*.jsonl`) that Claude Code keeps under ~/.claude/projects/<slug>/ for the
project root and its subfolders, and prints counts only, never message text:

- Skill tool calls per skill, main thread and subagents apart;
- slash commands the user typed (`<command-name>`);
- skill-script runs in Bash or PowerShell (query_sch, query_pcb,
  progress_preflight, register, sch_state, list_symbols);
- Read calls on a skill's SKILL.md or references/ file, per skill;
- the same Skill and slash counts per month.

    python -I tools/usage_report.py <project root> [--since YYYY-MM-DD] [--json]

The log folder name is the absolute project path with every character that
is not a letter or digit replaced by '-'. Folders for subfolders of the
project (for example <slug>-web) are included; the folders used are listed
in the output. The logs are Claude Code's own format and can change; a line
that does not parse is skipped and counted.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

SCRIPTS = ("query_sch", "query_pcb", "progress_preflight", "register",
           "sch_state", "list_symbols")
SCRIPT_RE = re.compile(r"\b(" + "|".join(SCRIPTS) + r")\.py\b")
COMMAND_RE = re.compile(r"<command-name>/?([\w:.-]+)</command-name>")
SKILL_FILE_RE = re.compile(r"skills[/\\]+([a-z0-9][a-z0-9-]*)[/\\]+(?:SKILL\.md|references[/\\])", re.I)
SHELLS = ("Bash", "PowerShell")


def slug(path: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def log_dirs(root: Path, projects: Path) -> list[Path]:
    """The project's log folder and the folders of its subfolders."""
    s = slug(root.resolve()).lower()
    if not projects.is_dir():
        return []
    return sorted(d for d in projects.iterdir()
                  if d.is_dir() and (d.name.lower() == s or d.name.lower().startswith(s + "-")))


def scan(files, since: str | None = None) -> dict:
    skills, sub_skills, slash, scripts, reads = Counter(), Counter(), Counter(), Counter(), Counter()
    by_month = defaultdict(Counter)
    sessions, bad, first, last = 0, 0, None, None
    for f in files:
        f = Path(f)
        is_sub = "subagents" in f.parts
        counted = False
        with f.open(encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if not line.strip():
                    continue
                try:
                    o = json.loads(line)
                except ValueError:
                    bad += 1
                    continue
                if not isinstance(o, dict):
                    bad += 1
                    continue
                ts = o.get("timestamp") or ""
                if since and ts and ts[:10] < since:
                    continue
                if ts:
                    first = min(first or ts, ts)
                    last = max(last or ts, ts)
                    if not counted and not is_sub:
                        sessions, counted = sessions + 1, True
                side = is_sub or bool(o.get("isSidechain"))
                content = (o.get("message") or {}).get("content")
                month = ts[:7] or "unknown"
                if o.get("type") == "user" and isinstance(content, str) and not side:
                    for name in COMMAND_RE.findall(content):
                        slash[name] += 1
                        by_month[month]["/" + name] += 1
                if o.get("type") != "assistant" or not isinstance(content, list):
                    continue
                for block in content:
                    if not isinstance(block, dict) or block.get("type") != "tool_use":
                        continue
                    name, inp = block.get("name"), block.get("input") or {}
                    if name == "Skill" and inp.get("skill"):
                        (sub_skills if side else skills)[inp["skill"]] += 1
                        if not side:
                            by_month[month][inp["skill"]] += 1
                    elif name in SHELLS:
                        for script in SCRIPT_RE.findall(str(inp.get("command", ""))):
                            scripts[script] += 1
                    elif name == "Read":
                        m = SKILL_FILE_RE.search(str(inp.get("file_path", "")))
                        if m:
                            reads[m.group(1)] += 1
    return {"sessions": sessions, "first": first, "last": last, "bad_lines": bad,
            "skill_calls": dict(skills.most_common()),
            "skill_calls_subagent": dict(sub_skills.most_common()),
            "slash_commands": dict(slash.most_common()),
            "script_runs": dict(scripts.most_common()),
            "skill_file_reads": dict(reads.most_common()),
            "by_month": {m: dict(c.most_common()) for m, c in sorted(by_month.items())}}


def show(title: str, counts: dict) -> None:
    print(f"{title}: " + (", ".join(f"{k} {v}" for k, v in counts.items()) or "none"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("root", type=Path, help="project root (the folder Claude Code was started in)")
    ap.add_argument("--since", help="count only entries on or after this date (YYYY-MM-DD)")
    ap.add_argument("--json", action="store_true", help="print JSON")
    ap.add_argument("--projects-dir", type=Path, default=Path.home() / ".claude" / "projects",
                    help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.since and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.since):
        ap.error("--since needs YYYY-MM-DD")
    dirs = log_dirs(a.root, a.projects_dir)
    if not dirs:
        print(f"usage_report: no session logs for {a.root} in {a.projects_dir}", file=sys.stderr)
        return 1
    files = sorted(p for d in dirs for p in d.rglob("*.jsonl"))
    r = scan(files, a.since)
    r["log_dirs"] = [d.name for d in dirs]
    if a.json:
        print(json.dumps(r, indent=2))
        return 0
    print(f"usage_report: {r['sessions']} sessions, {r['first']} to {r['last']}")
    print("log folders: " + ", ".join(r["log_dirs"]))
    show("Skill calls", r["skill_calls"])
    show("Skill calls in subagents", r["skill_calls_subagent"])
    show("Slash commands", r["slash_commands"])
    show("Script runs", r["script_runs"])
    show("SKILL.md and references reads", r["skill_file_reads"])
    for month, counts in r["by_month"].items():
        show(f"  {month}", counts)
    if r["bad_lines"]:
        print(f"skipped {r['bad_lines']} lines that did not parse")
    return 0


if __name__ == "__main__":
    sys.exit(main())
