# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | efdbdb7ec7751df06c6ba3b31036360961c6bbba | technical strategy |
| spec.md | acd0e86bfe4c9aafd7b918c3f32d3d5663fe30eb | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | a5b6d55f1460857565bc6f61d695dac388c47489 | design-record index |
| docs/architecture/design/809-check-returns-every-result.md | 197311b4749b336e3acade8ce51a9a7c08409aec | design record |
| docs/architecture/pre-open-is-pipeline-step.md | fe26ebb2624441dec5a898d7d31dcc0e420f9d7b | level-2 record the plan cites |
| research.md | 3759c2adfe7df8e1941cae90bc7645599c2e5101 | planning evidence |
| data-model.md | 0f75d5c099dca6dde9b97b25b088955a2ccf409f | data model |
| contracts/pre-open-cli.md | 9c6a441889999162916f809d9daf4008759ac9aa | contract |
| quickstart.md | e782f43a847c6a5efec2627d4c0b03a3049c993a | planning evidence |
| plan-review.plan.md | 3ae9bc06ff45161028de4f12e4d414e2ff08cf02 | base of this re-review |

## Review scope

- Re-review base: `plan-review.plan.md`, whose identity equals the earlier
  report's `plan.md` row.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, risk and failure, dependency
  and feasibility
- Conditional lenses: security and reliability applied, since the change
  refactors the worktree guard's record checks. The guard still runs the checks
  live and any exception still refuses. No security finding.
- Changed since the earlier report: `plan.md §Mechanism notes for tasks`, now
  17 notes and a closing paragraph, reviewed together with `§Technical
  Context`, `§Project Structure`, and `§Constitution Check`, which name the
  same module, the guard's cost, and the git calls. `spec.md`, `research.md`,
  `data-model.md`, and `contracts/pre-open-cli.md` changed too, and each was
  re-read in full with the whole plan reviewed against it. `design.md`, both
  design records, and `quickstart.md` match their earlier identities.
- Accepted constraints: carried from the earlier run of `uv run wfctl arch
  context`. No design record changed, so it was not re-run.
- Existing code inspected: `wfctl/_record_gate.py` (whole), `wfctl/_review.py`
  (`trunk_refs`, `pending_at_head`), `wfctl/_review_gate.py` (`_judge`'s trunk
  ref), `wfctl/_evidence.py` (imports, `Evidence`, `build_evidence`,
  `review`), `wfctl/_pipeline.py` (`_infer_steps`, reader call sites),
  `wfctl/_stall.py` (`digest`, `find_stall`), `wfctl/_verify.py` (imports,
  `code_identity`), `wfctl/evidence/__init__.py`, `wfctl/cli.py`
  (`_verification_finding`, the mode reads), `.github/scripts/check_imports.py`
  (`RESERVED`)
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 5

No BLOCKER findings identified in this review. Nine earlier findings are fixed:
PR-001, PR-002, PR-003, PR-005, PR-007, PR-008, PR-009, PR-010, and PR-011.
The one open MAJOR, PR-004, has flipped sides: the spec and plan now write an
error result, while the design record still says no result is written, and the
plan claims the two agree. The new MINOR findings come from the revision
itself: note 1's import rule keeps `CHECKS` from being a module-level tuple,
and the contract and data model still carry the text the plan replaced.

## Findings

