# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | e704ffd359882c9d9b1084dae3f2512e308ec686 | technical strategy |
| spec.md | 068131ce564a4a9492b7c4de4e76bb6e6c0eed01 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | c64689af2450e2b174764e6e62ff114d33e9fc6a | design-record index |
| docs/architecture/design/354-end-records-the-handoff-hash.md | e2d3b4f6c7b6c7aba177d6db949439029c9ba4f2 | design record |
| research.md | d669df811f3387242c736cef799337d87886d67a | planning evidence |
| data-model.md | 3779a6ad2457a30d6691932b89a17f649e03a566 | planning evidence |
| quickstart.md | f5438f2b0c03736bfe5e1b8a59517a2b22c3f98f | planning evidence |
| contracts/cli.md | bbcb2513a244b2f5f64ed6c5ff9307592216a9a5 | planning evidence |
| test-plan.md | 6d4b465efe77fe400f79ba18870adabebac60460 | test plan |
| testing-review.md | 318382bf55b9ace597839bb3587f4dbeebe7db99 | testing review |
| plan-review.plan.md | 2132492cc50d2ad5064a26ee52f1aee9f69e2280 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, testing adequacy (carried from
  the testing review).
- Conditional lenses: security and reliability did not apply. The hash is an
  equality check over a local file in the branch's own state folder, no trust
  boundary is crossed, and the warning is not a gate.
- Changed since the earlier report: `plan.md §Structure Decision` (import
  placement, the empty and scaffold quiet conditions) and the new `plan.md
  §Assumptions checked`. Reviewed together with `data-model.md §Staleness`
  (conditions 5 and 6), `spec.md` (FR-005, US2 scenarios 5 and 6),
  `quickstart.md` (C13 runs `/start-session`), and `test-plan.md`. Each of
  those was re-read in full.
- Existing code inspected: `wfctl/session/_session.py`
  (`names_no_first_action`, `end`), `wfctl/session/_restart.py` (local
  `write_atomic` import in `amend_summary_for_late_events`), `wfctl/cli.py`.
- Reviewers: the lenses above, run in sequence by one agent.
- Testing review: `testing-review.md` now reads TR-001 to TR-011 all fixed.
  Each carried finding is marked fixed below and none is raised again.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 0

No BLOCKER findings identified in this review. All thirteen earlier findings
are fixed: PR-001 to PR-009 through the revised test plan, and PR-010 to
PR-013 through the revised plan, data model, and spec. No new finding.

## Findings

### PR-001: TR-001 FR-004's wording, the no-authorship rule, and the line order have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O15 and `§Cases` C18 assert the line as `contracts/cli.md` gives it, with no "wrote" or "written by", after the In Flight line
  - `testing-review.md §TR-001`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: Wording and order of the line are now pinned.
- Suggested response: Fixed by O15 and C18.
- Corroborated by: testing review

### PR-002: TR-002 C13 doesn't run /start-session

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C13 and `quickstart.md §Not refreshed` step 3 run `/start-session`
  - `testing-review.md §TR-002`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: The path from `wfctl start` to the user is now exercised.
- Suggested response: Fixed by the revised C13 and quickstart.
- Corroborated by: testing review

### PR-003: TR-003 No case has two stops on this branch

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C19: stop, refresh, stop, no line, then a third stop and the line with its timestamp
  - `testing-review.md §TR-003`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: "Only the last stop counts" is now shown.
- Suggested response: Fixed by C19.
- Corroborated by: testing review

### PR-004: TR-004 C6 covers a missing hash only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C20 covers a numeric hash, a missing `summary_written`, and the string `"false"`
  - `testing-review.md §TR-004`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: Mistyped values are now shown to stay quiet.
- Suggested response: Fixed by C20.
- Corroborated by: testing review

### PR-005: TR-005 C14 doesn't pin end's whole output

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C14 names two existing tests, and C21 pins `end`'s complete output
  - `testing-review.md §TR-005`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: An extra output line would now fail C21.
- Suggested response: Fixed by C14 and C21.
- Corroborated by: testing review

### PR-006: TR-006 C3 must give the amend a late event

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C3 appends a `notify-action` event and checks the file carries the restart's section
  - `testing-review.md §TR-006`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: The amend is no longer a no-op in C3.
- Suggested response: Fixed by the revised C3.
- Corroborated by: testing review

