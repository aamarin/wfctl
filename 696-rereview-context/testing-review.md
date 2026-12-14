# Testing review: A brief of earlier review rounds for later reviewers

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 0c74596026df900a580d2b028833ef1647df2a5d | test plan |
| design.md | 89b71450ebfe36ac05bd887c4e4153b3da55fe35 | design |
| spec.md | 3631191c5c088f7b28ef0efeab3de18143e4962f | requirements |
| plan.md | 9c0ca3968217f23c16e8fc2f7a5eed0be929ca73 | implementation plan |
| research.md | 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17 | decisions |
| data-model.md | 55912ee57391b983a0d452c1b8bcbf8e3dba1d92 | data model |
| quickstart.md | d3dfda2380c01b6cd9f0e05f0ad33f6b70444685 | walkthrough |
| contracts/brief-file.md | 0930d66b36d22b8212c090edfb9ccfea0f3c5b0e | contract |
| contracts/review-start-output.md | 5c9cff4ab13767d4586ec0ea757a898c40fd31e9 | contract |
| contracts/dispatch-bullet.md | 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf | contract |
| issue #696 | cde2e27cfc23519edcc75a4b82ca6cdbc6a12f58 | issue |
| docs/architecture/review-brief-from-records.md | e058b1296aeb01dd574fbca96f687baa55d21271 | level-2 record |
| docs/architecture/design/696-brief-written-at-start.md | 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5 | level-3 record (proposed) |
| docs/architecture/review-covers-unreviewed-commits.md | 24c4b0e1c20ef1fa397c6e861eaf907785b28769 | record |
| docs/architecture/review-round-window.md | 289d7c59e8ba6caecca30db3f1a09892d01a08bb | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk, including
the new `spec.md` and `plan.md` ids. No area testing policy applies, since
`wfctl arch context` lists only the repo-wide `testing-policy`. `tasks.md` is
read as context and isn't graded.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of e7b98c34ce2f52bd761d2bb2a209680dcb74417a
- Context: fresh
- Rubric: every part, after the cross-references. All five cross-reference
  checks passed: each `Cases` cell, `Shows` cell, and family case names an
  existing row, each pair is listed at both ends (O1 to O24 against C1 to C23,
  with O14 escalated to E1), and the first `## Assessment`, `## Open
  clarifications`, and `## Implementation` lines come after `Completion
  criteria`. The earlier review's TR-001 to TR-011 were carried forward and
  checked against the current plan. The planned part changed in three ways since
  the earlier review: `tests/test_review_brief.py` became `tests/test_brief.py`
  in every case path, O10 and O19 were reworded for the amended FR-006, and the
  `Inputs` rows for `spec.md` and `plan.md` took their new ids. The rename
  matches `.github/scripts/changed_tests.py`, which maps `wfctl/evidence/_<name>.py`
  to `tests/test_<name>.py` and `tests/test_<name>_*.py`, and `tests/` holds no
  other `test_brief*` file. No old path name is left in the plan.

## Findings

### TR-001 · BLOCKER · fixed

- About: FR-011, O11, O16, O24, C15, C23
- Evidence: test-plan.md § Obligations O24 and § Cases C23 show the refusal
  `review start` makes when the latest run's `run.json` can't be parsed, and
  O16 and C15 say the unreadable run is run 001 with a readable run 002 on disk.
  The rename and the FR-006 rewording leave those rows as they were.
- Why it matters: a start that read the latest run through the lenient
  `earlier_runs` would fail C23.
- Response: fixed by O24, C23, and the restated O16 and C15. The narrower gap
  C23 leaves is TR-011.

### TR-002 · MAJOR · open

