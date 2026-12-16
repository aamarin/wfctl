# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 9c0ca3968217f23c16e8fc2f7a5eed0be929ca73 | technical strategy |
| spec.md | 3631191c5c088f7b28ef0efeab3de18143e4962f | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 89b71450ebfe36ac05bd887c4e4153b3da55fe35 | design-record index |
| docs/architecture/design/696-brief-written-at-start.md | 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5 | design record |
| docs/architecture/review-brief-from-records.md | e058b1296aeb01dd574fbca96f687baa55d21271 | accepted decision in force |
| docs/architecture/review-covers-unreviewed-commits.md | 24c4b0e1c20ef1fa397c6e861eaf907785b28769 | accepted decision in force |
| research.md | 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17 | planning evidence |
| data-model.md | 55912ee57391b983a0d452c1b8bcbf8e3dba1d92 | planning evidence |
| quickstart.md | d3dfda2380c01b6cd9f0e05f0ad33f6b70444685 | planning evidence |
| contracts/brief-file.md | 0930d66b36d22b8212c090edfb9ccfea0f3c5b0e | contract |
| contracts/review-start-output.md | 5c9cff4ab13767d4586ec0ea757a898c40fd31e9 | contract |
| contracts/dispatch-bullet.md | 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf | contract |
| test-plan.md | b3ef8691126e73900bbfe1f30b92d04b3ad96fa5 | test plan |
| testing-review.md | 830f7e813ccc0449402e960e6ab7d94f18bcc210 | testing review |
| plan-review.plan.md | 61afe7bcabb2be4229ffc88f1a9a5ffd72d006d9 | base of this re-review |

## Review scope

- Re-review: the plan copy hashes to `61afe7bc…`, the `plan.md` identity the
  earlier report recorded, so this review diffed it against `plan.md`.
- Changed in `plan.md`: the `tests/` tree and the Structure Decision now name
  `tests/test_brief.py` instead of `tests/test_review_brief.py`, with the
  `changed_tests.py` rule as the reason. Reviewed together with
  `§Source Code` and the test plan's case paths, which name the same file.
- Changed since the earlier report, each re-read in full and the whole of
  `plan.md` reviewed against it: `spec.md` (FR-006 amended during analyze),
  `test-plan.md` (Inputs rows, case paths, O10 and O19), and
  `testing-review.md` (rewritten by a fresh testing reviewer, which is
  expected on every review). Every other row's identity matches the earlier
  report.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification.
- Conditional lenses: security and reliability applied in part, as in the
  earlier report. The brief carries text the coordinating agent wrote into a
  file other agents read (PR-013), and the reliability half applies to the
  start lock and the lenient reads of earlier runs (PR-014, PR-018). The brief
  gates nothing and holds no secret.
- Design records: 1 listed in design.md,
  `docs/architecture/design/696-brief-written-at-start.md`, status `proposed`.
  The level-2 records `review-brief-from-records.md` and
  `review-covers-unreviewed-commits.md` were read as the accepted decisions in
  force the plan cites. All three are unchanged.
- Existing code inspected, only to check claims: `.github/scripts/changed_tests.py`
  rule for `_<name>.py` (PR-015),
  `wfctl/agents/skills/fanning-out-code-review/SKILL.md` and
  `tests/test_review_fanout_skill.py` after the merge of `origin/main` (PR-017),
  and `wfctl/_review.py` (`latest_run`, `reviewed_commits`, `_tally_round`,
  `start` still present, file still 2,407 lines).
- #1174 has merged: `73cc47e7 Merge pull request #1174` is on `origin/main`
  and in this branch. The earlier report's note that this couldn't be checked
  no longer applies, and R-011's "hasn't merged" is now stale (PR-017).
- Testing review: TR-001 is fixed, so PR-001 stays fixed. TR-002 to TR-011
  stay carried as PR-002 to PR-010 and PR-018, and the new TR-012 is carried as
  PR-019, each at the priority the testing review gave it. None is reported
  again under this review's own IDs.
- `tasks.md` and `checklists/analysis-report.md` were present and not graded.
- Constitution: `.specify/memory/constitution.md` is absent, and the review
  went on without it.
- Reviewers: the lenses above, run in sequence by one agent.
- Plan copy not made: the worktree guard refused the `cp` of `plan.md` to
  `plan-review.plan.md`, so the copy still holds the earlier base `61afe7bc…`,
  and the next run will find it doesn't match this report's `plan.md` row.

## Summary

BLOCKER: 0
MAJOR: 6
MINOR: 11