### PR-001: `_pre_open.py`'s module-level imports are undefined, and the obvious ones cycle or load the guard's banned modules

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 1`: module-level imports are the standard
    library only, with `_verify`, `core`, `_record_gate`, and `_review`
    imported inside functions.
  - `plan.md §Mechanism notes 10`: `assess()` returns a plain tuple that
    `_evidence.pre_open` wraps, so `_pre_open.py` never imports `_evidence`.
  - `wfctl/evidence/__init__.py`: the package's re-exports are lazy, so
    importing `wfctl.evidence._pre_open` from the guard loads nothing else.
- Finding: The earlier plan left the module top open, and the obvious imports
  loaded `rich` into the guard or cycled with `_evidence`.
- Why it matters: The guard runs before every Bash call.
- Suggested response: Fixed by notes 1 and 10. Note 1 overshoots in one place,
  filed as PR-013.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-002: How a `Problem` maps onto the guard's exact refusal text, and how many problems one contradiction yields, is unspecified

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 2`: one problem per contradicting record and per
    unaccepted record, with what `lines` holds for each.
  - `plan.md §Mechanism notes 3`: the check names are constants in
    `_record_gate.py`, written once.
  - `plan.md §Mechanism notes 4`: how `refusal()` rebuilds the header,
    per-record lines, and trailer, and that a single problem prints today's
    text.
- Finding: The earlier plan said neither what `lines` holds nor how the guard's
  text is rebuilt from problems.
- Why it matters: The guard's text is pinned by `tests/test_record_gate.py`.
- Suggested response: Fixed by notes 2 to 4. The contract and data model still
  show the old line text, filed as PR-014.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: Reading the approval mode inside `build_evidence` is the second read in one report that the existing callers rule out

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 9` and `research.md §R2`: `_infer_steps` sets
    `Evidence.auto_approve` with `replace()` from its own argument, on both the
    `ev`-given and `ev=None` paths, and `build_evidence` never reads the mode.
  - `wfctl/_pipeline.py` `_infer_steps`: the only place a step's reader is
    called (`step.reads(ev)` and `sub.reads(ev)`), so every reader sees the
    one value.
- Finding: The earlier research had `build_evidence` read the mode a second
  time.
- Why it matters: Two reads in one report can disagree.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-004: The design record and the spec disagree about what a check that can't finish writes, and the plan says they agree

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/design/809-check-returns-every-result.md §Consequences`,
    identity unchanged since the earlier review: "`wfctl pre-open` reports the
    error and writes no pre-open result. The step then stays in progress and
    names the error."
  - `spec.md §Edge Cases` and `§FR-005`: the run "writes a pre-open result
    carrying the error and no problems".
  - `plan.md §Mechanism notes 8`: writes `{sha, dirty, at, checks: [],
    problems: [], error: "<reason>"}`, and ends "This matches both records'
    wording."
  - `data-model.md §Pre-open result` and `§Step states`: the `error` key and
    its row.
- Finding: The half of the earlier finding about the spec is fixed. The spec,
  plan, data model, and contract now agree with each other and with the
  record's second sentence, and the spec no longer claims "never done". The
  record's first sentence still says no result is written, so the
  disagreement moved rather than closed. The plan's claim that it matches both
  records is not true of the design record.
- Why it matters: The design record is what a later reader, and #810 and #811,
  take as the shape of the step. A test written from it would assert that no
  file exists after a failed run, which the plan's mechanism contradicts.
- Suggested response: Edit the design record's §Consequences to say the run
  writes a result carrying the error, and drop "This matches both records'
  wording" from note 8 until it does.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-005: Where `wfctl pre-open` gets its trunk ref is unspecified, and the guard's comes from a different function than the obvious one

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 6`: the trunk ref is
    `_review.trunk_refs(root, TIMEOUT)[0]`, the ref the guard's coverage check
    diffs against.
- Finding: The earlier plan named no source, and `core.trunk_branch` was the
  obvious wrong one.
- Why it matters: FR-012 needs the guard and the step to diff one range.
- Suggested response: Fixed. The call drops an argument the guard passes,
  filed as PR-015.
- Corroborated by: adversarial implementation

### PR-006: The stall message for a `pre-open` stall still names files the step never reads

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Mechanism notes 13`: the digest gains the result's `sha` and
    problem subjects, which fixes the progress half of the earlier finding.
  - `wfctl/_stall.py` `find_stall`: `unchanged = REVIEW_COVERED if step ==
    "review" else covered`, so a `pre-open` stall reports `spec.md, plan.md,
    tasks.md` as unchanged.
  - `plan.md §Project Structure`: the source list doesn't name `_stall.py`,
    though note 13 changes it.
