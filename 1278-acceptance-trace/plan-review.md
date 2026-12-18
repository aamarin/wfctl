# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 0f5366aab78fd4fde251b4ad38f26d16cf100f05 | technical strategy |
| plan-review.plan.md | 6440f79f9ec0f94df4d40cbfc25dbb963542a0e5 | plan copy read as the base |
| spec.md | 2f41d04c5bb9409154d6284bfe2e8fe755a13c54 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 9a110a96037009b9194a0ab2a22cec0262409ead | design-record index |
| research.md | 4c63a11a588467db78741f97a7a10eb1da5cd87d | planning evidence |
| data-model.md | 124ff1c06e4c3dfd46df3416836c5c56dfa470e9 | planning evidence |
| quickstart.md | 5471bac0a929f118f997ae28bb9bd377a675fda0 | planning evidence |
| contracts/cli.md | 773b0f0ea2c7b05cd887f82fd53565a134fc1651 | planning evidence |
| agreed-scope.md | aa2dbca45c7a799bc861fb1a81b7ce6d52c8ee1f | agreed scope |
| test-plan.md (planned part) | aa68ecd2480883f491a920236c8d4b02c26264f3 | test plan |
| testing-review.md | 26659affcb18a3fb834ed6017a576ec0350b172e | testing review |
| docs/architecture/design/1278-coverage-prints-with-scope-check.md | 7d8b19d3318679dfde30c00cd26ddce492e9c74c | design record |
| docs/architecture/walkthrough-evidence-goes-stale.md | 5da2fe3337d4f3168ab226b7f92288de2775865b | design record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record |

## Review scope

- Re-review: the earlier report exists, the plan copy exists, and the copy's identity (`6440f79f…`) equals the earlier report's `plan.md` row. The diff of the copy against `plan.md` has one hunk: `§ Open for the maintainer` now records that E1 was answered and has no open item.
- Inputs that no longer match their earlier row: `spec.md`, `agreed-scope.md`, `test-plan.md (planned part)`, and `testing-review.md` (expected on every review). Each was re-read in full, and the whole of `plan.md` was reviewed against them. Every other row matches.
- The maintainer amended #1278, so the agreed scope now has five criteria, AC1 to AC5. Criterion numbers below follow it.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity (lens 8, run on every review).
- Conditional lenses: security and reliability did not apply. The checks read two files in the spec folder and run read-only git commands, and cross no trust boundary beyond what the agent can already do.
- Existing code inspected: none this round, since the diff touches no claim about code.
- Testing review: `testing-review.md` carries TR-001 to TR-017. TR-015 is now `fixed`, so PR-020 is marked `fixed`. TR-016 and TR-017 are new and are carried as PR-022 and PR-023. TR-008 and TR-010 to TR-014 are still open.
- Earlier plan findings: PR-013 is marked `fixed` (E1 answered). PR-016, PR-017, and PR-021 are still open.
- Reviewers: the four lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 10

No BLOCKER findings identified in this review. One MAJOR is open: PR-022, carried from TR-016, case C32 asserts only an exit code. PR-013 and PR-020 are fixed in this review. The main remaining plan-level gaps are PR-016 (the wiring of coverage into `scope check`) and PR-017 (no outline step delivers the investigation).

## Findings

### PR-001: FR-008's "no agreed scope prints nothing" has no obligation or case

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001 (fixed)
  - `test-plan.md § Obligations` O28 and `§ Cases` C27
- Finding: Carried from TR-001. O28 (FR-008) and C27 now assert that `wfctl scope check` prints no coverage line and `run_checks` reports no `acceptance-coverage` problem with no `agreed-scope.md`.
- Why it matters: Code that printed a line in that state passed every earlier planned case. The evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-002: C25 reuses a guard test that never loads `_pre_open.py`

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-002 (fixed)
  - `test-plan.md § Cases` C25 (withdrawn) and C28
- Finding: Carried from TR-002. C25 is withdrawn with its reason, and C28 imports `wfctl.evidence._pre_open` in a subprocess and asserts `_coverage`, `_walkthrough`, `_scope`, `typer`, and `rich` are absent from `sys.modules`. O26 lists C28.
- Why it matters: A top-level import in `_pre_open.py` is now caught. The evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-003: No case for the unknown-number and earlier-scope pre-open problems or for identical lines

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-003 (fixed)
  - `test-plan.md § Cases` C10
- Finding: Carried from TR-003. C10 now asserts kind and subject for the uncovered, unknown-number, earlier-scope, missing-plan, and escalated-only states, and that each problem's lines equal `coverage_lines` for the same plan.
- Why it matters: A wrapper that dropped or mis-kinded a problem is now caught. The evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-004: The two-commit limit, the count, and `…and <n> more` are unshown

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-004 (fixed)
  - `test-plan.md § Cases` C11
