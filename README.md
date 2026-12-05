# Hardware-Copilot

Claude Code skills for hardware engineering with **KiCad 10**. They help with requirements, circuit design, calculations, part selection, schematic and PCB checks, debugging, and project docs.

**Hardware-Copilot helps you make engineering decisions. It does not approve designs, and it does not replace you, KiCad ERC/DRC, datasheets, simulation, or testing on real hardware.**

## What's new in v5.1.0

Fixes from using v5.0.0 on a released board (#60). No breaking change.

- **`sch-inspect` DNP and BOM flags.** `component` shows `dnp`, `in_bom`, `on_board` and `exclude_from_sim`; `components` shows `dnp` and `in_bom`. A flag the file does not state is `null`.
- **More shell writes caught by the guard:** `sed --in-place`, `sed -Ei`, `perl -pi`, `&>`, `>|`, `python3.12`, `rsync`, `xcopy`, `robocopy` and `dd of=`.
- **`long_changelog` in `/progress-update`** (INFO): a CHANGELOG section over 60 bullets, or a spec revision on more than one line. `hw-docs` keeps one pointer line per spec revision.
- **Accepted risks in `hw-review`.** A decision row that accepts a risk, such as a dim LED, stops the same finding coming back. It never covers a wrong connection, polarity, pin or label.
- **`tools/usage_report.py`** counts which skills and scripts a project used, from its Claude Code session logs (counts only). See CONTRIBUTING.
- **Docs** say the guard applies the levels you set in `protect.json`, and list the defaults. No default changed.

To upgrade a project: `python tools/sync_project.py <project root> --ref v5.1.0`, check the plan, then add `--apply`. No `settings.json` change.

Older changes and their upgrade steps are in [Releases](https://github.com/Natchpai/Hardware-Copilot/releases).

## How it works

A project set up with Hardware-Copilot has four parts:

| Part | Where | What it does |
| --- | --- | --- |
| Rules | `CLAUDE.md`, `.claude/rules/` | Loaded every session: design authority, evidence labels, phases and records, PDF and Git rules |
| Guard | `.claude/hooks/protect_kicad_v2.py`, `protect.json` | PreToolUse hook that blocks, asks or allows KiCad and library edits, PDF reads and risky Git commands, at the levels you set. Defaults: ask for schematic and PCB edits, allow library edits |
| Skills | `.claude/skills/<name>/` | One folder per task; Claude loads only the skills a request needs |
| Scripts | `scripts/` inside `sch-inspect`, `pcb-inspect`, `progress-update` | Read the saved KiCad files and project records, print JSON, change nothing |

The plugin install gives you the skills only. The copy or sync install gives you all four parts.

## Skills

Skills are split by **task**, not by chip, vendor or circuit type. Claude picks the skills a request needs. It does not load all of them every time.

Each skill works on its own when copied alone. It carries a short set of base rules (evidence labels, no PDF reading, KiCad files are read-only) and follows `.claude/rules/` when a project has them. If a skill mentions another skill that is not installed, it does that step itself or marks it `NOT_VERIFIED`.

The groups below follow the design stages. They are only for this README; every skill lives in `.claude/skills/<name>/`, except the global library skills in group 4.

Status: **Stable** = fixed scope with regression tests · **Used** = run on a real project, results checked · **Tested** = tried on test cases only · **Untested** = no test record yet.

### 1. Requirements and planning

| Skill | What it does | Status |
| --- | --- | --- |
| `hw-plan` | `spec`: collects and writes hardware and PCB requirements from a beginner or engineering template. `checklist`: turns requirements into tasks with an owner, a status and the evidence needed, or audits the checklist against the spec | Used |

### 2. Design, calculations, parts and debug

| Skill | What it does | Status |
| --- | --- | --- |
| `hw-assist` | `design`: architecture, options and trade-offs. `calc`: calculations, margins and worst cases. `debug`: possible causes of a fault and the next measurements to take | Tested |
| `parts` | `select`: finds and compares parts by fit. `check`: MPN, datasheet, symbol, package, footprint and pin mapping. `stock`: DigiKey, Mouser, LCSC and JLCPCB stock and price. `table spec` and `table stock` build comparison tables, one column per part number | Used |

### 3. Schematic and PCB

| Skill | What it does | Status |
| --- | --- | --- |
| `sch-inspect` | Small, read-only queries of saved KiCad schematics | **Stable** |
| `pcb-inspect` | Small, read-only queries of saved KiCad boards | **Stable** |
| `hw-review` | `sch` or `pcb`: risk review of a schematic block or board area, based on evidence | Used |

### 4. Libraries

These are global skills. They run from `~/.claude/skills/` in every project. Their source and install steps are in [kicad-workspace `skills-src/`](https://github.com/Natchpai/kicad-workspace/tree/main/skills-src). This repo keeps no copy, so there is only one place to maintain them.

| Skill | What it does | Status |
| --- | --- | --- |
| `kicad-link-audit` | Read-only check of symbol, footprint, 3D model and library-table links | Used |
| `kicad-symbol-sync` | Splits `.kicad_sym` into `.kicad_symdir`, aligns `sym-lib-table`, fixes symbol footprint links and filters; **edits protected files only with approval**; run by name only | Used |
| `kicad-footprint-sync` | Aligns footprint libraries, local 3D paths and `fp-lib-table`; **edits protected files only with approval**; run by name only | Used |
| `kicad-naming` | Suggests or checks KLC names for symbols, footprints, 3D models and library families; advice only | Used |
| `kicad-lib-organize` | Imports, publishes and renames library items to KLC in a local library tree | Used |
| `kicad-part-start` | Starting symbol, footprint and 3D model for a new MPN in a project library | Used |

### 5. Docs and Git

| Skill | What it does | Status |
| --- | --- | --- |
| `git-workflow` | Git status, commits and PRs, each with your approval | Used |
| `hw-docs` | Creates or updates the root README and CHANGELOG from confirmed facts, and records a phase you declare | Used |
| `progress-update` | Updates the spec, checklist and the records that own a changed value from saved CAD data, Git history and session decisions, with as few new records as possible; asks at most 3 questions about stale entries; closes nothing without your answer; run by name only | Used |

An inspect skill **collects evidence**. A review skill **explains what the evidence means**. Inspect output alone does not mean a design is correct.

`DRAFT`, `PRELIMINARY`, `CHECK` and `RELEASE` are phases that you declare. They are not gates, they do not mean a design is approved, and they do not give permission to commit, tag or release.

## Requirements

- [Claude Code](https://code.claude.com/docs)
- Python 3.10 or later, standard library only. Tested on Python 3.14 (Windows) and in GitHub Actions on Linux, Windows and macOS.
- KiCad 10 saved files (`.kicad_sch` version `20260306`, `.kicad_pcb` version `20260206`). Older file formats are not tested.
- Optional: the global library skills from [kicad-workspace](https://github.com/Natchpai/kicad-workspace/tree/main/skills-src), and [notebooklm-py](https://github.com/teng-lin/notebooklm-py) for datasheet questions.
- Optional: `kicad-cli`, for the change tier and ERC in `sch-inspect diff` and the `progress-update` preflight. Without it the tier is `NOT_VERIFIED`.

## Install

### Option 1: Claude Code plugin (skills only)

In Claude Code, run:

```text
/plugin marketplace add Natchpai/Hardware-Copilot
/plugin install hardware-copilot@hardware-copilot
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install hardware-copilot --marketplace Natchpai/Hardware-Copilot`.

Plugin skills have a name prefix, for example `/hardware-copilot:sch-inspect`. A plugin does not load rules, `CLAUDE.md` or the file guard. For those, copy the files as in option 2.

### Option 2: copy files into a KiCad project

1. Copy what you need. Each skill works alone, so take a whole group from [Skills](#skills) or single skills. `rules/` and `hooks/` are optional; they add the full rules and file protection.

   | Copy | Why |
   | --- | --- |
   | `.claude/skills/<name>/` | The skills you want, one folder each |
   | `.claude/rules/` | Full engineering, workflow and Git rules (skills follow them when present); `workflow.md` holds the phases and the standard spec, checklist and doc cycle |
   | `.claude/hooks/` (both files) and the `hooks` block of `.claude/settings.json` | Guard for KiCad file edits, PDF reads and Git commands |
   | `CLAUDE.md` | Project template: fill in the Project and Layout sections; the rest points to the rules |
   | `global-rules/git-workflow.md` to `~/.claude/rules/git-workflow.md` | Git safety baseline that `.claude/rules/git-workflow.md` builds on. Install once per user, not per project. It sits outside `.claude/rules/` so it does not load twice |
   | Global `kicad-*` skills from [kicad-workspace `skills-src/`](https://github.com/Natchpai/kicad-workspace/tree/main/skills-src) | Library skills in [group 4](#4-libraries). Install once per user to `~/.claude/skills/` using that folder's README |

   `tools/sync_project.py` (see [Update a project](#update-a-project)) copies the skills, rules and hooks for you, and `CLAUDE.md` and `settings.json` when the project has none. The global files you still copy by hand.

2. Check `.claude/settings.json` (permissions) and `.claude/hooks/protect.json` (protection rules). Edit `protect.json` to change which files are blocked, asked about or allowed, which PDFs Claude may read, and which Git commands are blocked or asked about; no code change is needed. The guard runs on top of `settings.json`: if `protect.json` asks for a path, you still get a prompt even when `settings.json` allows it.
3. Run `python tools/check_permissions.py <project root>` to check that `settings.json` agrees with `protect.json`.
4. Open the project in Claude Code and ask an engineering question in normal language. You can also call a skill by name.

Nothing installs or updates itself, and nothing is written back to your design on its own. Inspect and review skills never change KiCad design or library files. Protected files change only through an edit you approve, for example with the global library sync skills. The guard asks before every schematic and PCB edit. Every Git write needs your approval.

### Update a project

`tools/sync_project.py` copies `.claude/skills/`, `.claude/rules/` and `.claude/hooks/` from a release tag of this clone into a project, and seeds `CLAUDE.md` and `.claude/settings.json` when they are missing. It does a dry run unless you pass `--apply`:

```text
python tools/sync_project.py <project root> --ref v5.1.0              # show the plan
python tools/sync_project.py <project root> --ref v5.1.0 --apply      # write it
```

- It keeps `.claude/hardware-copilot.lock.json` in the project with a hash of each file it wrote.
- A file you edited in the project is kept and reported, unless you name it with `--overwrite <path>`.
- Your own skills are never touched.
- Files the release dropped are removed only if you did not edit them.
- `CLAUDE.md` and `.claude/settings.json` are copied only when the project has none (`seed` in the plan). After that they are yours: never updated or removed. Without `settings.json` the guard hook does not run. `--exclude CLAUDE.md` or `--exclude settings.json` stops the copy.
- An existing `CLAUDE.md` or `settings.json`, and `settings.local.json` and `memory/`, are never written. For an existing `settings.json` it prints the permission lines that differ, for you to merge.
- `--exclude skills/<name>` skips a path from then on.
- On the first sync of a project you copied by hand, add `--baseline <old tag>`. Files equal to that release then update cleanly.

## Use

Open the KiCad project folder in Claude Code and ask in normal language. Claude picks the skills; you can also call one by name, for example `/sch-inspect`. Some skills take a mode first: `/parts check U7`, `/parts stock LM1117 qty 10`, `/hw-review pcb`, `/hw-assist calc`.

### By design stage

| Stage | Example request | Skills |
| --- | --- | --- |
| Requirements | "Draft a hardware spec for a 3.3 V battery sensor node." | `hw-plan spec` |
| Planning | "Make a checklist from the spec." | `hw-plan checklist` |
| Architecture | "Compare architecture options for a 3.3 V battery-powered design before I pick an IC." | `hw-assist design` |
| Calculation | "Calculate the feedback resistors for 3.3 V out, with worst case." | `hw-assist calc` |
| Parts | "Find two other ADCs with suitable ratings, then check stock at Mouser and DigiKey." | `parts select`, then `parts stock` |
| Part check | "Check this MPN: pinout, package, footprint and pad mapping." | `parts check` |
| Library | "Add this MPN to the project library." | `kicad-part-start`, then `kicad-link-audit` |
| Schematic | "Inspect U103 pin 8 in the saved schematic, then review possible gate-driver risks." | `sch-inspect`, `hw-review sch` |
| PCB | "Review decoupling placement and gate routing on the saved PCB, and say what still needs DRC or a visual check." | `pcb-inspect`, `hw-review pcb` |
| Bring-up | "Help me find the cause of startup oscillation and suggest the next safe measurement." | `hw-assist debug` |

- **Save in KiCad first.** The scripts read the saved files only. A `~<project>.kicad_pro.lck` file means KiCad has the project open and may hold unsaved changes.
- **Ask about narrow targets:** one sheet, one reference, one net. This gives faster and more exact answers than "review the whole board".
- **Inspect, then review.** Inspect output is evidence, not a verdict.

### Keep the records up to date

The project spec owns requirement IDs, decisions (`DEC-xxx`) and open items (`OPEN-xxx`). The checklist owns gates and tasks. After you decide something or edit the schematic:

1. Tell Claude what you decided. It records your words, following "Keep records lean" in `workflow.md`.
2. Run `/progress-update`. It gets the change tier first (0 means no work), then updates the spec, the checklist and only the records that own a changed value. It asks at most 3 questions and closes nothing without your answer.
3. Before a pull request, ask `hw-docs` to add the CHANGELOG line for the spec revision and sync the README.
4. Ask Claude to commit and open a pull request with `git-workflow`. Each Git step waits for your approval.

To set a phase, say it, for example "We are in PRELIMINARY now". `hw-docs` records it. Claude never infers the phase.

### What Claude does and does not do

- It **proposes** a design change (change, reason, impact, risk, how to verify) and edits KiCad or library files only after you approve that specific change.
- Every significant statement carries an evidence label: `VERIFIED`, `ASSUMED`, `ESTIMATED` or `NOT_VERIFIED`.
- ERC, DRC, visual checks and tests on real hardware stay your job.

## Inspection commands

The inspect scripts use only the Python standard library and print JSON with a size limit. See each skill's `SKILL.md` and the script's `--help` for the **current syntax and options**.

- **Schematic:** `summary`, `components`, `component`, `sheet`, `pins`, `local-net`, `hier-net`, `connected-pins`, `instances`, `project-net`, `net`, `bus`, `netlist`, `netlist-compare`, `diff`.
- **PCB:** `summary`, `footprint`, `pads`, `nets`, `net`, `tracks`, `vias`, `zones`, `nearby`, `pad-distance`.

`netlist`, `netlist-compare` and `diff` run `kicad-cli` on a temporary copy, or read an export you made.

Queries read the **saved** `.kicad_sch` and `.kicad_pcb` files, not unsaved edits in the KiCad editor. Shared nets, pad-center distances and track or via geometry do not prove copper is connected, clearances are met, or the board is correct. Anything unsupported or unclear is reported as `NOT_VERIFIED`, not guessed.

## Tests

GitHub Actions runs the synthetic tests, the `progress-update` tests and the repo checks (`tools/check_skills.py`, `tools/check_permissions.py`, `tools/tests/`) on every push and PR. Golden tests use real KiCad designs kept outside Git; they are opt-in and **SKIP** when no project is set.

Commands, golden-test setup and the last reported results are in [CONTRIBUTING.md](CONTRIBUTING.md#run-the-tests).

## Engineering limits

- Check part specs, lifecycle, price and stock against current sources you can name. Keep facts and assumptions apart.
- **Claude never reads schematic or PCB PDFs directly**, and reads a datasheet PDF only after you approve that file. It may read the project's own report PDFs and build report PDFs when you ask. Datasheet values come from the optional `notebooklm` skill from [notebooklm-py](https://github.com/teng-lin/notebooklm-py) by default (the datasheet sits in a NotebookLM notebook; Claude asks it questions and cites the source), or from you or official web pages. Claude asks before uploading a PDF, and asks you what to do if NotebookLM has a problem. A direct read of a datasheet cites file, revision, page and table. Without a source, datasheet claims stay `NOT_VERIFIED`. See `.claude/rules/pdf.md`.
- Use the smallest query or skill that answers the question. Do not send whole designs or large netlists to the model by default.
- Every conclusion is one of: **confirmed finding**, **possible risk** or **`NOT_VERIFIED`**.
- PCB: zone fill state, full copper connectivity, clearance, return paths, SI/PI and thermal behavior are outside what the inspect script checks.
- Schematic: complex bus expansion, hidden connections, inherited symbols and unclear repeated instances may stay unresolved.
- KiCad ERC/DRC results, visual checks, simulation, measurements and manufacturer data are separate evidence. None of them is assumed to pass.

See `CLAUDE.md`, `.claude/rules/` and each skill's `SKILL.md` for how Claude works here. Hardware-Copilot does not depend on any formal review or approval process.

## Repository layout

```text
Hardware-Copilot/
├── CLAUDE.md                 # Project template for a KiCad project
├── README.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── MILESTONES.md
├── LICENSE
├── .claude-plugin/
│   ├── plugin.json           # Plugin manifest (skills only)
│   └── marketplace.json      # Lets /plugin install from this repo
├── .claude/
│   ├── settings.json
│   ├── rules/                # engineering, workflow, pdf, notebooklm, git-workflow
│   ├── hooks/
│   │   ├── protect_kicad_v2.py   # PreToolUse guard: KiCad edits, PDF reads, Git commands
│   │   └── protect.json          # deny / ask / allow rules, pdf and git blocks
│   └── skills/
│       ├── sch-inspect/
│       │   ├── SKILL.md
│       │   ├── scripts/query_sch.py
│       │   └── tests/
│       ├── pcb-inspect/
│       │   ├── SKILL.md
│       │   ├── scripts/query_pcb.py
│       │   └── tests/
│       ├── progress-update/
│       │   ├── SKILL.md
│       │   ├── scripts/          # progress_preflight.py, register.py, sch_state.py, list_symbols.py
│       │   └── tests/
│       ├── parts/            # also hw-review/, hw-assist/, hw-plan/
│       │   ├── SKILL.md          # picks a mode
│       │   └── references/       # one file per mode, read only when used
│       └── ...hw-docs/, git-workflow/
├── shared/
│   └── evidence-baseline.md  # Copied word for word into every hardware skill
├── tools/
│   ├── sync_project.py       # Copies skills, rules and hooks into a project
│   ├── check_skills.py       # Skill copies vs shared rules and this README
│   ├── check_permissions.py  # settings.json vs protect.json
│   └── tests/
├── global-rules/
│   └── git-workflow.md       # Git safety baseline; install to ~/.claude/rules/
├── .github/
│   ├── pull_request_template.md
│   └── workflows/
└── hardware/                 # Local KiCad test projects; not in Git
```

## How this project is built

**Read-only inspection · Your approval for every change · Small context · Standard-library scripts · Manual copy or plugin install · Tests before bug fixes**

You do not need a Git tag, checksum file or build step to use this repo.

## Contributing and support

Report bugs and ask questions in [GitHub Issues](https://github.com/Natchpai/Hardware-Copilot/issues). Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, tests and commit style. Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE) © 2026 Natchpai

Hardware-Copilot is an independent project. It is not affiliated with or endorsed by Anthropic or the KiCad project.