No BLOCKER findings identified in this review. Two earlier findings are fixed
since the earlier report: PR-011, since FR-006 now states R-005's rule with
the `no recorded finding` label and the one-line case, and PR-015, since the
test file is now `tests/test_brief.py`, which `changed_tests.py` selects for
`_brief.py`. One new finding from this review, PR-020: spec and plan prose the
amendment and the rename left behind. One new carried finding, PR-019 from
TR-012, about O19's overlapping outcomes. PR-017 narrows: #1174 merged without
adding a bullet, so only the second count of six remains. The six MAJOR
findings are all verification gaps carried from the testing review.

## Findings

### PR-001: TR-001, the latest run's refusal has no case

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §FR-011`: the refusal when the latest run's `run.json` can't be
    read stays as it is
  - `test-plan.md § Obligations` O24 and `§ Cases` C23; O16 and C15 name run
    001 as the unreadable run with a readable run 002 on disk
  - `testing-review.md` TR-001, status fixed
- Finding: Carried from TR-001. O24 and C23 supply the obligation and case the
  earlier test plan lacked. Unchanged since the earlier report.
- Why it matters: A start that read every run through the lenient
  `earlier_runs` would now fail C23.
- Suggested response: Fixed. The narrower gap left is PR-018.
- Corroborated by: testing review (TR-001)

### PR-002: TR-002, a report with the `Brief:` line is never judged

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/dispatch-bullet.md`: `Brief: read`, `Brief: not read`, or
    `Brief: none`, with no place given for the line
  - `wfctl/agents/skills/fanning-out-code-review/SKILL.md` Step 2: "its last
    line is the verdict"
  - `test-plan.md § Cases` C12 and C13
  - `testing-review.md` TR-002
- Finding: Carried from TR-002. No case shows a report carrying the `Brief:`
  line still counts.
- Why it matters: A bullet worded so the line follows the verdict makes every
  report read as having no verdict at its end, and the run never completes.
- Suggested response: As TR-002 says.
- Corroborated by: testing review (TR-002)

### PR-003: TR-003, the `earlier` line's absence and the default path sit below the CLI

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O1 and `§ Cases` C1, C7
  - `plan.md §Phases of implementation` 2: "The CLI still passes no reader"
  - `contracts/review-start-output.md`: an up-to-date or signed-off run prints
    no `earlier` line
  - `testing-review.md` TR-003
- Finding: Carried from TR-003.
- Why it matters: A CLI that printed the line for a first run, for an
  up-to-date group, or never on the default path would pass every unit case.
- Suggested response: As TR-003 says.
- Corroborated by: testing review (TR-003)

### PR-004: TR-004, the content hash and byte-identical output have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-001`; `contracts/brief-file.md` rule 8; `research.md §R-009`
  - `test-plan.md § Obligations` O2, `§ Cases` C2
  - `testing-review.md` TR-004
- Finding: Carried from TR-004.
- Why it matters: A hash over the text before its newline, or a brief carrying
  a timestamp, passes C2 and C6 and breaks the property the design record gives.
- Suggested response: As TR-004 says.
- Corroborated by: testing review (TR-004)

### PR-005: TR-005, the current-run half of C4 can't fail

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-003`
  - `test-plan.md § Obligations` O4, `§ Cases` C4
  - `testing-review.md` TR-005
- Finding: Carried from TR-005.
- Why it matters: The plan reads as showing FR-008 in full while only the
  earlier-reports half is tested.
- Suggested response: As TR-005 says.
- Corroborated by: testing review (TR-005)

### PR-006: TR-006, a run recorded with no findings is never shown

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `design.md §Level-1 consequences for level 3` 1
  - `contracts/review-start-output.md` parts table; `contracts/brief-file.md`
    `run <NNN> · no findings`
  - `test-plan.md § Cases` C5, C22
  - `testing-review.md` TR-006
- Finding: Carried from TR-006.
- Why it matters: An implementation that confuses an empty finding tuple with
  an unrecorded run passes C5 and C22.
- Suggested response: As TR-006 says.
- Corroborated by: testing review (TR-006)

### PR-007: TR-007, a parseable `run.json` of the wrong shape isn't covered

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` Clarifications Q1: "can't be read or parsed"
  - `research.md §R-003`: catches only the `ReviewError` `_read_json` raises
  - `test-plan.md § Cases` C15
  - `testing-review.md` TR-007
- Finding: Carried from TR-007.
- Why it matters: The builder would raise inside the start lock after the round
  is tallied and the folder taken, and refuse the run, which FR-011 rules out.
- Suggested response: As TR-007 says, and say in R-003 which shapes read as
  `unreadable`.