- Finding: Carried from TR-004. C11 now makes three later code commits and asserts the count, the two newest, and `…and 1 more`. The cases with one or two later commits are the narrower gap PR-018.
- Why it matters: The off-by-one in the listing is now caught. The original evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-005: The `ran at` reader has no case for alternate forms or a row naming both forms

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-005 (fixed)
  - `test-plan.md § Obligations` O29 and `§ Cases` C29
- Finding: Carried from TR-005. O29 and C29 cover a backticked id, an uppercase id, a row naming both forms, and `ran at HEAD`, and O29 gives the mixed row its outcome (it is checked). The length limits are the narrower gap PR-019.
- Why it matters: A reader that missed `` `ran at 1a2b3c4` `` is now caught. The original evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-006: The stale check has no case for a missing plan, a missing `Case evidence` table, or a short row

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-006 (fixed)
  - `test-plan.md § Obligations` O30 and `§ Cases` C30
- Finding: Carried from TR-006. O30 and C30 cover the three states, sourced to plan outline 1, and P2 and P10 name C30.
- Why it matters: A crash or a spurious problem on a change with nothing stale is now caught. The evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-007: The scope check's exit code is shown for one coverage state only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-007 (fixed in part, remainder is TR-015)
  - `test-plan.md § Cases` C31
- Finding: Carried from TR-007. C31 now runs the uncovered state at scope exits 1 and 2 and asserts the coverage lines print both times. The other coverage states are the narrower gap PR-020.
- Why it matters: An override on scope exit 1 or 2 for the uncovered state is now caught. The original evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-008: A clean pre-open pass for both checks is shown only by a walkthrough

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-008 (open)
  - `test-plan.md § Obligations` O6 and `spec.md §SC-003`
- Finding: Carried from TR-008. Only C20 shows it.
- Why it matters: A regression waits for the maintainer.
- Suggested response: Add one integration case in `tests/test_pre_open.py` for a covered plan with a current `ran at` row.
- Corroborated by: testing review

### PR-009: C10's `Shows` omits O25

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-009 (fixed)
  - `test-plan.md § Cases` C10 reads `O3, O7, O10, O25`
- Finding: Carried from TR-009. The reference now runs both ways.
- Why it matters: The evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review

### PR-010: No case shows an uncommitted edit leaves a row current

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-010 (open)
  - `spec.md §FR-012` and its Clarifications
- Finding: Carried from TR-010.
- Why it matters: A check that counts the working tree would flag every dirty run, against the clarified rule.
- Suggested response: Add a case with an uncommitted code edit after a current row.
- Corroborated by: testing review

### PR-011: O3 is the only row naming AC4 and shows one part of it

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-011 (open)
  - `test-plan.md § Obligations` O3
  - `agreed-scope.md` AC3 (AC4 before the amendment)
- Finding: Carried from TR-011. The coverage check would read AC3 as covered because O3 names it.
- Why it matters: The rest of AC3 is unshown while the check reports it covered.
- Suggested response: Say which part O3 delivers and what covers the rest, or name AC3 in an obligation that shows the rest.
- Corroborated by: testing review

### PR-012: Cases C2 to C9 and C26 don't say whether they run the command or the module

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-012 (open)
  - `test-plan.md § Obligations` O1 to O9 (level `unit`) and `§ Cases`
- Finding: Carried from TR-012.
- Why it matters: Wiring in `wfctl/cli.py` that drops a state's lines passes cases that call `_coverage` directly.
- Suggested response: Name the entry point in each case, with at least one command-level case per state.
- Corroborated by: testing review

### PR-013: Open for the maintainer item E1 has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Open for the maintainer`: none, E1 answered on 2026-12-18
  - `test-plan.md § Open clarifications`: the `E1 answered:` line, with who gave it and where
  - `agreed-scope.md` lists neither the whole-delivery criterion nor the merge-versus-close sentence
- Finding: The maintainer answered that #1147 owns both, and the issue text and agreed scope were amended to drop them.
- Why it matters: The evidence no longer holds.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-014: The plan edits the pipeline-neutral `plan-review` skill with a wfctl command

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md § Implementation outline` 6.3 now edits `commands/plan-review.md` section 4 and says "Not `skills/plan-review/SKILL.md`, which names no pipeline (`plan-review-boundaries.md`)"
  - `plan.md § Source Code` lists `wfctl/agents/commands/plan-review.md` and no longer lists `skills/plan-review/SKILL.md`
  - `docs/architecture/design/plan-review-boundaries.md § Decision`: the `/plan-review` command holds what is wfctl-specific
- Finding: The instruction now sits in the command's "What this pipeline names that the method does not" section, beside the other pipeline items, and the method skill is left alone. The 1278 record's "one line in their skill text" is now read as the command wrapper for plan review, and the plan says why.
- Why it matters: The split the boundaries record draws is kept. The evidence no longer holds.
- Suggested response: None.
- Corroborated by: architecture and boundaries, scope and simplicity

### PR-015: The commit listing rests on a `git log` call the research didn't verify

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md § Implementation outline` 3 now names `git log --full-history --format='%h %s' <full>..HEAD -- . ':!tests' ':!docs' ':!changes'`, says the merge is counted, says the diff alone decides staleness, and records a scratch-repository check dated 2026-12-18
  - `spec.md §FR-011` and Story 2 scenario 3
  - `test-plan.md` C13
