# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 09c301a3dcc521470a965b73c731f33bbac88c09 | technical strategy |
| spec.md | 754feb5c440ca5a8abbcea63809c5cd1c239094a | requirements |
| .specify/memory/constitution.md | absent | constitution |
| research.md | f7c9ff6a787af2f5cde429db88412558af688998 | planning evidence |
| data-model.md | a3aa56f725407765c82dd5323fef8a507823424a | planning evidence |
| quickstart.md | b1ef2a3d8aed2b1844d59738ffbc2569e6128108 | planning evidence |
| contracts/pre-open-output.md | 12629b7e2121274b98d7a8cd4cdee21821fa9b67 | output contract |
| design.md | 50630ccccec293a75dae756608099eb9506f1115 | design-record index |
| test-plan.md | 64e9216c1f25d55db5ae2cac79a09aef00577eaa | test plan |
| docs/architecture/design/810-import-check-existing-flags.md | c2257b2682014c3271565237e7e396707f4c2643 | design record (level 3) |
| docs/architecture/pre-open-runs-trunk-import-check.md | 792eb1a3fc79d706bae42530062eaac1e9d1f95c | design record (level 2) |
| docs/architecture/pre-open-is-pipeline-step.md | 22bedbe218688f2b2ce2f3662746c6b16421d54e | design record (level 2) |
| plan-review.plan.md | 09c301a3dcc521470a965b73c731f33bbac88c09 | base of this re-review |

## Review scope

- Re-review: the earlier report exists, and the plan copy's identity equals
  its `plan.md` row. `git diff --no-index` of the copy against `plan.md`
  prints nothing, so `plan.md` is unchanged.
- Changed since the earlier report: `spec.md`, `research.md`,
  `quickstart.md`, and `contracts/pre-open-output.md` no longer match their
  earlier rows, and `test-plan.md` was refined. Each was re-read in full, and
  the whole of `plan.md` was reviewed against it. `data-model.md`,
  `design.md`, and the three design records match their earlier rows.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the verification lens run
  over `test-plan.md` against the spec)
- Conditional lenses: security and reliability applied. The change executes a
  script read from a git ref, draws the line between the branch's copy (which
  the agent can edit) and the trunk's copy, and prints branch-authored text to
  the person's terminal
- Existing code inspected, on `main`: `wfctl/evidence/_pre_open.py`
  (`assess`, `_Git`, `run_checks`, top-level imports), `wfctl/_verify.py`
  (`code_identity`), `wfctl/_record_gate.py` (top-level imports),
  `wfctl/evidence/__init__.py` (top-level imports), `wfctl/_review_gate.py`
  (where `_record_gate` loads), and every occurrence of `check_imports.py`
  under `wfctl/`
- Experiments run: `git ls-tree main -- no/such/file` (exit 0, no output)
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 5