### PR-007: TR-007 The Policy sentence overstates which cases fail first

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Policy` now says a blank cell marks a quiet state or kept behavior, and explains C22
  - `testing-review.md §TR-007` and §TR-010: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: The policy line matches the completion criteria.
- Suggested response: Fixed by the revised Policy.
- Corroborated by: testing review

### PR-008: TR-008 Starting logs and C7's two inputs are unspecified

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Policy` states the log each integration case builds, C22 covers no log, C16 covers a branchless stop, C7 and C23 split the inputs
  - `testing-review.md §TR-008`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: A fresh worktree's first `start` is now covered.
- Suggested response: Fixed by the revised cases.
- Corroborated by: testing review

### PR-009: TR-009 No reused case shows the restart's amend is unchanged

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O16 and `§Cases` C24 name an existing test in `tests/test_restart_hook_cli.py`
  - `testing-review.md §TR-009`: fixed
- Finding: The earlier gap no longer holds.
- Why it matters: A heading refactor that changes the amend's bytes would now fail it.
- Suggested response: Fixed by O16 and C24.
- Corroborated by: testing review

### PR-010: The heading constant's import into the restart hook has no stated placement

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Structure Decision`: the import goes inside `amend_summary_for_late_events`, beside its local `write_atomic` import, so the hook doesn't load `_session` on every reply end
  - `wfctl/session/_restart.py`: the function already imports `wfctl.core` locally
- Finding: The earlier gap no longer holds.
- Why it matters: The hook's hot-path cost rule is kept.
- Suggested response: Fixed by the revised `plan.md §Structure Decision`.
- Corroborated by: single reviewer

### PR-011: The design's three assumptions to validate are not recorded as checked

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Assumptions checked` records the writers grep, start-session's step 7, and the byte change at step 4, with the walkthrough that closes the last two
- Finding: The earlier gap no longer holds.
- Why it matters: Each assumption now has a recorded result or a named check.
- Suggested response: Fixed by the new section.
- Corroborated by: single reviewer

### PR-012: An empty or whitespace-only handoff has no stated reading

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md §Staleness` condition 5, `spec.md §FR-005` and US2 scenario 5, `plan.md §Structure Decision`, and `test-plan.md` O17 and C25 agree that it reads as quiet
- Finding: The earlier gap no longer holds.
- Why it matters: The warning now agrees with the In Flight check on an empty file.
- Suggested response: Fixed across the plan, data model, spec, and test plan.
- Corroborated by: single reviewer

### PR-013: A second end over an untouched scaffold reads as a kept handoff

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md §Staleness` condition 6 (`names_no_first_action` false), `spec.md §FR-005` and US2 scenario 6, `plan.md §Structure Decision`, and `test-plan.md` O18 and C26 agree that it reads as quiet, with In Flight still printing
  - `wfctl/session/_session.py names_no_first_action`: judges only a file carrying the template's title, so a handoff written elsewhere is not silenced
- Finding: The earlier gap no longer holds.
- Why it matters: The design's one-line rule for an unfilled scaffold now holds on a second `end`.
- Suggested response: Fixed across the same four artifacts.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary, §Source Code | covered |
| FR-002 | plan.md §Structure Decision | covered |
| FR-003, FR-004 | plan.md §Summary; contracts/cli.md | covered (PR-001 fixed) |
| FR-005 | plan.md §Structure Decision; data-model.md §Staleness 1-6 | covered (PR-004, PR-012, PR-013 fixed) |
| FR-006 | plan.md §Source Code (beside the In Flight call); contracts/cli.md | covered |
| FR-007 | plan.md §Constraints | covered |
| FR-008 | plan.md §Summary | covered (PR-005, PR-009 fixed) |
| FR-009 | plan.md §Structure Decision | covered (PR-003 fixed) |
| SC-001, SC-002 | quickstart.md; test-plan C13 | covered (PR-002 fixed) |
| SC-003 | data-model.md §Staleness | covered |

## Assumptions challenged

- A refresh always changes the file's bytes. Recorded in `plan.md §Assumptions
  checked`, closed by the walkthrough that compares the two hashes.
- Only the restart appends after a stop. Recorded there with the grep result,
  and it matches the code read in this review.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `last_stop` is rewritten to call `last_stop_event`, so the routing and the
  warning can't disagree about which line is the last stop.
- The hash helper is shared by `end` and `start`, and the heading is one
  constant, so the two sides can't drift.
- An unknown reading (no hash, wrong type, unreadable file) always means no
  warning and never a refusal.
- The new quiet conditions reuse `names_no_first_action`, so the placeholder
  text has one owner.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