- Finding: Progress is now counted. The message is not addressed, so a stall on
  `pre-open` would send a person to three files the step never reads, the case
  `REVIEW_COVERED` was added for.
- Why it matters: A misleading stop reason in an unattended run.
- Suggested response: Add a covered label for `pre-open`, as `REVIEW_COVERED`
  does for `review`, and list `_stall.py` under §Project Structure.
- Corroborated by: risk and failure

### PR-007: Staleness keys on HEAD and the tree, but the contradiction check also reads the spec folder

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes`, closing paragraph: "Accepted without a change:
    PR-007", with the guard as the backstop and #811 named as where spec-folder
    inputs join the check.
- Finding: The limitation was implicit. It is now stated as accepted, with its
  reason.
- Why it matters: It grows when #811 adds a check whose input lives only in
  the spec folder, which the plan now names.
- Suggested response: Fixed as a stated limitation.
- Corroborated by: adversarial implementation

### PR-008: A run on a dirty tree loops back to `/pre-open`, and nothing tells the agent to commit

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 14` and `data-model.md §Step states`: the dirty
    row reads `…tree has uncommitted changes; commit first`, and `/pre-open`
    says to commit before running the step.
- Finding: The earlier plan gave the agent no cue to commit.
- Why it matters: An unattended run would spend passes and stall.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-009: Which staleness rules `check-body` applies is unspecified

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 15`: `check-body` calls the same `assess()` with
    the live HEAD, dirtiness, and shipped names.
- Finding: The earlier plan left `check-body`'s staleness test open.
- Why it matters: `check-body` and `status` could disagree.
- Suggested response: Fixed. The contract's line text still differs, filed as
  PR-014.
- Corroborated by: requirements and traceability

### PR-010: Names `wfctl.evidence` exports, and the path `cli.py` imports through, are constrained by the import check and left unstated

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Mechanism notes 16`: exports `Problem`, `CHECKS`, `run_checks`,
    `load_result`, `write_result`, and `assess`, and `cli.py` imports from
    `wfctl.evidence`.
  - `.github/scripts/check_imports.py:711`: `RESERVED = ("Record", "record",
    "records", "load_record")`, none of which the plan exports.
- Finding: The earlier plan's model, `_verify`, used reserved names.
- Why it matters: CI's `review` job refuses a reserved export.
- Suggested response: Fixed. Note 16's `run_checks` and the `run()` that note 8
  and §Project Structure name differ, filed under PR-014.
- Corroborated by: architecture and boundaries

### PR-011: The contract adds a `pre-open` event that no requirement asks for

- Priority: MINOR
- Category: Scope Expansion
- Status: fixed
- Evidence:
  - `contracts/pre-open-cli.md`: no event is mentioned.
  - `plan.md §Mechanism notes 17`: no event is appended.
- Finding: The event is gone.
- Why it matters: It would have been tested as a requirement.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-012: The performance note still says no extra git call, while note 11 says there are two

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Technical Context, Performance Goals`, unchanged: "adds no
    subprocess beyond the `git rev-parse HEAD` and `git status --porcelain`
    that `verification_block` already runs".
  - `plan.md §Mechanism notes 11`: "`status` runs those two git commands twice
    once review is done. That is accepted for now, and the two calls run a
    moment apart on the same tree."
- Finding: Note 11 accepts the second read, which answers the earlier
  finding's substance, but the performance goal still reads as the opposite.
  "On the same tree" is also an assumption: an agent editing while `status`
  runs can make verify read clean and pre-open read dirty in one report.
- Why it matters: Small. A task written from §Technical Context would try to
  reuse a value `verification_block` doesn't return.
- Suggested response: Reword the performance goal to match note 11, and state
  the disagreement window as accepted rather than absent.
- Corroborated by: dependency and feasibility

### PR-013: Note 1's import rule keeps `CHECKS` from being the module-level tuple the design record and FR-017 describe

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Mechanism notes 1`: `_record_gate` is imported inside the
    functions that use it, and the module top imports only the standard
    library.
  - `plan.md §Mechanism notes 3`: "`CHECKS` in `_pre_open.py` refers to"
    `_record_gate.CONTRADICTION` and `_record_gate.UNACCEPTED`, and each entry
    pairs a name with a function in `_record_gate`.
  - `809-check-returns-every-result.md §Decision`: "The step keeps its checks
    in one tuple in one module." `spec.md §FR-017` and US5: a check is added
    by adding it to the step's list, and a test adds a stub to it.
  - `wfctl/_record_gate.py` module top: imports only `shlex`, `pathlib`, and
    `typing`, and the plan has it import `Problem` inside its functions.