No BLOCKER findings identified in this review. All eight earlier findings are
fixed: R1 now probes with `ls-tree`, the widening scenarios add a flat module,
US3 names a trigger the `--json` pass reaches, the approval problem's lines
have one form and are escaped, and the test plan gained cases for FR-009,
FR-011, FR-013, SC-004, and the mixed-trailer edge case. The five new MINOR
findings are drift the revision left in artifacts it didn't touch
(`design.md`, `plan.md §Project Structure`, one obligation's citation), and
two unstated assumptions: a second-pass git failure reads as a widening, and
the rule check reads the working directory while the result is bound to HEAD.

## Findings

### PR-001: `git cat-file -e` can't tell a missing script from a git failure

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R1`: now probes with `git ls-tree <trunk> -- .github/scripts/check_imports.py`, reads empty output as no script, and lets any git failure raise
  - Run here: `git ls-tree main -- no/such/file` exits 0 with no output
- Finding: R1 named a probe whose missing-path and git-failure exits were the
  same.
- Why it matters: A git failure would have read as "no script on the trunk".
- Suggested response: Fixed by the revised `research.md §R1`.
- Corroborated by: adversarial implementation and verification; security and
  reliability

### PR-002: A branch that adds only a baseline line also fails the rule check

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §User Story 2`: the branch now adds a flat module and the
    baseline line placing it, in the story, its Independent Test, and AS1
  - `test-plan.md §Cases` C2: adds an empty `wfctl/_new.py` and `_new.py evidence`; C3 reuses C2's branch
  - `quickstart.md` step 2: adds an empty `wfctl/_new.py` beside the baseline line
- Finding: The widening scenarios built on a branch that also failed the rule
  check as a stale placement.
- Why it matters: C2's auto-approve half and C3's `✓` line couldn't hold.
- Suggested response: Fixed by the revised spec, test plan, and quickstart.
- Corroborated by: adversarial implementation and verification; requirements
  and traceability

### PR-003: A missing trunk ref fails before either import check runs

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §User Story 3`: the trigger is now "the approval check finds no
    merge base"; AS2 says a missing trunk ref fails before any check runs and
    its error names no import check
  - `contracts/pre-open-output.md §The import check can't run`: "A missing
    trunk ref fails before any check runs, so its error has no prefix"
  - `test-plan.md §Cases` C5: a stub script whose `--json` pass exits 1, with
    the missing-trunk case left to the existing
    `test_a_check_that_cannot_finish_records_its_error`
- Finding: The spec's trigger for US3 never reached the import check.
- Why it matters: US3 AS1 couldn't be observed through the trigger the spec
  gave.
- Suggested response: Fixed in the spec, contract, and C5. `design.md §Level
  1` still carries the old state (PR-009).
- Corroborated by: requirements and traceability; adversarial implementation
  and verification

### PR-004: C9 compares a constant the plan deletes, by an identity a duplicate passes

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C9: now asserts `_review_notes` has no `_CHECK` and
    the literal appears in exactly one file under `wfctl/`, in
    `tests/test_pre_open.py`
  - `git grep check_imports.py main -- wfctl/`: the only full-path literal on
    `main` is `_review_notes.py:408`, so the count is observable
- Finding: C9 read an attribute R4 removes.
- Why it matters: FR-009 had no case able to fail on a second literal.
- Suggested response: Fixed by the revised C9.
- Corroborated by: adversarial implementation and verification

### PR-005: C10 never loads the module FR-011 constrains

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C10: a fresh interpreter imports
    `wfctl.evidence._pre_open` and checks which `wfctl` modules, `typer`, and
    `rich` load
  - On `main`, `_pre_open.py` imports `wfctl._record_gate` at its top level,
    and `_record_gate.py` and `wfctl/evidence/__init__.py` load only the
    standard library, so C10's allow-list matches the code
- Finding: The reused case ran the guard on `git status`, which never loads
  `_pre_open.py`.
- Why it matters: FR-011 had no case able to observe a breach.
- Suggested response: Fixed by the new C10. `plan.md §Technical Context`
  still says the guard imports `_pre_open.py` before every shell command,
  which overstates when it loads (see Assumptions challenged).
- Corroborated by: architecture and boundaries

### PR-006: The approval problem's lines are described three different ways

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R5`: two-space indent, the addition as `--json` lists it
    (`_new.py evidence`), and no `baseline` or `map` label, with the reason
  - `data-model.md §Problem` and `contracts/pre-open-output.md`: the same
    indent and text
- Finding: Indent, addition text, and label disagreed across the artifacts.
- Why it matters: C2 and C17 assert exact lines.
- Suggested response: Fixed in research, data model, and contract.
  `design.md §Level 1` still shows the labelled form (PR-009).
- Corroborated by: deterministic checks

### PR-007: Additions from `--json` print without escaping non-printing characters

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-013`: each addition prints with non-printing characters as
    escapes
  - `research.md §R5`: copies the script's `_shown` as a short function
  - `contracts/pre-open-output.md`: "such as `\x1b`"
  - `test-plan.md` O19 → C18
- Finding: Branch-authored names went to the terminal unescaped.
- Why it matters: The branch could redraw the lines describing it.
- Suggested response: Fixed by FR-013, R5, and C18.
- Corroborated by: security and reliability

### PR-008: SC-004 and one spec edge case trace to no obligation

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O20 (SC-004) → C19, quickstart step 5
  - `test-plan.md §Obligations` O21 (spec Edge Cases) → C20
- Finding: A measurable criterion and a stated output shape had no
  obligation.
- Why it matters: Both are outcomes the spec states.
- Suggested response: Fixed by O20 and O21.
- Corroborated by: requirements and traceability

### PR-009: `design.md §Level 1` still describes the states the revision corrected

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §Level 1`: "The trunk ref is missing, or the script exits with
    neither 0 nor 1: `✗ the pre-open checks couldn't finish: import-approval:
    ...`"
  - `spec.md §User Story 3` AS2 and `contracts/pre-open-output.md`: a missing
    trunk ref fails before any check runs, with no prefix
  - `design.md §Level 1`: both widening blocks print `baseline
    wfctl/_new.py evidence`, and the state is "A review fix adds a baseline
    line"
  - `research.md §R5`: no label, the addition as `_new.py evidence`
- Finding: The revision fixed the spec, research, and contract, and left
  `design.md` unchanged, so it still shows the old error prefix, the labelled
  addition with `wfctl/`, and a baseline-only branch.
- Why it matters: An implementer who reads the design first meets output the
  contract contradicts. The spec and contract are later and more specific, so
  the choice is not hard, but `design.md` says each state "was read in that
  state and judged true".
- Suggested response: Update `design.md §Level 1` to the contract's forms, or
  add a line there saying the contract supersedes it.
- Corroborated by: deterministic checks (cross-artifact agreement)

### PR-010: O6 cites US3 AS2 for the outcome the spec now numbers AS3

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O6: Source "FR-007; US3 AS2; Clarifications
    2026-12-04", outcome "An exit code other than 0 or 1 ..."
  - `spec.md §User Story 3`: AS2 is now the missing trunk ref, and AS3 is the
    exit code other than 0 or 1
  - `test-plan.md §Obligations` O5: also cites US3 AS2, correctly
- Finding: The spec's revision inserted a new AS2, and O6's citation wasn't
  moved, so US3 AS3 is cited by no obligation and AS2 by two.
- Why it matters: A trace from the spec into the test plan finds no
  obligation for AS3, though O6 covers it.
- Suggested response: Change O6's source to `US3 AS3`.
- Corroborated by: requirements and traceability

### PR-011: `plan.md §Project Structure` no longer matches where the test plan puts its cases

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Project Structure`: `test_pre_open.py # new cases C1 - C7, C13,
    C15; updated C8 and the checks assertion`, `test_review_notes.py #
    unchanged, C14`, and no `test_guard_entry.py`
  - `plan.md §Technical Context` Scale/Scope: "about 12 tests"
  - `test-plan.md §Cases`: C9, C17, C18, and C20 are new in
    `tests/test_pre_open.py`, and C10 is new in `tests/test_guard_entry.py`;
    the plan lists 20 cases
- Finding: The test plan was refined after the plan, and the plan's file map
  still lists the earlier set.
- Why it matters: The test plan names each case's file, so an implementer
  isn't left guessing, but the plan's map understates what changes, and a
  task generator reading the plan alone would miss `test_guard_entry.py`.
- Suggested response: Update the tests lines and the scale estimate to the
  test plan's cases.
- Corroborated by: requirements and traceability

### PR-012: A git failure in the second approval pass still reads as a widening

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §SC-003`: "A failure to run the import check never produces a
    request to approve"
  - `spec.md §User Story 3`: "The approval check exits 1 both for a git
    failure and for ..." a widening nobody signed for
  - `design.md §Level 3`: "`--json` ... doesn't read notes"; the plain
    approval run is the one that reads them
  - `research.md §R3`: `--approvals` exit 1 → one `person` problem, with no
    condition
  - `test-plan.md §Failure families` P2 and C5, C6, C15: no case for a
    second-pass failure
- Finding: The two-pass design separates a git failure from a widening only
  in the `--json` pass. When the plain pass fails reading notes, it exits 1
  and becomes a request to approve, which SC-003 says never happens. The
  earlier report recorded this under Assumptions challenged, and no artifact
  states it yet.
- Why it matters: The additions are real by then, since the first pass listed
  them, so the cost is one question about a widening a person may already have
  accepted, the same cost the spec's edge cases accept for an unfetched note.
  The spec's "never" still overstates what the plan delivers.
- Suggested response: State the exception in `research.md §R3` and narrow
  SC-003 to "never asks about additions the `--json` pass didn't list", or
  name it as an accepted edge case.
- Corroborated by: adversarial implementation and verification; security and
  reliability (silence and failure reading as a request)

### PR-013: The rule check reads the working directory, and the result is bound to HEAD

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `spec.md §FR-002` and `plan.md §Summary`: the script runs "on the
    branch's tree"
  - `research.md §R2`: `cwd=repo_root`, and "The script reads the tree from
    its working directory"
  - `wfctl/evidence/_pre_open.py §run_checks` (on `main`): the result records
    `sha` and `dirty` from `_verify.code_identity` before any check runs, and
    `§assess` reads a dirty result as stale
  - `wfctl/_verify.py §code_identity`: `git status --porcelain` counts
    untracked files but not ignored ones
  - `test-plan.md §Cases`: no case runs pre-open on a tree with uncommitted
    or ignored changes
- Finding: The record checks read HEAD through git, and the rule check reads
  whatever is on disk. That is correct only because `dirty` makes a dirty run
  stale, and the plan relies on that without saying so. A gitignored `.py`
  under `wfctl/`, or an edit made while the checks run, reaches the rule check
  and never marks the result dirty.
- Why it matters: The recorded result can describe a tree other than the
  commit it names. The `review` job is the enforcement, so the exposure is a
  wrong local answer, not an unreviewed merge.
- Suggested response: State in `research.md §R2` that the rule check reads
  the working directory and depends on the `dirty` flag, and say whether
  ignored files matter. Running the script against an exported tree of the
  recorded sha removes the dependency, at the cost of a checkout per run.
- Corroborated by: adversarial implementation and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary, §Structure Decision; data-model.md §Pre-open result | covered |
| FR-002 | plan.md §Summary; research.md §R2 | covered; PR-013 on which tree |
| FR-003 | research.md §R1 | covered (PR-001 fixed) |
| FR-004 | research.md §R3; data-model.md §Problem | covered |
| FR-005 | research.md §R3 | covered |
| FR-006 | research.md §R3, §R5 | covered; PR-012 on a second-pass failure |
| FR-007 | research.md §R2, §R3 | covered (PR-003 fixed) |
| FR-008 | plan.md §Summary; contracts/pre-open-output.md | covered |
| FR-009 | research.md §R4 | covered (PR-004 fixed) |
| FR-010 | plan.md §Project Structure (`pre-open/SKILL.md`) | covered |
| FR-011 | plan.md §Technical Context, §Structure Decision | covered (PR-005 fixed) |
| FR-012 | plan.md §Technical Context, Constraints | covered |
| FR-013 | research.md §R5 | covered (PR-007 fixed) |
| SC-001 | test-plan.md C1 | covered |
| SC-002 | test-plan.md C2, C3 | covered (PR-002 fixed) |
| SC-003 | test-plan.md C5, C6, C15 | PR-012 |
| SC-004 | plan.md §Technical Context; test-plan.md O20, C19 | covered (PR-008 fixed) |
| US3 AS3 | test-plan.md O6 | PR-010 |

## Assumptions challenged

- `ls-tree` exits 0 with no output for a missing path. Tested here and true.
- C9's single literal is observable. Verified: on `main` the full path appears
  once under `wfctl/`. It stays observable only while the `pre-open` skill
  text FR-010 adds doesn't spell the path out, since the skills tree is under
  `wfctl/agents/`.
- C10's allow-list matches the import graph. Verified on `main`:
  `_pre_open.py` imports `_record_gate` at its top level, and both it and
  `wfctl/evidence/__init__.py` load only the standard library.
- `plan.md §Technical Context`: "the worktree guard imports `_pre_open.py`
  before every shell command". Not true on `main`: `_review_gate.py` loads
  `_record_gate` lazily, for `gh pr create` and `gh pr merge` only, and
  nothing on the guard's path names `_pre_open`. The constraint it motivates
  still holds, since the guard does load the evidence package through
  `_record_gate`, so this changes no behavior.
- A second-pass exit 1 is a widening. Not stated (PR-012).
- The working directory equals the recorded commit. Not stated (PR-013).
- C15 lowers the 60-second timeout. The plan names no seam for it, so the
  implementer picks one, most likely a module constant. Bounded.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The revision fixed every earlier finding in the artifact the finding named,
  and left `plan.md` unchanged because none of them sat there.
- R1's rationale now records the observed exit codes and why `cat-file -e`
  was dropped, so a later reader doesn't reintroduce it.
- R5 says why no label prints, which keeps pre-open off the script's
  categories.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