- Corroborated by: testing review (TR-007)

### PR-008: TR-008, two `corrected by` markers and an unavailable reviewer have no case

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/brief-file.md` rule 4; `research.md §R-006`;
    `data-model.md §EarlierRun`
  - `test-plan.md § Cases` C8, C9, C10
  - `testing-review.md` TR-008
- Finding: Carried from TR-008.
- Why it matters: A marker that read `(rewritten)` for every commit outside the
  run, or a brief listing an unavailable reviewer as expected, would pass.
- Suggested response: As TR-008 says.
- Corroborated by: testing review (TR-008)

### PR-009: TR-009, FR-016 relies on an unnamed existing test

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-016`; `contracts/dispatch-bullet.md`
  - `test-plan.md § Obligations` O12, `§ Cases` C12
  - `testing-review.md` TR-009
- Finding: Carried from TR-009.
- Why it matters: An edit that rewrote the two-value hand-off would read as
  covered, and C12 doesn't pin the three `Brief:` values.
- Suggested response: As TR-009 says.
- Corroborated by: testing review (TR-009)

### PR-010: TR-010, SC-005 has no row and C3 names no comparison

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-005`
  - `test-plan.md § Obligations` O3, `§ Cases` C3, `§ Assumptions`
  - `testing-review.md` TR-010
- Finding: Carried from TR-010.
- Why it matters: A reader can't see that SC-005 is deliberately unshown, and
  C3 has no switch that turns the brief off to compare against.
- Suggested response: As TR-010 says.
- Corroborated by: testing review (TR-010)

### PR-011: FR-006 lists every commit, and R-005 drops the list on every run this branch writes

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-006`, amended: a commit reads as correcting a named finding,
    as `no earlier finding` when every earlier run's findings were recorded,
    or as `no recorded finding` when some weren't, and the brief says so in
    one line when none were
  - `research.md §R-005` and `contracts/brief-file.md` rule 5 state the same
    rule
  - `test-plan.md § Obligations` O10 and O19 now both cite the amended FR-006
- Finding: The spec now states R-005's rule, including the third label and the
  one-line case, so the spec, research, and contract agree. User Story 2
  scenario 2 has only recorded run 001 and still reads correctly. The story's
  lead paragraph keeps the old two-way wording, which PR-020 covers.
- Why it matters: The MUST the code could never meet is gone.
- Suggested response: Fixed by the FR-006 amendment.
- Corroborated by: requirements and traceability

### PR-012: Three shapes the brief and the line need are left to the implementer

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/brief-file.md` rule 3: no `## Findings` entry for an unreadable
    run
  - `contracts/review-start-output.md` example 4: an unreadable run counted
    under `findings unrecorded`
  - `research.md §R-007` 1: no form for a range and a gap together
  - `contracts/brief-file.md` heading `on <branch>`, while `_review.start`
    takes `branch: str | None = None`
- Finding: Unchanged, since none of those inputs changed. Each gap has more than
  one reasonable reading.
- Why it matters: C14 and C22 assert against the contract, so two implementers
  would write different bytes and different tests.
- Suggested response: Add one line to each contract for the unreadable run in
  `## Findings` and for a mixed run list, and say where the branch name comes
  from and what the heading reads without one.
- Corroborated by: adversarial implementation

### PR-013: Only three finding-record fields are framed, and only two line breaks are folded

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md §R-008`: quoted fields only, `\n` and `\r` folded, `"`
    escaped
  - `contracts/brief-file.md` shape: `<F-id>`, `<path>`, `<priority>`,
    `<disposition>`, `<issue>` unquoted
  - `data-model.md §RunFindings and Finding`: those are free strings
  - `test-plan.md § Cases` C19 seeds a reason only
- Finding: Unchanged. An unquoted `path` holding a newline could start a
  section that reads as wfctl's own, other `str.splitlines` breaks pass
  through, and a trailing `\` escapes the closing quote.
- Why it matters: The framing paragraph is the brief's only guard on text
  another agent wrote. Inert until #1159's reader is wired in.
- Suggested response: Apply the one-line rule to every string from a finding
  record, fold every `str.splitlines` break, and escape `\` before `"`, or
  validate the token fields. Have C19 seed a `path` too.
- Corroborated by: security and reliability, adversarial implementation

### PR-014: The lenient read covers `start` only, and the run's note still meets a broken earlier record

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `research.md §R-003` rationale: "one broken earlier record shouldn't stop a
    review of new commits"
  - `wfctl/_review.py` `reviewed_commits`: reads every `runs/*/run.json`
    through `_read_json`, which raises
  - `wfctl/_review_notes.py` `unlisted` and `wfctl/cli.py`
    `_note_covers_only_reviewed`
