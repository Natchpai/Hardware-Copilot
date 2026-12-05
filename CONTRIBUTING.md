# Contributing to Hardware-Copilot

Thanks for helping. This repo holds Claude Code skills, rules and a file guard for KiCad 10 hardware work. Bug reports, fixes and new skills are welcome.

## Report a bug or ask a question

Open a [GitHub Issue](https://github.com/Natchpai/Hardware-Copilot/issues). Include:

- the skill and command you ran, and what you expected
- the KiCad version that saved the file, and your OS and Python version
- the smallest example that shows the problem

Do not attach design files you cannot share. A short excerpt of the S-expression is usually enough.

## Set up

- Python 3.10 or later. The scripts use the standard library only, so there is nothing to install.
- Claude Code, to try skills in a real session.

## Run the tests

Run the synthetic tests and repo checks from the repository root. These are the commands CI runs:

```sh
python -m unittest discover -s .claude/skills/sch-inspect/tests -p 'test_query_sch.py' -v
python -m unittest discover -s .claude/skills/pcb-inspect/tests -p 'test_query_pcb.py' -v
python .claude/skills/progress-update/tests/test_review_items.py
python .claude/skills/progress-update/tests/test_register.py
python .claude/skills/progress-update/tests/test_fixes.py
python .claude/skills/progress-update/tests/test_sch_state.py
python tools/check_skills.py
python tools/check_permissions.py
python tools/tests/test_checks.py
python tools/tests/test_hook.py
python tools/tests/test_sync_project.py
```

The `progress-update` regression cases read the history of the project the review was built on; in any other repository they **SKIP**.

Add or update a synthetic test before you fix a confirmed bug in a parser.

### Golden tests

**Golden tests** use real KiCad designs kept outside Git under `hardware/`. They are opt-in. With no project set, they **SKIP** instead of claiming a pass. A project path that is set but wrong makes them **FAIL**. See each test module for its environment variable and command.

Schematic golden tests need two variables. With either one unset, they skip.

- `KICAD_GOLDEN_PROJECT`: absolute path of the project's root `.kicad_sch` file.
- `KICAD_GOLDEN_EXPECT`: absolute path of a JSON file with the expected values for that project.

```sh
KICAD_GOLDEN_PROJECT=/abs/path/Top.kicad_sch \
KICAD_GOLDEN_EXPECT=/abs/path/golden.json \
python .claude/skills/sch-inspect/tests/run_tests.py --pattern test_query_sch_golden.py --label golden
```

The JSON file holds a list of `cases`. Each case runs one `query_sch.py` command and checks its result. Start from [golden.example.json](.claude/skills/sch-inspect/tests/golden.example.json), which holds the values of one real project, and replace them with values you checked in KiCad.

| Key | Meaning |
| --- | --- |
| `name` | Label shown when the case fails. |
| `command` | Command and arguments, for example `["project-net", "U103", "--pin", "8"]`. `--project` is added by the test. |
| `status` | Expected `status` of the single result. |
| `has_pins`, `lacks_pins` | `[reference, pin]` pairs that must, or must not, be in `connected_component_pins`. |
| `has_power`, `lacks_power` | Names that must, or must not, be in `power_net_names`. |
| `has_global`, `lacks_global` | Names that must, or must not, be in `global_labels`. |
| `has_sheet_names` | Sheet names that `instances` must list. |

An unknown key fails the case. A pin or name check on a truncated result also fails, because a truncated list cannot show that an item is absent.

PCB golden tests work the same way, with their own two variables.

- `KICAD_PCB_GOLDEN_BOARD`: absolute path of the `.kicad_pcb` file.
- `KICAD_PCB_GOLDEN_EXPECT`: absolute path of a JSON file with the expected values for that board.

```sh
KICAD_PCB_GOLDEN_BOARD=/abs/path/board.kicad_pcb \
KICAD_PCB_GOLDEN_EXPECT=/abs/path/golden.json \
python .claude/skills/pcb-inspect/tests/run_tests.py --pattern test_query_pcb_golden.py --label golden
```

Each case has `name`, `command`, an optional `status`, and `fields`, a map from a field path to its expected value, for example `"pads[number=1].position"` or `"tracks[0].length_mm"`. Start from [golden.example.json](.claude/skills/pcb-inspect/tests/golden.example.json); the format is described in [testing.md](.claude/skills/pcb-inspect/references/testing.md).

### CI and reported results

GitHub Actions runs the checks on every push and PR. Before you treat a green run as a real-project check, look at each job and see whether the golden tests ran or skipped.

The synthetic suites were last run locally for M12 (Windows, Python 3.14.7). The golden suites were last run for v3.3.1 on macOS (Python 3.15). CI runs the synthetic suites on Linux, Windows and macOS.

| Suite | Last result |
| --- | --- |
| Schematic synthetic | 84 passed, 1 skipped (M12, Windows) |
| PCB synthetic | 61 passed, 1 skipped (M12, Windows) |
| `tools/` (hook, checks, sync, usage report) | 47 passed (M12, Windows) |
| `progress-update` | 52 passed, 2 skipped; the skips need the AeroOptix-Horizon history (M12, Windows) |
| PCB golden (real project) | 6/6 cases passed (v3.3.1, one local project) |
| Schematic golden (real project) | 12/12 cases passed (v3.3.1, one local project) |

### Measure skill use

`tools/usage_report.py` counts Skill calls, slash commands, skill-script runs and `SKILL.md` reads from the Claude Code session logs of one project. It prints counts only, never message text:

```sh
python -I tools/usage_report.py "<project root>" [--since YYYY-MM-DD] [--json]
```

Use it before you merge, split or drop a skill. The log format belongs to Claude Code and can change.

These are **reported test results**. They do not show that the scripts match KiCad's own netlist, ERC or DRC everywhere. Running natively on macOS and OS-level read-only sandboxing have not been checked.

## Make a change

1. Fork the repo and branch from `main`.
2. Keep the change small and focused on one thing.
3. Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for commit messages and the PR title, for example `fix(sch-inspect): handle empty sheet`.
4. Open a pull request against `main` and fill in the [PR template](.github/pull_request_template.md).
5. For a release, bump `version` in `.claude-plugin/plugin.json` so plugin users get the update.

## Project rules

Changes must keep the rules in [CLAUDE.md](CLAUDE.md) and [.claude/rules/](.claude/rules/):

- Skills never read schematic or PCB PDFs. Datasheet values come from NotebookLM (default), the user or official web pages; a datasheet PDF is read directly only after the user approves that file. PDF rules are in `.claude/rules/pdf.md`.
- Inspection and review skills treat KiCad design and library files as read-only.
- Findings carry evidence labels (`VERIFIED`, `ASSUMED`, `ESTIMATED`, `NOT_VERIFIED`).
- Each skill stays self-contained: it works when copied alone.
- Write in simple, direct English. Do not use the em dash.

## Code of conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). By taking part, you agree to follow it.
