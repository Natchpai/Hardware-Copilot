# Milestones

Planned work for the skills in this repo. One section per milestone. Tick a
task when its change is merged, and move finished milestones to the bottom.

M5 to M9 make up v4.0.0. Source: a review of v3.4.0 in use on
AeroOptix-Horizon on 2026-11-21. Problems found there: a false
`review:newer_dec` hit, a REF revision drift that no check caught, the same
fact written in five documents, long task rows, 20 skills of which 3 have
tests, copied rules that drift, and `.claude/` copied into projects by hand.

M10 makes up v4.1.0; its source is in the M10 section. M11 makes up v5.0.0,
and M12 tasks 1 to 6 make up v5.1.0.

## M12: fixes from Rev A use

Status: tasks 1 to 6 done in v5.1.0 (PR #60); task 7 open.
Scope: `tools/`, `.claude/hooks/protect_kicad_v2.py`, `sch-inspect`,
`progress-update`, `hw-review`, `hw-docs`, `CLAUDE.md`, `engineering.md`,
README, CONTRIBUTING, CI.
Source: a review of v5.0.0 against AeroOptix-Horizon on 2026-12-05. The
session logs (69 sessions, 2026-10-26 to 2026-12-05) had 30 Skill calls and
25 `/progress-update` runs. `hw-assist`, `hw-plan` and PCB review were never
called, and `parts` was only read a few times (`VERIFIED`,
`tools/usage_report.py`). `sch-inspect` had no DNP flag (`orch-log.md`), the
hook missed some shell write forms, and the Rev A CHANGELOG section had 385
bullets. The project `CLAUDE.md` suppressed an accepted LED finding by hand.

- [x] **1. `tools/usage_report.py`**: counts Skill calls, slash commands,
  skill-script runs and `SKILL.md` reads from the session logs; counts only.
  5 tests.
- [x] **2. `sch-inspect` flags.** `component` shows `dnp`, `in_bom`,
  `on_board` and `exclude_from_sim`, and `components` shows `dnp` and
  `in_bom`, as `null` when the file has no token.
- [x] **3. Hook write forms.** `sed --in-place`, `sed -Ei`, `perl -pi`,
  `&>`, `&>>`, `>|`, versioned interpreters (`python3.12`), `rsync`,
  `xcopy`, `robocopy` and `dd of=`. Script files and paths built at runtime
  stay out of scope.
- [x] **4. Protection wording.** `CLAUDE.md` and the README say the hook
  applies the levels the engineer sets, and list the defaults; no default
  changed.
- [x] **5. `long_changelog`** preflight INFO: a CHANGELOG section over 60
  bullets, or a spec revision on more than one top-level line. 4 tests.
  On AeroOptix it flags `[Rev A]` (385 bullets).
- [x] **6. Accepted risks in `hw-review`**: a DEC that accepts a risk stops
  repeat findings, never for connections, polarity, pins or labels.
- [ ] **7. Measure again** with `usage_report.py --since 2026-12-05` after a
  few weeks of v5 use, then decide on `hw-assist`, `hw-plan` and `parts`.

## M11: lean records and nine skills

Status: done in v5.0.0 (PR #58, release PR #59).
Scope: `.claude/skills/`, `.claude/rules/workflow.md`, `CLAUDE.md`, README.
Source: a review of AeroOptix-Horizon at Rev A on 2026-12-05. The spec had
grown to 173k characters, with 35 decision rows over 500 characters and 38
closed open items still in the live file; the Rev A CHANGELOG section had 385
bullets (`VERIFIED`, `register.py lint` and `wc`). In the project's session
logs only `progress-update`, `git-workflow`, `hw-docs`, `sch-inspect`,
`sch-review` and `pcb-inspect` were called; 8 local skills never were
(`ASSUMED`: the logs may be incomplete).

- [x] **1. Size checks** in `register.py`: `long_dec` (option and notes over
  500 characters), `long_open` (open description over 600), `large_spec`
  (over 80k characters) and `archive_candidates` (10 or more closed open
  items, or task tables of closed gates). INFO only; 4 tests.
- [x] **2. Record rules.** `workflow.md` "Keep records lean" sets the DEC and
  OPEN row shape and a "Closed rows" archive rule; `progress-update` archives
  only when asked; `hw-docs` release sections describe the board as released.
- [x] **3. Merged skills, 15 to 9.** `parts` (component-select,
  component-check, stock-select), `hw-review` (sch-review, pcb-review),
  `hw-assist` (design-assist, eng-calc, debug-assist), `hw-plan`
  (hardware-specification, hardware-checklist). Each `SKILL.md` picks a mode
  and reads only `references/<mode>.md`; the old bodies moved there word for
  word, with one evidence baseline per skill.
- [x] **4. Release v5.0.0:** version bump, README "What's new", tag.
- [x] **5. Try each merged skill** from a plain request and check that
  Claude picks the right mode. Three fresh agents on 2026-12-05 picked
  `hw-review sch`, `parts stock` then `parts check`, `hw-assist calc` and
  `hw-plan checklist audit` from requests that named no skill. Fixes from
  that run: no `$ARGUMENTS` text in the routers (it renders empty with no
  arguments), range IDs in the checklist audit, where to find the spec in
  `hw-review`, and archived IDs count as defined in preflight.

## M10: permission guard and one workflow rule

Status: done in v4.1.0 (PR #41, release PR #42).
Scope: `.claude/hooks/`, `.claude/settings.json`, `.claude/rules/`,
`shared/evidence-baseline.md`, `tools/`, README, CI.
Source: AeroOptix-Horizon use of v4.0.1 on 2026-11-21. `git push origin
--delete` ran with no prompt (`VERIFIED`): `settings.json` allows `git push *`
and its deny rules match by prefix, so reordered flags slip past them. PDF
reads were blocked only for Read and `pdftotext`, needed two spellings of each
folder, and a datasheet could never be read, even when NotebookLM could not
answer. The hook checked allow > deny > ask; Claude Code checks deny > ask >
allow.

- [x] **1. Git guard** in `protect_kicad_v2.py`. It parses git and gh
  commands with flags in any order, and follows `cd`, `git -C`, env prefixes,
  `xargs` and `bash -c`. A `git` block in `protect.json` lists named checks:
  - deny: `push-protected` (`main`, `master`, `HEAD:main`, `+main`, `--all`,
    `--mirror`, a bare `git push` on `main`), `force-push`, `reset-hard`,
    `clean-force`, `gh-pr-merge`;
  - ask: `force-with-lease`, `push-delete`, `push-tags`, `branch-delete`,
    `branch-rename`, `tag`, `rebase`, `commit-amend`, `gh-release`.
- [x] **2. PDF rule per project.** A `pdf` block with deny, ask and allow
  globs, case-insensitive, for Read and for shell commands that name a
  `.pdf`. A PDF with no match asks. Defaults: schematic and manufacturing
  folders deny, reports and the scratchpad allow.
- [x] **3. Datasheet fallback.** A datasheet PDF moves from never to ask:
  read only after approval of that file in chat, only the pages needed, cited
  by file, revision, page and table, never uploaded. `pdf.md`,
  `engineering.md`, `notebooklm.md` and `shared/evidence-baseline.md` carry
  the wording; `check_skills.py --fix` updated the 14 skill copies.
- [x] **4. Rule order** deny > ask > allow in every block.
- [x] **5. `settings.json` trimmed:** no per-extension `Edit` allows, no Git
  or PDF prefix rules; `Read` and `NotebookEdit` join the hook matcher.
  `tools/check_permissions.py` checks the `protect.json` shape, git check
  names, the PDF deny in both folder spellings, `bypassPermissions` and the
  matcher.
- [x] **6. One `workflow.md`** from `hardware-workflow.md` and
  `project-workflow.md`, with pointers updated.
- [x] **7. Tests.** `tools/tests/test_hook.py` (17 tests: edits, PDFs, Git,
  current-branch lookup, the stdin/stdout contract) runs in `repo-checks` on
  3 OSes.

Not in M10: one approval for a numbered list of Tier 2 steps. That changes
the global `~/.claude/rules/git-workflow.md` and is the user's decision.

## M5: shared register parser and exact checks

Status: done in v4.0.0 (PR #31).
Scope: `.claude/skills/progress-update/`, the checklist template, CI.
Goal: read the spec and checklist ID tables one way, by header name, and
turn the structure checks into lookups.

- [x] **1. `scripts/register.py`.** It reads tables by header name, then by
  position. DEC, OPEN, REF, task, gate and change-note rows; several tables of
  one kind are merged; fenced code is skipped; `\|` is kept.
  `register.py lint` reports `duplicate_id`, `bad_status`, `closed_no_date`,
  `rev_order`, REF `review:rev_drift` and `long_task`.
- [x] **2. Preflight uses it.** `review_items` and `check_docs` no longer
  match rows by cell count. Lint rows are added to `findings`.
  `--dec-prefix` is now passed through.
- [x] **3. Item-qualified cites.** A DEC that cites `OPEN-031 item 5` matches
  only rows that name item 5. This fixes the P2-023 false hit.
- [x] **4. Template heading.** The checklist template now uses
  `## Current next action`, the heading that preflight and the
  AeroOptix website read.
- [x] **5. Tests.** `tests/test_register.py` has 8 tests and runs in CI.
  `test_review_items.py` passes unchanged, with its AeroOptix regression
  cases included.

## M6: one history, short task rows, fewer skills

Status: done in v4.0.0 (PR #32).
Scope: `.claude/skills/` (doc and sourcing skills, progress-update,
hardware-checklist), README, CLAUDE.md.
Goal: one home for each fact and fewer skills. The skill count goes from 20 to 15.

- [x] **1. One history.** The spec change-note table is the design history.
  The `progress-update` sync step writes one CHANGELOG pointer line per spec
  revision (rev, date, IDs), not a second copy.
- [x] **2. `hw-docs`.** It replaces `hw-git-readme`, `hw-git-changelog` and
  `hw-phase-record`, with readme, changelog and phase modes and both templates
  under `assets/`. Changelog release mode builds the version section from the
  pointer lines and `git log`.
- [x] **3. Removed `hw-git-session-log`.** It was untested and unused.
- [x] **4. Sourcing merges.** `stock-select` gets a `table` mode, taken from
  `price-compare-table`. `component-select` gets a `table` mode, taken from
  `part-spec-table`. Both old skills are removed.
- [x] **5. Task-row rule** (`hardware-checklist` rule 10). Each task cell
  holds the statement, the current state and `Left:`. History goes to the spec
  change-note. Aim for 600 characters or less, which matches
  `long_task` in preflight.
- [x] **6. Docs.** README skill tables and test commands, and the CLAUDE.md
  docs line.

## M7: one source for each rule

Status: done in v4.0.0 (PR #33, into dev with #36).
Scope: `shared/`, `tools/`, every `SKILL.md`, `.claude/rules/`, `CLAUDE.md`, CI.
Goal: each rule has one source, and CI catches drift.

- [x] **1. Evidence block.** `shared/evidence-baseline.md` is copied word
  for word into the 14 hardware skills, so each still works alone. It was
  built from the `sch-review` wording, which matches `pdf.md`, with the KiCad
  read-only bullet added back. Duplicate bullets are trimmed in
  `progress-update` and `hw-docs`.
- [x] **2. `tools/check_skills.py`.** It checks frontmatter `name` and
  `description`, that each block matches the shared one, and that the README
  skill table matches `.claude/skills`. `--fix` rewrites the block.
- [x] **3. `tools/check_permissions.py [root]`.** It checks that
  `protect.json` deny and ask globs match the `Edit(...)` rules in
  `settings.json`, that no rule weakens the hook, that the PDF denies from
  `pdf.md` exist in both folder spellings, and that the hook entry is present.
  On AeroOptix it finds the 2 missing PDF deny lines.
- [x] **4. `.claude/rules/project-workflow.md`.** The spec owns the IDs, plus
  gates and tasks, the light, sync and PR cycle, an optional team-messages
  file, and open checks.
- [x] **5. CLAUDE.md template.** Project and Layout are placeholders. Rules
  and Git are pointers. The language rule is a single rule now: English
  unless the user asks.
- [x] **6. CI.** A `repo-checks` job runs both checks and
  `tools/tests/test_checks.py` (7 tests).

## M8: kicad-cli netlist in sch-inspect (sch-inspect 1.3.0)

Status: done in v4.0.0 (PR #34, into dev with #36).
Scope: `.claude/skills/sch-inspect/`.
Goal: check the `project-net` graph against KiCad's own netlist.

- [x] **1. `netlist <net|ref>`.** KiCad netlist nodes of one net (full
  name or last path part), or every net on a reference.
- [x] **2. `netlist-compare`.** It compares every multi-pin KiCad net with
  the project graph as two partitions of component pins. `split` means KiCad
  joins pins that sch-inspect keeps apart or misses. `merged` means the
  opposite.
- [x] **3. Safe use.**
  - It runs only when the user asks.
  - It finds `kicad-cli` in this order: `--kicad-cli`, `KICAD_CLI`, `PATH`,
    then the install folders.
  - kicad-cli runs on a temp copy of the sheets and the `.kicad_pro`,
    because it writes a `.kicad_prl` next to a project that has none.
    The copy is removed afterwards.
  - `--netlist FILE` reads an export the user made.
  - Errors use the JSON contract (exit 2).
- [x] **4. Fixture.** `tests/fixtures/netlist_small` is a root sheet and a
  child sheet joined by the bus `D[0..1]`, plus the global `COM`. It comes
  with its real KiCad 10.0.8 XML export (the source path and date are made
  neutral).
- [x] **5. Tests.** 7 new tests: lookup, compare, split and merged, errors,
  binary discovery, the temp folder, and a live export that is skipped
  without KiCad. 56/56 pass on Windows with KiCad 10.0.8.
- [x] **6. Real data.** On AeroOptix-Horizon (saved files, 2026-11-21),
  176 multi-pin nets and 838 pins were compared, with 0 differences.

## M9: sync script

Status: done in v4.0.0 (PR #35, into dev with #36).
Scope: `tools/`, README, CI.
Goal: replace the hand copy of `.claude/` into projects.

- [x] **1. `tools/sync_project.py`.**
  - It reads skills, rules and hooks with `git show <ref>` from the newest
    version tag by default, so a dirty tree is never copied.
  - Files are written with LF.
  - It does a dry run unless `--apply` is given.
- [x] **2. Lock file `.claude/hardware-copilot.lock.json`** (ref, commit,
  version, excludes, sha256 per file).
  - A file is updated or removed only when it is unchanged since the last
    sync.
  - Edited files are kept unless named with `--overwrite`.
  - Files the lock does not know are never touched.
- [x] **3. Never written:** `settings.json`, `settings.local.json`,
  `memory/` and `__pycache__`. It prints the permission lines that differ
  between upstream and the project.
- [x] **4. `--baseline <tag>`** for the first sync of a hand-copied project.
  Files equal to that release count as synced from it.
- [x] **5. Tests.** `tools/tests/test_sync_project.py` has 6 tests with
  temporary git repos and runs in CI.
- [x] **6. Real data.** A dry run on AeroOptix-Horizon (`--baseline v3.4.0`,
  `--exclude skills/git-workflow`) gives add 10, update 17, remove 8,
  same 24, and nothing kept. It reports the 2 missing PDF deny lines in
  `settings.json`.

## M4: sch-inspect and pcb-inspect bug fixes (symbol lookup, body style, via type)

Status: done in v3.3.1 (PR #27 and the M4 close-out PR), as sch-inspect
1.1.1 and pcb-inspect 1.1.1. Tasks 1, 2 and 7 and the non-through via types
of task 6 are covered by synthetic tests only; the test project has no such
case.
Scope: `.claude/skills/sch-inspect/` and `.claude/skills/pcb-inspect/`
Source: read-through of `query_sch.py` v1.1.0 and `query_pcb.py` v1.1 on
2026-11-11. Each bug was reproduced with a synthetic fixture. File-format
facts were checked against the KiCad source (`master`) and the KiCad dev
docs. All 33 and 44 unit tests passed before this work, so every bug was in
a case the tests did not cover, or covered with a fixture KiCad never writes.

Goal: fix wrong or missing data in cases the 1.1 tests missed. No new
commands.

### Tasks

Tasks 1, 2, 6 and 7 gave wrong engineering data. The rest are smaller.

- [x] **1. sch: look up the embedded symbol by `lib_name`.**
  KiCad writes `(lib_name "X_1")` when placed symbols share a `lib_id` but
  differ, and stores the definition under that name. The script used
  `lib_id` only, so pins came from the wrong definition or the symbol was
  "unavailable", and the `(power)` flag was read from the wrong entry.
  Done: `lib_definition()` is used by `pins_from_symbol`,
  `power_symbol_anchors` and `build_project_graph`. Test 34.

- [x] **2. sch: keep only the pins of the placed body style.**
  Sub-symbols are named `NAME_<unit>_<body style>`. The style was ignored,
  so a symbol with an alternate (De Morgan) body listed every pin twice,
  sometimes at a second position.
  Done: `(body_style N)`, or legacy `(convert N)`, selects style N and
  style 0. Test 35.

- [x] **3. sch: return JSON for malformed data.**
  `(uuid)` with no value, or a wire point with one coordinate, gave a
  Python traceback and exit code 1. `SKILL.md` promises JSON on stderr.
  Done: `main()` catches the same exception set as `query_pcb.py`. Test 36.

- [x] **4. sch: sort units as numbers in `components`.**
  Units came out as `1, 10, 11, 2`. Test 37.

- [x] **5. sch: `sheet <file name>` matches a sheet in a subfolder.**
  `sheet child.kicad_sch` found nothing for `Sheetfile`
  `sub/child.kicad_sch`, while `components --sheet` did. Test 38.

- [x] **6. pcb: read the via type KiCad writes.**
  KiCad saves `(via blind ...)`, `(via buried ...)` and `(via micro ...)`,
  and no word for a through via. The script looked for `(type blind)`, so
  every via had `via_type: null`. The test fixture used the same invented
  form.
  Done: the bare word is read, and no word is reported as `through` with
  `via_type_status: STRUCTURAL_EVIDENCE`. `references/cli.md`,
  `tests/golden.example.json` and its evidence note say so.

- [x] **7. pcb: a net named `0` is a net on a board with no net table.**
  KiCad 10 writes `(net "0")` for that net and `(net "")` for no net. The
  script treated `0` as "no net" in both formats.
  Done: `0` means unconnected only when a net table exists.

- [x] **8. pcb: `net` counts each footprint.**
  Rows were keyed by reference, so footprints that share one (`REF**`)
  became one row, and a footprint with no Reference failed the command.
  Done: rows are keyed by position in the file.

- [x] **9. pcb: `natural_key` no longer fails on a superscript digit.**
  `"²".isdigit()` is true and `int("²")` raises, so one such reference
  failed `net` for the whole board.

- [x] **10. pcb: reject a file whose root is not `(kicad_pcb`.**
  It returned an empty `BOARD_SUMMARY`. `query_sch.py` already rejected
  the same case.

- [x] **11. pcb: count `PASS` correctly when a subTest fails.**
  `tests/run_tests.py` now uses the same count as the sch-inspect runner.

- [x] **12. Close M1 task 5: `mirror y` at 90 and 270 degrees.**
  KiCad does not save this form, so no saved file can hold it. `mirror y`
  at 90 is the same placement as `mirror x` at 270, and `mirror y` at 270
  the same as `mirror x` at 90. `SCH_SYMBOL::GetOrientation()` tries the
  `mirror x` forms first and the writer saves what it returns (KiCad
  source, `master`). On KiCad 10.0 the engineer placed R907, rotated it and
  mirrored it about Y: the file holds `(at ... 90) (mirror x)`. The 19
  mirrored symbols in the project are `mirror x` at 0, 90 or 270, or
  `mirror y` at 0.
  Done: `mirror x` at 90 and 270 is checked against a KiCad 10.0.8 netlist
  in the golden tests, and test 26 asserts that the script gives the same
  pins for the equivalent `mirror y` form. `SKILL.md` no longer marks it
  `NOT_VERIFIED`.

### Check on a real project

Run on 2026-11-11 against the 2-phase buck project (KiCad 10.0, 14 sheet
instances, 455 references, 306 footprints, 797 vias), on macOS with
Python 3.15.

- Unit tests: 38 and 48 pass. Golden tests: both pass.
- sch: 2733 commands, old script against new, from the project root.
  Output is identical, and so are the project graph's groups and edges.
- pcb: 2239 commands, old script against new. Only the via type fields
  changed: all 797 vias report `through`, and the file has 797 top-level
  `via` forms with no type word.
- This project has no `lib_name`, no body style other than 1, no blind,
  buried or micro via, and no net named `0`. Tasks 1, 2 and 7, and the
  non-through types of task 6, are covered by synthetic tests only. On
  real data they are `NOT_VERIFIED`.

### Still open

- Seen and left alone, because they are design choices: a wire end that
  lands mid-wire with no junction counts as connected; same-name
  hierarchical labels in one sheet join only through a wired parent pin;
  `candidate_labels_on_same_segment` is capped at 10, not at `--limit`.

### Exit criteria

- All tasks ticked or moved to a later milestone with a reason. Met.
- A synthetic test was added before each parser fix (see
  `CONTRIBUTING.md`). Met: each new test failed on the old script.
- Unit tests pass on Windows and macOS in CI. Met: PR #27, on Linux,
  Windows and macOS.
- `version` in `.claude-plugin/plugin.json`, `VERSION` in `query_pcb.py`
  and the version in the `query_sch.py` docstring are bumped. Met: 3.3.1,
  1.1.1 and 1.1.1.

## M2: pcb-inspect 1.1 (back-side fix, KiCad 10 nets, net totals)

Status: done in v3.3.0 (PRs #24, #25 and the 1.1 release PR). Checked on one
of the two boards; the 482-footprint board was not available for this work.
Scope: `.claude/skills/pcb-inspect/` only
Source: review of `query_pcb.py` on 2026-11-10, run against two routed
KiCad 10 boards (file version 20260206): one with 306 footprints, 1599
segments, 797 vias and 133 zones, and one with 482 footprints. All 31 unit
tests passed before this work.

Goal: fix wrong pad centres on the back side, stop flagging the normal
KiCad 10 net format as unverified, and answer per-net questions without
dumping every segment.

### Tasks

Task 1 is a confirmed defect and comes first. The rest are ordered by value.

- [x] **1. Remove the extra B.Cu mirror in `board_position`.**
  `scripts/query_pcb.py:329` negates the pad's local X for a footprint on
  `B.Cu`. The saved file already stores flipped local coordinates, so the
  script mirrors twice. Evidence: on the 306-footprint board, back-side pad
  centres were compared with track ends and via centres on the same net
  (0.05 mm tolerance, pads with local X = 0 left out). Without the mirror 38
  of 45 pads matched. With the script's mirror 2 of 45 matched. Front-side
  pads matched at the same rate both ways (500 of 679).
  Effect: `pads` and `pad-distance` report wrong positions for every
  back-side part with an off-centre pad, labelled `STRUCTURAL_EVIDENCE`.
  A distance between two pads of the same footprint is still right.
  `test_pads_applies_back_layer_mirror_and_rotation` and
  `test_pad_distance_uses_rotated_back_layer_and_unusual_reference_transforms`
  encode the wrong behaviour, and the golden test only covers a front-side
  resistor at 0 degrees.
  Done when: the mirror is removed, both tests use expected values taken
  from a board saved by KiCad 10 with a back-side part at 0 and at 90
  degrees, the golden evidence file gains one back-side pad, and
  `references/cli.md` and the limitation strings no longer say "B.Cu mirror
  transform".

- [x] **2. Treat name-only nets as the normal KiCad 10 format.**
  KiCad 10 boards have no net table and store `(net "name")` on each item.
  Both test boards had 0 declared nets, so every pad, track and via reports
  `ASSIGNED_WITHOUT_DECLARATION` and `net_declaration_status: NOT_VERIFIED`
  (`scripts/query_pcb.py:167`). That is noise on every query and hides real
  `NOT_VERIFIED` results.
  Done when: a board with no net table reports `ASSIGNED` for name-only
  nets, `ASSIGNED_WITHOUT_DECLARATION` is kept only for a board that has a
  net table but is missing that entry, and `SKILL.md` and `cli.md` say so.

- [x] **3. Add per-net totals to `tracks` and `vias`.**
  Output is a list cut at `--limit`. To get total length the agent must
  raise the limit and add up segments in context.
  Done when: `tracks` also returns, over all matches and not only the
  listed ones, segment count, total length, length per layer, and the set of
  widths with a count each. `vias` returns a count per size, drill and layer
  span. The existing note that this is not routed-path length stays.

- [x] **4. Add a `zones <net>` command.**
  Zones are skipped by `scan_board`. One test board has 133. Power and
  ground questions cannot be answered without them.
  Done when: `zones <net>` returns layer, net, name, priority, outline
  bounding box, clearance and connect-pad settings, and whether saved fill
  polygons exist, with fill state marked `NOT_VERIFIED`.

- [x] **5. Add a `nets` command and board totals in `summary`.**
  There is no way to list or search net names, so the agent must already
  know the exact name, including the sheet path prefix such as
  `/Top/Power Supplies/+5VUSB`.
  Done when: `nets [--match <text>]` lists names with pad, track and via
  counts, and `summary` adds net, track, via and zone counts and the
  `Edge.Cuts` bounding box.

- [x] **6. Add `--layer` and `--radius` filters to `nearby`.**
  `nearby` ranks every footprint on both sides by origin distance.
  Done when: both filters work, and the output says which were applied.

- [x] **7. Make version and output conventions consistent.**
  `SKILL.md` says "v1.0, Stable (Scoped)" and the script docstring says
  "v0.4" (`scripts/query_pcb.py:2`). Errors go to stdout here and to stderr
  in `query_sch.py`.
  Done when: one version string is used in both files, and both scripts
  send error JSON to the same stream.

- [x] **8. Make the golden tests configurable per project.**
  `tests/test_query_pcb_golden.py` and
  `references/2phase-synchbuck-golden-evidence.md` belong to one project.
  Do this together with M1 task 8, with the same JSON format.
  Done when: expected values come from a file named by an environment
  variable, and the project-specific evidence file is moved out of the
  skill or marked as an example.

### Out of scope

- Copper continuity, clearance and DRC. A shared net stays an assignment
  lookup.
- Pad outlines and custom pad shapes. They stay `NOT_VERIFIED`.
- Zone fill correctness and stackup.
- Any write to a KiCad file.

### Exit criteria

- All tasks ticked or moved to a later milestone with a reason.
- Unit tests pass on Windows and macOS in CI.
- A synthetic test was added before each parser fix (see `CONTRIBUTING.md`).
- `version` in `.claude-plugin/plugin.json` is bumped.

## M3: sch-review 1.1 (requirements, pin coverage, rule conflicts)

Status: done, merged into `dev` in PR #23.
The real block review was the `MCU_power` sheet of the 2-phase buck project
on 2026-11-11, read by the engineer. It found that pin status comes from
`local-net`, not `pins`; step 3 was fixed.
Scope: `.claude/skills/sch-review/SKILL.md` (the skill has no script)
Source: read-through on 2026-11-10 against `.claude/rules/engineering.md`,
`.claude/rules/pdf.md` and `sch-inspect`. The skill was not run on a real
review, so these are text findings, not observed failures.

Goal: make a review check the design against its requirements and account
for every pin, and remove the places where the skill disagrees with the
rules.

### Tasks

- [x] **1. Check against the project's requirements.**
  Workflow step 1 takes function and operating range from the user or from
  assumptions. It never says to read the project's specification, so a
  review can miss "does this meet the requirement".
  Done when: step 1 says to find the specification or requirements record if
  the project has one, read the entries for the block in scope, and cite the
  requirement, decision or open-item ID in each finding it relates to. With
  no such record, the operating range is `ASSUMED` and stated.

- [x] **2. Add a pin coverage step.**
  "Floating pins" is one word in a list in step 4. Accounting for every pin
  of each IC in scope is the most mechanical check in a schematic review,
  and `sch-inspect pins` gives the data.
  Done when: the workflow has a step that lists, for each IC in scope, every
  pin as connected, marked no-connect, or unresolved, and compares
  no-connect and strap pins with the datasheet. Unresolved pins go to the
  `NOT_VERIFIED` section.

- [x] **3. Fix the NotebookLM and PDF wording.**
  Lines 44 to 47 say "Never open or read a PDF" and that NotebookLM answers
  are "used only after the user approves uploading the file". `pdf.md`
  allows reading project report PDFs, and lets an existing notebook be
  queried without asking. Approval is only for adding a source. The current
  text can make the agent ask before every query.
  Done when: the text says datasheet, schematic and PCB PDFs are not read,
  an existing notebook is queried without asking, and adding a source needs
  approval.

- [x] **4. Use one finding format.**
  `engineering.md` defines five fields. The skill's row has eight, and it
  adds a status whose value `NOT_VERIFIED` is also an evidence label, so a
  row can read `NOT_VERIFIED | NOT_VERIFIED`. The example row shows
  `Potential risk | VERIFIED` with no note on what each one rates.
  Done when: the row is the `engineering.md` format plus named extra fields,
  the status values are Confirmed defect, Potential risk and Undecided, and
  one sentence says the evidence label rates the observation and the status
  rates the conclusion.

- [x] **5. Remove the repeated read-only rule.**
  "KiCad files are read-only, propose changes, do not apply" is stated in
  Boundaries (line 20) and again in Evidence baseline (line 48).
  Done when: it is stated once. Keep the evidence labels and severity
  definitions, because the skill must work when copied alone.

- [x] **6. Say what to do for a sheet-level target.**
  The argument hint offers `sheet`, but `sch-inspect` cannot list the
  components on a sheet, so the agent has no stated way to start.
  M1 task 2 added `components --sheet`. Asking for the references or
  reading the sheet's symbol list stays as the fallback without `sch-inspect`.
  Done when: step 2 names the command for each target type (sheet,
  subsystem, reference, concern).

- [x] **7. Add the saved-file note.**
  `pcb-inspect` says the saved file may differ from the open editor. This
  skill does not.
  Done when: Boundaries says the review covers the saved files, and that a
  `.lck` file means the editor may hold unsaved changes.

- [x] **8. Add three evaluation prompts.**
  There is no test for a prompt-only skill.
  Done when: the repo has three short cases with expected behaviour: a
  block with a known defect, a block with missing constraints (should give
  `ASSUMED` and `NOT_VERIFIED`, not a pass), and a lookup-only question
  (should not trigger this skill).

### Out of scope

- A fixed checklist per topology or device family. The skill stays
  risk-based.
- ERC, simulation and measurement. They stay separate activities.

### Exit criteria

- All tasks ticked or moved to a later milestone with a reason.
- The skill still works when copied alone, without `.claude/rules/`.
- One real block review was run with the new text and read by the engineer.

## M1: sch-inspect 1.1 (net queries and contract cleanup)

Status: done in v3.2.0 (PRs #20, #21 and the 1.1 release PR). One part of
task 5 moved to a later milestone, see below.
Scope: `.claude/skills/sch-inspect/` only
Source: review of `query_sch.py` v1.0.1 on 2026-11-10, run against a real
KiCad 10 project (5 sheets, 78 symbols). All 21 unit tests passed before this
work.

Goal: let a user start from a net name or a sheet, not only from a reference
and pin, and make `SKILL.md` match what the script prints.

### Tasks

Ordered by value. Tasks 1 and 2 change daily use the most.

- [x] **1. Add a `net <name>` command.**
  Today a query can only start from a reference and pin, so "what is on
  `+5V`?" needs a known pin on that net. `CLAUDE.md` tells users to query by
  "sheet, ref, net", and the skill cannot do the last one.
  Done when: `net <name>` returns the component pins reached from every local
  label, global label, hierarchical label and power symbol with that name,
  with the same instance-aware evidence and truncation flags as `project-net`.
  A local label name that exists in several sheet instances returns one result
  per instance, not one merged net.

- [x] **2. Add a `components` command with `--sheet` and `--prefix` filters.**
  `SKILL.md` says there is no way to list or search components, so the agent
  has to ask or guess designators.
  Done when: `components --sheet <name> --prefix U` lists reference, value,
  `lib_id` and instance path, bounded by `--limit`, and the "no command to
  list" paragraph is removed from `SKILL.md`.

- [x] **3. Fix the top-level `limitations` for `project-net` and `instances`.**
  Both fall into the `summary` branch (`scripts/query_sch.py:1023`) and print
  "No electrical connectivity or pin-net verification" and "Shared sheet files
  are not expanded into unique hierarchical instances". That is wrong for
  both. `SKILL.md` works around it with "A generic limitation line in
  `project-net` output does not override its instance-aware evidence".
  Done when: each mode prints its own limitations, a test checks them, and the
  workaround sentence is deleted.

- [x] **4. Make the `verification` values in `SKILL.md` match the script.**
  The script also emits `SHEET_LOCAL_ONLY`,
  `HIERARCHICAL_INTERFACE_EVIDENCE_ONLY`,
  `PARENT_CONNECTED_PINS_GEOMETRY_ONLY` and
  `HIERARCHICAL_INSTANCE_DISCOVERY_ONLY` (`scripts/query_sch.py:1016`). The
  JSON contract section lists none of them.
  Done when: the contract lists every value the script can print, one per
  command, and a test fails if a new value is added without a doc update.

- [x] **5. Test mirror combined with 90 and 270 degree rotation.**
  `pins_from_symbol` applies the mirror before the rotation
  (`scripts/query_sch.py:287`). The two only commute at 0 and 180 degrees, and
  the tests contain no mirrored symbol. A wrong order gives silently missing
  connections. Status today: `NOT_VERIFIED`.
  Done when: fixtures cover `mirror x` and `mirror y` at 90 and 270 degrees,
  with expected pin positions taken from a file saved by KiCad 10, not from
  the script's own output.
  Result: confirmed defect, fixed. `mirror x` at 90 and 270 degrees swapped
  pins 1 and 2. Checked on a real project against a netlist exported by
  kicad-cli 10.0.8, through the golden tests. No repo fixture was added.

- [x] **6. Join a global label and a power symbol that share a name.**
  `global_nodes` and `power_nodes` are joined separately
  (`scripts/query_sch.py:868`). KiCad joins them by name.
  Done when: a fixture with global label `VBUS` on one sheet and power symbol
  `VBUS` on another reports one net, and `PWR_FLAG` still joins nothing.

- [x] **7. Detect power symbols the same way everywhere.**
  `power_symbol_anchors` uses the `(power)` flag of the library symbol, but
  `project_connections` hides power pins by the `power:` library prefix
  (`scripts/query_sch.py:823`). A power symbol kept in a project library, for
  example `0_Power:GND`, shows up as a component pin.
  Done when: both places use the `(power)` flag, with a fixture for a power
  symbol outside the `power` library.

- [x] **8. Make the golden tests configurable per project.**
  `tests/test_query_sch_golden.py` hard-codes one project's values
  (`U103`, `R506`, `+9V`, sheet names "Power State" and "MCU IOs"). In any
  other project they skip, or fail if `KICAD_GOLDEN_PROJECT` is set.
  Done when: expected values come from a small JSON file named by an
  environment variable, the README section "Tests and CI" explains the format,
  and the tests skip cleanly when the file is not set.

- [x] **9. Trim `SKILL.md` and `references/schematic-data.md`.**
  "Not netlist parity" and "use `NOT_VERIFIED`" are stated in Rules, Scope
  levels, JSON contract and Limitations, and the reference file repeats the
  scope levels and the contract.
  Done when: each rule is stated once, the reference file keeps only the
  native file structure notes, and no behaviour rule is lost. Use the
  `writing-for-agents` skill for the pass. Do this after tasks 1 to 4, since
  they change the same text.

- [x] **10. Parse each file once per query.**
  A file is read and parsed again in `read_sheet`, `local_geometry`,
  `power_symbol_anchors`, `inspect_pins` and `connected_parent_pins`, and
  `resolve_local_networks` compares every anchor with every wire. A 78-symbol
  sheet takes about 0.1 s, so this is not urgent. It will matter on sheets
  with large MCUs.
  Done when: one parse per file per run, output is byte-identical on the
  existing fixtures, and the time on a large sheet is recorded in the PR.

### Out of scope

- KiCad netlist parity. `project_net_verified` stays false.
- Bus expansion and bus entries.
- Hidden power pins and other implicit connections.
- Any write to a KiCad file.

### Moved to a later milestone

- **Task 5, `mirror y` at 90 and 270 degrees.** The fix applies the same
  rule to `mirror y`, but the test project has no such part, so it is
  `NOT_VERIFIED`. Needs a KiCad 10 saved file with a `mirror y` symbol at 90
  and at 270 degrees. `SKILL.md` tells the agent to treat those pin-net
  results as `NOT_VERIFIED` until then.
  Closed in M4 task 12: KiCad never saves that form.

### Exit criteria

- All tasks ticked or moved to a later milestone with a reason.
- Unit tests pass on Windows and macOS in CI.
- A synthetic test was added before each parser fix (see `CONTRIBUTING.md`).
- `version` in `.claude-plugin/plugin.json` and the version in the
  `query_sch.py` docstring are bumped.