- Finding: A module-level tuple that names `_record_gate`'s functions and
  constants needs `_record_gate` imported at module level, which note 1 rules
  out. An implementer must either break note 1 or make `CHECKS` a function or
  lazy value, which changes how US5's test adds a stub. Note 1's two reasons
  don't apply to `_record_gate`: the guard already loads it, and it imports
  `_pre_open` only inside functions, so a module-level import of it neither
  adds guard cost nor cycles.
- Why it matters: The two readings change the shape of the list #810 and #811
  edit and of the stub test.
- Suggested response: Allow `_record_gate` at `_pre_open.py`'s module top,
  which is what the earlier report suggested, and keep `CHECKS` a tuple.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-014: The contract and data model still carry text and names the revised plan replaced

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Mechanism notes 2`: an unaccepted problem's `lines` is
    `("<slug> (<status>)",)`. `data-model.md §Pre-open result` stores
    `"pre-open-is-pipeline-step (proposed): ask the user to accept or reject
    it"`, and `contracts/pre-open-cli.md §wfctl pre-open` prints the same.
  - `plan.md §Mechanism notes 5`: the `needs a person` group closes with `ask
    the user to accept or reject each one`, then the mode line. The contract
    has no such line, only the mode line.
  - `plan.md §Mechanism notes 15`: `pre-open: <display or reason> — run
    \`wfctl pre-open\``, printed for any in-progress state but an attended
    person problem, which includes a `fix` problem and an error.
    `contracts/pre-open-cli.md §wfctl check-body`: one fixed line, `pre-open:
    not run at HEAD — run \`wfctl pre-open\``, covering "a missing or stale
    pre-open result", as `spec.md §FR-013` says.
  - `plan.md §Mechanism notes 16` exports `run_checks`, while note 8 and
    §Project Structure name `run()`.
  - `plan.md §Mechanism notes 2` keeps the contradiction's lines "without the
    leading `✗ `", and in `wfctl/_record_gate.py` lines two and three already
    start with two spaces. Note 4 then indents "its other lines", which would
    indent them twice unless `lines` drops that prefix too.
- Finding: Each is a small text or name mismatch, and together they mean the
  tests the spec says to write first (`spec.md §Validation Strategy 2`) can't
  be written from the contract and pass against the plan.
- Why it matters: Output is asserted with `NO_COLOR` pinned, so each mismatch
  is a failing test or a rewritten contract during implementation.
