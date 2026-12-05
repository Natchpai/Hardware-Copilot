#!/usr/bin/env python3
"""Tests for tools/usage_report.py.

Run: python -I -X utf8 tools/tests/test_usage_report.py
Standard library only.
"""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
sys.dont_write_bytecode = True
import usage_report as ur  # noqa: E402


def entry(kind, content, ts="2026-11-02T10:00:00Z", side=False):
    return json.dumps({"type": kind, "timestamp": ts, "isSidechain": side,
                       "message": {"content": content}})


def tool(name, **inp):
    return {"type": "tool_use", "name": name, "input": inp}


MAIN = [
    entry("user", "<command-name>/progress-update</command-name>"),
    entry("assistant", [tool("Skill", skill="sch-inspect"),
                        tool("Bash", command="python .claude/skills/sch-inspect/scripts/query_sch.py x"),
                        tool("Read", file_path="D:\\p\\.claude\\skills\\hw-review\\references\\sch.md")]),
    entry("assistant", [tool("Skill", skill="hw-docs")], side=True),
    "not json",
    entry("assistant", [tool("Skill", skill="parts")], ts="2026-10-01T00:00:00Z"),
    entry("user", "plain text that names <command-name> without a closing tag"),
]
SUB = [entry("assistant", [tool("Skill", skill="hw-review"),
                           tool("PowerShell", command="python progress_preflight.py --tier-only")])]


class UsageReport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.projects = Path(self.tmp.name) / "projects"
        self.root = Path(self.tmp.name) / "My Board"
        self.root.mkdir()
        self.logs = self.projects / ur.slug(self.root.resolve())
        (self.logs / "s1" / "subagents").mkdir(parents=True)
        (self.logs / "s1.jsonl").write_text("\n".join(MAIN), encoding="utf-8")
        (self.logs / "s1" / "subagents" / "agent-1.jsonl").write_text("\n".join(SUB), encoding="utf-8")
        web = self.projects / (ur.slug(self.root.resolve()) + "-web")
        web.mkdir()
        (web / "s2.jsonl").write_text(entry("user", "<command-name>/clear</command-name>"), encoding="utf-8")
        other = self.projects / (ur.slug(self.root.resolve()) + "2")  # another project, same prefix
        other.mkdir()
        (other / "s3.jsonl").write_text(entry("assistant", [tool("Skill", skill="nope")]), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def report(self, *extra):
        out = io.StringIO()
        with redirect_stdout(out):
            code = ur.main([str(self.root), "--json", "--projects-dir", str(self.projects), *extra])
        self.assertEqual(code, 0)
        return json.loads(out.getvalue())

    def test_counts(self):
        r = self.report()
        self.assertEqual(r["skill_calls"], {"sch-inspect": 1, "parts": 1})
        self.assertEqual(r["skill_calls_subagent"], {"hw-docs": 1, "hw-review": 1})
        self.assertEqual(r["slash_commands"], {"progress-update": 1, "clear": 1})
        self.assertEqual(r["script_runs"], {"query_sch": 1, "progress_preflight": 1})
        self.assertEqual(r["skill_file_reads"], {"hw-review": 1})
        self.assertEqual(r["bad_lines"], 1)
        self.assertEqual(r["sessions"], 2)  # subagent files are not sessions
        self.assertEqual(r["by_month"]["2026-10"], {"parts": 1})

    def test_subfolders_but_not_other_projects(self):
        names = self.report()["log_dirs"]
        self.assertEqual(len(names), 2)
        self.assertTrue(all(not n.endswith("2") for n in names))

    def test_since(self):
        r = self.report("--since", "2026-11-01")
        self.assertNotIn("parts", r["skill_calls"])
        self.assertIn("sch-inspect", r["skill_calls"])

    def test_no_logs(self):
        with redirect_stdout(io.StringIO()):
            code = ur.main([str(Path(self.tmp.name) / "missing"), "--projects-dir", str(self.projects)])
        self.assertEqual(code, 1)

    def test_text_output_has_no_message_text(self):
        out = io.StringIO()
        with redirect_stdout(out):
            ur.main([str(self.root), "--projects-dir", str(self.projects)])
        self.assertNotIn("plain text", out.getvalue())
        self.assertIn("Skill calls: sch-inspect 1, parts 1", out.getvalue())


if __name__ == "__main__":
    unittest.main()