- About: O12, O13, C12, C13, P11
- Evidence: contracts/dispatch-bullet.md says the report "then says whether
  the reviewer read the brief, on a line `Brief: read` or `Brief: not read` or
  `Brief: none`", and gives no place for the line. `_review.judge` counts a
  report only when its last non-blank line is the verdict. test-plan.md §
  Failure families gives P11 to C12 and C13, and § Cases C12 still reads "the
  dispatch bullets include reading the brief and reporting it", with C13 a
  walkthrough that ends at "read both reports". Neither runs `wfctl review
  check` on a report that carries the line. These rows are unchanged since the
  earlier review.
- Why it matters: a bullet worded so the `Brief:` line follows the verdict
  yields reports that read `no verdict at the end`, and the run never
  completes. Every case in the plan would still pass, since none of them
  judges such a report.
- Response: add a case, in `tests/test_review.py` or beside C12, that a report
  with each of the three `Brief:` values, placed where the bullet says to put
  it, counts under `judge`, and have C12 assert the bullet names that place.
  Have the walkthrough in C13 end with `wfctl review check` and record that
  both reports counted.

### TR-003 · MAJOR · open

- About: O1, O7, C1, C7
- Evidence: test-plan.md § Obligations O1 says a first run writes "no
  `earlier` line", and C1 is `tests/test_review.py`, which calls `start`.
  The `earlier` line is printed by `wfctl/cli.py`, not by `start`, so C1 can't
  observe its absence. C7 is the one case in `tests/test_review_cli.py`, and
  plan.md's phase 2 says "the CLI still passes no reader until #1159's format is
  agreed", so a test through the CLI can't produce `2 findings (1 applied, 1
  rejected)` without a seam the plan doesn't name. contracts/review-start-output.md
  also says "A run that's up to date, or covered by a sign-off, writes no run, so
  it prints no `earlier` line", and spec US1 Independent Test expects the
  `earlier` line on the real second run. No case in the plan shows either
  through the CLI. O1, O7, C1, and C7 are unchanged.
- Why it matters: a CLI that printed the line for a first run, for an
  up-to-date group, or never on the real default path would pass every unit
  case, since those never read the CLI's output.
- Response: give O1's "no `earlier` line" and the contract's two no-line paths
  a case at the CLI level. Add a CLI case for the default path on this branch:
  a second run prints `earlier: run 001 · findings unrecorded · brief.md`
  after the `reports` line. Say in C7 how a recorded finding reaches the CLI
  (a named seam the test patches), or move the counts check to the level
  that can reach it and keep C7 for the printing.

### TR-004 · MAJOR · open

- About: O2, O6, SC-001
- Evidence: spec.md SC-001 reads "all reviewers read byte-identical brief
  text, and a test shows it", and contracts/brief-file.md rule 8 says "The same
  inputs give the same bytes, so two builds from the same records hash the same."
  research.md R-009 and quickstart.md step 5 say the `sha256` matches
  `sha256sum brief.md`. test-plan.md § Obligations O2 says `run.json` names
  "its content hash" and C2 "naming its hash". No case builds the brief twice
  from the same records, and none compares the field to the file's bytes. O2
  and C2 are unchanged.
- Why it matters: a hash taken over the text before its trailing newline, or a
  brief carrying a timestamp or an unordered mapping, passes C2 and C6 while
  breaking the property the decision record exists to give.
- Response: state in O2 that the field equals the SHA-256 of `brief.md`'s
  bytes, and add a case that two builds from the same inputs give equal bytes
  and that the field matches the file.

### TR-005 · MAJOR · open

- About: O4, C4, SC-003
- Evidence: spec.md SC-003 asks for "a test seeded with marker strings in
  both" the run's own reports and an earlier run's raw reports. test-plan.md
  § Obligations O4 and C4 repeat both halves. `start` creates the new run's
  folder with `mkdir` and writes the brief before any reviewer exists, so the
  current run has no report to seed, and a start that finds a numbered folder
  taken moves to the next number. O4 and C4 are unchanged.
- Why it matters: the current-run half of C4 is true by construction and
  can't fail, so the plan reads as showing FR-008 in full while only the
  earlier-reports half is tested.
- Response: say in C4 how the current run's text could reach the brief and how
  the test seeds it, or restate O4 for what a test can show: markers in an
  earlier run's reports, in its `run.json` free text such as an unavailable
  reason, and in the earlier runs' `<id>.md` files never appear in `brief.md`.

### TR-006 · MAJOR · open

- About: O5, O23, C5, C22, P3
- Evidence: design.md Level 1 consequence 1 says "'Unrecorded' and 'zero' are
  different values", and contracts/review-start-output.md says `0 findings`
  "only when every run was recorded with none", and contracts/brief-file.md
  has a `run <NNN> · no findings` entry. test-plan.md C5 still shows only the
  unrecorded side. C22 is still "the earlier line for each contract example",
  which is the four example lines, and those don't contain `runs 001, 003`,
  `not completed: 002, 004`, `findings unrecorded for runs 002, 004`,
  `0 findings`, or the disposition order from R-007. C5 and C22 are unchanged.
- Why it matters: an implementation that reads a recorded run with no findings
  as unrecorded, or the reverse, passes C5 and C22, and the line's
  gap, plural, and ordering rules are never shown.
- Response: add a case for a run recorded with an empty finding tuple, in the
  brief and on the line, and widen C22 to every row of the contract's parts
  table, including a gap in run numbers and a run list longer than one range.

### TR-007 · MAJOR · open

- About: O16, C15, P10
- Evidence: test-plan.md § Failure families gives P10 to C11, C15, and C20,
  and C15 is "an unreadable run.json in run 001, with a readable run 002 on
  disk". spec.md Clarifications Q1 says "can't be read or parsed". research.md
  R-003 catches only the `ReviewError` that `_read_json` raises, which covers
  unparsable text and a non-object value. A parseable object with `commits`
  that isn't a list, `reviewers` entries that aren't objects, or a non-string
  `completed_at` is neither, and O16 and C15 still name only a run that "can't
  be read or parsed".
- Why it matters: the brief promises to refuse nothing, and a hand-edited
  earlier `run.json` of the right JSON type and the wrong shape would raise
  from the builder and refuse the run, which no case would catch.
- Response: have C15 cover an unparsable file, a non-object, and a parseable
  object of the wrong shape, and say which of them reads `unreadable` (the
  spec's "read or parsed" supports all three).

### TR-008 · MINOR · open

- About: O9, O10, O8, C8, C9, C10
- Evidence: contracts/brief-file.md rule 4 marks a correcting commit
  `(in this run)`, `(earlier)`, or `(rewritten)`, and R-006 counts a commit as
  rewritten when it isn't an ancestor of the head or doesn't exist. test-plan.md
  C9 shows only a commit dropped by a rebase. data-model.md lists an earlier
  run's reviewers as those whose `state` is `expected`, and test-plan.md has no
  case with an earlier run that holds an unavailable reviewer. These rows are
  unchanged.
- Why it matters: a marker that read `(rewritten)` for every commit outside
  this run, or a brief listing an unavailable reviewer as expected, would pass.
- Response: extend C9 or C10 to the three markers and the missing-object case,
  and C8 to an earlier run with an unavailable reviewer.

### TR-009 · MINOR · open

- About: O12, C12, FR-016
- Evidence: spec.md FR-016 says the fan-out skill "keeps handing each reviewer
  only its id and the reports folder", and O12 cites FR-016. test-plan.md C12
  asserts that the bullets "include reading the brief and reporting it".
  `tests/test_review_fanout_skill.py` already asserts "give each one only two
  values: its id and the reports folder", but the plan doesn't name it.
  contracts/dispatch-bullet.md says the test checks the three `Brief:` values.
  O12 and C12 are unchanged.
- Why it matters: the invariant is held only by a test the plan doesn't rely
  on, so an edit that rewrote it would read as covered, and C12 doesn't pin
  the three values.
- Response: list the existing test as a `reused` case for FR-016 and have C12
  assert the three values.

### TR-010 · MINOR · open

- About: SC-005, O3, C3
- Evidence: spec.md SC-005 has no obligation row, and test-plan.md §
  Assumptions explains the gap in prose. O3 and C3 compare a run's `commits`
  and `reviewers` "with and without a brief", but start has no switch that
  turns the brief off, and C3 is marked `Fails before: yes`. Unchanged.
- Why it matters: a reader of the obligations table can't see that SC-005 is
  deliberately unshown, and a C3 that only compares a run with the values
  `commit_range` returns would pass before the change.
- Response: add a `withdrawn` row for SC-005 with its reason (#1038's replay),
  and say in C3 what it compares against and which assertion fails before.

### TR-011 · MINOR · open

- About: O24, C23
- Evidence: test-plan.md § Cases C23 triggers the refusal with "an unparsable
  run.json in the latest run", and O24 says "can't be parsed". In
  `wfctl/_review.py`, `latest_run` also raises `ReviewError` when the latest
  `run.json` parses to something that isn't an object (`_read_json`) or has no
  string `head`. spec.md FR-011 says the refusal "when the latest run's
  `run.json` can't be read" stays as it is, and Clarifications Q1 says "can't be
  read or parsed". Unchanged.
- Why it matters: this narrower gap is what TR-001's fix leaves. A start that
  reads the latest run through a reader that tolerates a missing `head` or a
  non-object value would pass C23, and the run would be numbered from a
  record the start never validated.
- Response: have C23 cover the three shapes, unparsable, non-object, and an
  object with no `head`, each in the latest run, or state in O24 why the
  unparsable one stands for the rest.

### TR-012 · MINOR · open

- About: O10, O19, C10, C18, FR-006
- Evidence: spec.md FR-006 now has three outcomes: `no earlier finding` "when
  every earlier run's findings were recorded", `no recorded finding` "when some
  weren't", and one line instead of the list "when no earlier run's findings
  were recorded". test-plan.md § Obligations O19 says a commit reads `no
  recorded finding` "when any earlier run's findings are unrecorded, and the
  commit list is one fixed line when no earlier run's findings were recorded".
  "Any unrecorded" includes the none-recorded state, so O19 gives two outcomes
  for that one input. C18 shows both in one case ("commits read no recorded
  finding beside an unrecorded run, and one fixed line when no run was
  recorded") and doesn't name the sentence, which contracts/brief-file.md rule
  5 fixes as `Findings are unrecorded for every earlier run, so no commit here
  is matched to a finding.` Neither row says whether an unreadable earlier run or
  a run recorded with no findings counts as recorded for this rule.
- Why it matters: a builder that printed any single line when none were
  recorded, or that read a run recorded with no findings as unrecorded and so
  gave `no recorded finding` where FR-006 gives `no earlier finding`, would
  pass C10 and C18 as written. This is the default output on this branch, since
  every earlier run reads unrecorded until #1159 ships.
- Response: restate O19 as "some, but not all" for `no recorded finding` and
  "none" for the fixed line. Give the none-recorded case its own case that
  asserts the contract's sentence and no per-commit lines. Say in C10 or C18
  that an unreadable run counts as unrecorded and a run recorded with no
  findings counts as recorded.

## Disagreements

None. Two notes, neither a gap. The plan cites
`docs/architecture/design/696-brief-written-at-start.md` as a source for O2,
O6, and O11, and that record is `proposed`. FR-010 and FR-011 state the same
outcomes, so no obligation depends on the record alone. Second, `tasks.md`
already carries a task for most of TR-002 to TR-007 and TR-011 (T009 and T011
for TR-004, T013 for TR-005, T007 and T008 for TR-006, T003 for TR-007, T016
for TR-011, T022 for TR-003, T036 for TR-002). The reviewer reads the plan, and
`test-plan.md` doesn't name those cases, so each finding stays open until the
plan carries them. C23's `Fails before` cell is empty, which is right for a
case that pins a refusal `start` makes today.