- Suggested response: Bring the contract's output blocks and the data model's
  example in line with notes 2, 5, and 15, or the reverse. Pick one name for
  the run function. Say whether `lines` keeps the guard's two-space prefix.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-015: The step's trunk lookup drops the `branch` argument the guard passes

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Mechanism notes 6`: `_review.trunk_refs(root, TIMEOUT)[0]`.
  - `wfctl/_review.py` `pending_at_head`: the guard's coverage ref is
    `trunk_refs(repo_root, timeout, branch=branch)[0]`.
  - `wfctl/_review.py` `trunk_refs`: with `branch` set, a trunk that resolves
    to the branch under review raises `ReviewError`, and `branch` also goes to
    `review_trunk`. With `branch=None`, neither happens.
  - `plan.md §Mechanism notes 8`: `run()` catches "the exception", without
    saying whether the trunk lookup sits inside `run()`.
- Finding: In the edge case where the trunk resolves to the checked-out
  branch, the guard refuses with an error while the step diffs the branch
  against itself and finds nothing. Whether a `NoTrunk` or `ReviewError` from
  the lookup becomes the error result or an uncaught traceback is also left
  open.
- Why it matters: FR-012 and Validation Strategy 3 need the two to agree, and
  the error path is what writes the `error` result.
- Suggested response: Pass `branch=` as the guard does, and say the lookup runs
  inside `run()` so its errors become the error result.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Project Structure (`_pipeline.py`, `_declared.py`) | covered |
| FR-002 | plan.md §Mechanism notes 11 | covered |
| FR-003 | plan.md §Mechanism notes 5; contracts §wfctl pre-open | PR-014 |
| FR-004 | plan.md §Mechanism notes 2, 3 | covered |
| FR-005 | plan.md §Mechanism notes 8; data-model.md §Pre-open result | PR-004 |
| FR-006 | contracts §wfctl pre-open exit table | covered |
| FR-007 | plan.md §Summary, §Constitution Check | covered |
| FR-008 | data-model.md §Step states; plan.md §Mechanism notes 9 | covered |
| FR-009 | data-model.md §Step states; plan.md §Mechanism notes 14 | covered |
| FR-010 | data-model.md §Step states; plan.md §Mechanism notes 12 | covered |
| FR-011 | plan.md §Mechanism notes 2, 4; research.md §R6 | covered |
| FR-012 | plan.md §Mechanism notes 4, 6 | PR-015 |
| FR-013 | plan.md §Mechanism notes 15; contracts §wfctl check-body | PR-014 |
| FR-014 | plan.md §Mechanism notes 15; research.md §R5 | covered |
| FR-015 | plan.md §Project Structure (`commands/pre-open.md`); notes 12, 14 | covered |
| FR-016 | plan.md §Project Structure (`opening-a-change`) | covered |
| FR-017 | plan.md §Mechanism notes 3 | PR-013 |
| SC-001 | plan.md §Mechanism notes 12, 13; data-model.md | PR-006 |
| SC-002 | plan.md §Mechanism notes 4; contracts §The guard | covered |
| SC-003 | data-model.md §Step states | covered |
| SC-004 | plan.md §Mechanism notes 15 | covered |
| SC-005 | plan.md §Mechanism notes 1, 3 | PR-013 |

## Assumptions challenged

- A transient check error now blocks an unattended run, since the `error` row
  carries a reason (`data-model.md §Step states`). Before this revision a
  failed run wrote nothing and the step routed back to `/pre-open`. This
  matches how the review step treats an error, and is stated, but a git
  timeout now waits on a person where a re-run would have cleared it.
- A record slug matched as a substring shows the user saw the problem
  (`research.md §R5`). Stated in the spec. A one-word slug would match
  unrelated prose.
- `pre-open.json` can be written by hand, as `verify.json` can. The guard still
  re-runs the record checks live, so a forged result can mark the step done and
  silence `check-body`, but not open the PR. Implicit rather than stated.
- No check depends on another's result (`809-check-returns-every-result.md
  §Assumed`). Stated, and not verified until #810 and #811.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Note 9 sets the mode on `Evidence` in the one function that calls readers,
  so every reader sees one value without a new parameter on any of them.
- Note 10's tuple return keeps `_pre_open.py` free of `_evidence`, which
  closes the cycle without a lazy import of a class.
- Notes 2 to 4 pin the guard's text to today's for a single problem, which the
  existing tests check without change.
- The plan states PR-007 as an accepted limitation with its reason and the
  issue that removes it, rather than leaving it implicit.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