- Finding: Unchanged. The new run starts, but `review check` writes no review
  note while an earlier record is broken.
- Why it matters: An implementer may make `reviewed_commits` lenient to make the
  promise true, which changes what CI counts as reviewed.
- Suggested response: Say in R-003 that the leniency is scoped to `start` and
  the brief, and that the strict readers stay.
- Corroborated by: architecture and boundaries

### PR-015: The new test file's name doesn't match the module for a light verify

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Project Structure`: the tree and the Structure Decision now name
    `tests/test_brief.py`
  - `.github/scripts/changed_tests.py`: `wfctl/<path>/_<name>.py` selects
    `tests/test_<name>.py` and `tests/test_<name>_*.py`
  - `test-plan.md § Cases`: every builder case now names `tests/test_brief.py`
- Finding: The file name now matches the module, and the plan's stated reason
  is true.
- Why it matters: A review fix touching only `_brief.py` now runs the builder's
  tests on a light verify.
- Suggested response: Fixed by the rename.
- Corroborated by: architecture and boundaries

### PR-016: The walkthrough expects a line the contract doesn't print, and spends real rounds

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `quickstart.md` steps 2 and 3: run 001 never completes, and step 3 expects
    `earlier: run 001 · findings unrecorded · brief.md`
  - `contracts/review-start-output.md` parts table: `none completed` unless
    every readable run completed
  - `quickstart.md` step 1: "use the install line its handoff names"
  - `wfctl/_review.py` `_tally_round`
- Finding: Unchanged. Step 3's expected line omits `none completed`, and the
  walkthrough spends rounds of the branch's cap.
- Why it matters: C13 is the one check of User Story 3 on an installed tree.
- Suggested response: Complete run 001 with `wfctl review check code`, or expect
  `none completed`. Name the install command and the branch.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-017: The dispatch-count edit names one of the skill's two counts

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `contracts/dispatch-bullet.md`: only "Every dispatch instruction carries
    these six" changes to seven
  - `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, after the merge of
    #1174: the lead-in still says six over six bullets, and "A reviewer on
    another model" step 1 still says "with the six instructions above"
  - `tests/test_review_fanout_skill.py`
    `test_the_dispatch_list_requires_the_coverage_the_clean_row_reproduces`:
    its number words go up to `seven`, which the new bullet reaches
  - `research.md §R-011`: "#1174 ... hasn't merged", now stale, since
    `73cc47e7` merged it
- Finding: Narrowed. #1174 merged without adding a bullet, so the earlier
  concern about eight bullets and a `KeyError` in the test no longer applies.
  The contract still leaves the second count at six, so a Codex prompt built
  by that step reads "six" above seven bullets. R-011's conditional now has a
  settled branch: the bullet goes on #1174's version.
- Why it matters: The Codex reviewer is the one US3 scenario 2 names, and its
  prompt is the one with the stale count. The existing test checks only the
  lead-in, so nothing catches it.
- Suggested response: Name both counts in the contract, or reword the second
  as "the instructions above". Update R-011 to say #1174 has merged.
- Corroborated by: adversarial implementation

### PR-018: TR-011, C23 triggers the latest-run refusal with unparsable JSON only

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-011` and Clarifications Q1
  - `test-plan.md § Obligations` O24 and `§ Cases` C23
  - `wfctl/_review.py` `latest_run` and `_read_json`
  - `testing-review.md` TR-011
- Finding: Carried from TR-011.
- Why it matters: A start that tolerated a non-object or a missing `head` in
  the latest run would pass C23.
- Suggested response: As TR-011 says.
- Corroborated by: testing review (TR-011)

### PR-019: TR-012, O19 gives two outcomes for the none-recorded input

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-006`, amended: three outcomes for every, some, and no earlier
    run recorded
  - `test-plan.md § Obligations` O19: `no recorded finding` "when any earlier
    run's findings are unrecorded", and the fixed line when none were
  - `test-plan.md § Cases` C18, which shows both in one case and doesn't name
    the sentence in `contracts/brief-file.md` rule 5
  - `testing-review.md` TR-012
- Finding: Carried from TR-012. "Any unrecorded" includes the none-recorded
  state, and neither O19 nor C18 says how an unreadable run or a run recorded
  with no findings counts for the rule.
- Why it matters: The none-recorded path is the default output on this branch,
  and a builder printing any single line there would pass C18.
- Suggested response: As TR-012 says.
- Corroborated by: testing review (TR-012); this review confirmed the FR-006
  and O19 wording