- Finding: The plan now states the flag, how a merge is counted, and that the list and count are for the message only. The gap that remains is smaller, and it is PR-021.
- Why it matters: An implementer no longer has to choose between materially different outputs for the merge case. The original evidence no longer holds.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-016: The plan's wiring of coverage into `wfctl scope check` leaves three choices open

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md § Implementation outline` 4: "`scope_lines` callers in `cli.py` append `coverage_lines`"
  - `wfctl/cli.py`: `scope_lines` has two callers, `_print_scope_change` on resume and `scope_check_cmd`
  - `docs/architecture/design/1278-coverage-prints-with-scope-check.md § Decision`: "`_scope.py` calls it"
  - `plan.md` outline 2.2 `coverage(folder)` and `_pre_open.py`'s `Check` signature `(session, branch, head, trunk)`
  - `plan.md § Summary` says "Four skills change" and outline 6 lists five files, two of them commands
- Finding: The plan doesn't say that only `scope check` prints coverage and `_print_scope_change` doesn't, who calls `_coverage` (the record says `_scope.py`, the plan says `cli.py`), or how the pre-open wrapper and the command resolve `folder`. The summary count still differs from the outline, and the 6.3 edit made it a command, not a skill.
- Why it matters: An implementer who appends to both callers prints coverage on every resume, which the contract doesn't give. The folder lookup is a few lines but is the one place the two checks could disagree (P4).
- Suggested response: Name the single caller and the folder lookup both checks share, and correct the count.
- Corroborated by: single reviewer

### PR-017: No step in the plan delivers FR-015 or SC-004

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-015` (the PR body gives the earliest gap and catching step for #1212 / PR #1276 and #1181 / PR #1257) and `§SC-004`
  - `plan.md § Implementation outline` and `§ Constitution Check`: the validation plan names C19 to C21, but no outline step writes the investigation or the walkthrough
  - `test-plan.md` O19, O20 and C20, C21 cover it as walkthroughs
- Finding: The test plan covers both, and `plan.md` lists neither as work. The only mention is a validation line.
- Why it matters: A reader of the plan alone sees no step that produces AC1's investigation or runs the demonstration, so tasks may omit them.
- Suggested response: Add an outline step that names the investigation in the PR body, the replay notes in `evidence/`, and the one demonstration walkthrough.
- Corroborated by: requirements and traceability

### PR-018: No case for one or two later commits, where no `…and` line prints

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-013 (open)
  - `test-plan.md § Cases` C11 (three later commits only)
  - `contracts/cli.md` (lists up to two commits, `…and <n> more` for the rest)
- Finding: Carried from TR-013. Code that prints `…and 0 more`, or a `…and` line at exactly two commits, passes C11.
- Why it matters: An off-by-one at the limit of the listing goes unseen.
- Suggested response: Add rows to C11, or a case, for one and for exactly two later commits, asserting no `…and` line and the count in the header.
- Corroborated by: testing review
- Repeats: PR-004 (a count or limit shown at one value only)

### PR-019: No case at the 7 - 40 character limits of a `ran at` id

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-014 (open)
  - `test-plan.md § Obligations` O29, `§ Cases` C29, and `§ Assumptions`
- Finding: Carried from TR-014. C29 shows only `HEAD` as the non-hex value.
- Why it matters: Accepting six characters or rejecting forty passes C29.
- Suggested response: Add a six-character hex id and a 41-character one to C29, and a full 40-character id as the accepted limit.
- Corroborated by: testing review
- Repeats: PR-005 (alternate forms of the `ran at` value partly shown)

### PR-020: The scope check's exit code is shown for the uncovered and no-plan states only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-015 (fixed)
  - `test-plan.md § Cases` C31, C32
- Finding: Carried from TR-015. C32 runs every coverage state in `contracts/cli.md` with the scope matching and asserts exit 0, and C31 shows exits 1 and 2. What C32 asserts beyond the exit code is PR-022.
- Why it matters: The evidence no longer holds.
- Suggested response: None.
- Corroborated by: testing review
- Repeats: PR-007 (exit code shown for fewer states than the obligation claims)

### PR-021: `research.md` still gives the plain `git log`, and the empty-list case is unstated

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md § Implementation outline` 3: "not the plain `git log` that `research.md` gives", with a scratch check that is recorded only in the plan
  - `research.md § Git calls`: still gives the plain form
  - `contracts/cli.md`: the stale line's example lists a `Merge branch 'main'` commit and a count
  - A scratch repository tried in this review (a notes-only walkthrough commit, then a `main` commit editing `wfctl/x.py`, merged with `--no-ff`) listed the merge and the `main` commit under both the plain and the `--full-history` form
- Finding: Two planning artifacts disagree about the call, and the plan's reason (the plain form dropped the merge) did not reproduce in one scratch repository, so `--full-history` is harmless there but its necessity is unrecorded. The plan also says "the diff alone decides" without saying what the line prints when the diff lists code files and the log lists no commit.
- Why it matters: A reader who follows `research.md` runs the plain call, and the empty-list message is a guess for the implementer. Neither blocks a task.
- Suggested response: Update `research.md § Git calls` to the call the plan uses, record the repository shape in which the plain form dropped the merge, and say what prints when the list is empty.
- Corroborated by: adversarial implementation and verification
- Repeats: PR-015 (a git call the research does not record)

### PR-022: C32 asserts only exit 0, so it can't fail first or show each state was reached

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-016 (open)
  - `test-plan.md § Cases` C32, marked `Fails before: yes`
  - `docs/architecture/testing-policy.md`: each new behavioral case fails first
- Finding: Carried from TR-016. With a matching scope the command already exits 0 without the coverage check, so C32 passes before the code exists.
- Why it matters: A fixture that never reaches the waiting or earlier-scope state passes too, so the case doesn't show that the state leaves the exit code alone.
- Suggested response: Have C32 also assert each state's line from `contracts/cli.md`.
- Corroborated by: testing review
- Repeats: PR-020 (exit code across coverage states only partly shown)

### PR-023: The test plan still holds E1 as an open escalation

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-017 (open)
  - `test-plan.md § Escalations` E1 and `§ Completion criteria`
  - `design.md` risk note saying the issue text still holds all six criteria
- Finding: Carried from TR-017. E1 and its completion criterion still say AC3 reads as waiting on the maintainer, and AC3 now names a different criterion. The `design.md` note is out of date for the same reason.
- Why it matters: An agent writing the PR body from the plan could report the wrong criterion as waiting.
- Suggested response: Replace E1 with "None" and drop its completion criterion.
- Corroborated by: testing review

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | outline 2.1, 2.2 (`_coverage.py`) | covered |
| FR-004 | outline 4 | PR-016, PR-022 (PR-020 fixed) |
| FR-005 | outline 2.2 | covered |
| FR-006, FR-007, FR-009 | outline 1, 2 | covered, test plan O30 for the stale half (PR-006 fixed) |
| FR-008 | outline 4, contract | covered (PR-001 fixed) |
| FR-010 | outline 5 | covered (PR-003 fixed) |
| FR-011, FR-012, FR-013 | outline 3 | PR-018, PR-019, PR-021 (PR-004, PR-005, PR-015 fixed) |
| FR-014 | outline 6 | covered (PR-014 fixed) |
| FR-015, SC-004 | none | PR-017 |
| AC1 | none | PR-017 |
| AC2 | outline 2, 4, 5, 6 | covered |
| AC3 | outline 5, 6.5 | PR-011 |
| AC4 | outline 2.3 | covered |
| AC5 | validation plan (C19 - C21) | PR-017 |

## Assumptions challenged

- "A `ran at` commit id is 7 - 40 hex characters" (`plan.md`, `spec.md` Assumptions). Stated as an assumption in the spec, and the design's validating step (grep of the spec store) is not recorded as done. The limits are not tested (PR-019).
- "Eight skills and commands already grant `wfctl scope check`" (`design.md`). Checked against the grants in the plan-review command and the analyze command, and it holds. Moving the plan-review instruction to the command keeps it under that grant.
- "`rev-list` and `diff` exit 0 in every outcome" (`research.md`). Verified in the research on this branch. The `git log` call is now named in the plan with its flag, and the research file hasn't caught up (PR-021).
- "The plain `git log` drops a merge that brings the only code change" (`plan.md` outline 3). One scratch repository did not reproduce it, so the claim rests on a check the plan describes only in a sentence (PR-021).

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The plan keeps `wfctl scope check`'s exit code the scope's, and the `1278-coverage-prints-with-scope-check` record explains why a coverage override would send callers to record a scope change.
- The research picks git calls that exit 0 in every outcome, because pre-open's session raises on a non-zero exit.
- `_pre_open.py` keeps its standard-library-only top level and the wrappers import lazily, as `_agreed_scope` already does. C28 now tests that.
- The plan-review instruction now sits in the pipeline's command, which keeps the method skill free of wfctl.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