### PR-020: Spec and plan prose the FR-006 amendment and the test rename left behind

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` User Story 2, lead paragraph: "The brief lists each of the
    current run's commits as correcting a named finding or as having no
    earlier finding", with neither the `no recorded finding` label nor the
    one-line case FR-006 now gives
  - `spec.md §Validation Strategy`: "New unit tests in `tests/test_review.py`
    and `tests/test_review_cli.py` for FR-001 to FR-014", while `plan.md`
    and `test-plan.md` put the builder cases in `tests/test_brief.py`
  - `plan.md §Project Structure`, Structure Decision: "`test-plan.md` listed
    every unit case under `tests/test_review.py`", which the current test plan
    no longer does
- Finding: Three sentences still describe the state before the amendment and
  the rename. None of them is a requirement, and FR-006 and the case table are
  where an implementer reads the rule and the paths.
- Why it matters: A reader who takes the story's lead paragraph as the
  behavior writes the two-way list that FR-007 rules out, and `analyze` or a
  PR reviewer comparing the spec's validation list with the tests finds a file
  it doesn't name.
- Suggested response: Align the User Story 2 lead with FR-006, add
  `tests/test_brief.py` to the Validation Strategy, and drop or past-tense the
  Structure Decision's sentence about the earlier test plan.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary; data-model.md §The `brief` field | covered; PR-003 |
| FR-002 | research.md §R-002; data-model.md §Files | covered |
| FR-003 | data-model.md §The `brief` field | covered; PR-004 |
| FR-004 | contracts/brief-file.md rule 2; data-model.md §EarlierRun | covered; PR-008 |
| FR-005 | data-model.md §RunFindings and Finding; research.md §R-004 | provisional on #1159 (E1) |
| FR-006 | research.md §R-005; contracts/brief-file.md rule 5 | covered; PR-019, PR-020 |
| FR-007 | data-model.md §RunFindings; research.md §R-005 | covered; PR-006 |
| FR-008 | contracts/brief-file.md rule 7 | covered; PR-005 |
| FR-009 | plan.md §Constitution Check; research.md §R-003 | covered; PR-010 |
| FR-010 | data-model.md §Lifecycle | covered |
| FR-011 | research.md §R-003, §R-004 | covered; PR-007, PR-014, PR-018 |
| FR-012 | contracts/review-start-output.md; research.md §R-007 | covered; PR-003, PR-012 |
| FR-013 | contracts/brief-file.md rule 1; research.md §R-008 | covered; PR-013 |
| FR-014 | research.md §R-006; contracts/brief-file.md rule 4 | covered; PR-008 |
| FR-015 | contracts/dispatch-bullet.md; research.md §R-011 | covered; PR-002, PR-017 |
| FR-016 | contracts/dispatch-bullet.md | covered; PR-009 |
| SC-001 | research.md §R-009 | PR-004 |
| SC-002 | plan.md §Constitution Check | PR-010 |
| SC-003 | contracts/brief-file.md rule 7 | PR-005 |
| SC-004 | research.md §R-005, §R-007 | covered; PR-006 |
| SC-005 | research.md §R-010 | deferred to #1038; PR-010 |

## Assumptions challenged

- #1159's records will be readable from the state dir with no network call.
  Stated in `spec.md § Assumptions`, and not verifiable until #1159 settles a
  format. The plan isolates it behind `FindingReader`.
- The fan-out skill edit goes on top of #1174's version. Now true: #1174 merged,
  and it left the dispatch list at six bullets.
- `wfctl measure` and `review check` don't read `brief.md`, `check` keeps the
  `brief` field, and the new module needs no baseline line. Checked in earlier
  reviews, and the inputs those checks rest on are unchanged.
- The design record the plan builds on, `696-brief-written-at-start.md`, is
  `proposed`. Its decision is restated as FR-002, FR-003, and FR-010, so no
  part of the plan rests on it alone.
- A folder holding only `brief.md` after an interrupted start is passed over.
  Checked in the earlier review against `_run_numbers` and `latest_run`.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `research.md §R-002` orders the writes so a crash leaves a folder that every
  existing reader already passes over.
- `data-model.md §RunFindings` keeps an empty finding tuple and `None` as
  different values, which FR-007 and SC-004 depend on.
- The builder takes plain values and runs no git and reads no file
  (`research.md §R-001`), so #1159's reader plugs in without touching it.
- The FR-006 amendment moved R-005's rule into the spec rather than bending the
  contract to the old wording, so the spec, research, and contract now say one
  thing.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
