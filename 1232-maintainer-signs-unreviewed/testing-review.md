# Testing review: Only the maintainer signs off on unreviewed commits

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | eea80ae81e46131515762ca15293d944fe7cee74 | test plan |
| spec.md | b73ab5d75a06e9169b04889928d526e3446a2b04 | requirements |
| plan.md | 3ff928d4612e3aced79176586a0e74bbbcb83c51 | plan |
| design.md | 2deb267de65229e388a92a835ed234d4e8aa0f58 | design |
| research.md | 0d4dcf1505ecb8c2b1c3e2c4c051261dac2794e2 | research |
| data-model.md | f40e9cf208b7bbe82e28f682e3ea2b29fcf56668 | data model |
| contracts/cli.md | cb1e004f8209922013a6e60fe3d4566439d20c54 | contract |
| quickstart.md | 26feaa0588d3a96af156ff953ffe3d3f3136876f | quickstart |
| issue #1232 | ccfedcd92f2ecc298c15b8275fe532eafd838de3 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/review-round-window.md | 6bbc9adc1c96ea01b2a5deb43925703d5d313c4b | accepted record |
| docs/architecture/maintainer-signs-unreviewed-commits.md | b762459fae86d6e025904f2d950d921929d87be9 | accepted record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of c5a54db1bb64a9b2556eb620b72f3f66759dfcee
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: Obligations table, O17, C23
- Evidence: the earlier report found a case row inside § Obligations and no C23 in § Cases. test-plan.md § Obligations now ends O16, O17, O18, O19 with no case rows, and § Cases holds C23.
- Why it matters: O17 is the plan's one behavior change beyond the removal, and it now has a case that shows it.
- Response: C23 moved into § Cases, and every Cases and Shows cell now resolves in both directions.

### TR-002 · MAJOR · fixed

- About: O7, O8, C11, C13, Completion criteria
- Evidence: the earlier report found C11 and C13 marked reused but unable to pass unchanged. test-plan.md C11 and C13 now name their edits, and Completion criteria reads "unchanged except for the edits C11 and C13 name". Both tests exist (tests/test_evidence.py, tests/test_review_notes_delivery.py).
- Why it matters: an implementer now edits them knowingly, and the edit is named in the plan.
- Response: the edits are named in the two rows and in the criterion.

### TR-003 · MAJOR · fixed

- About: Level 1 table row "last report has a blocker", O18
- Evidence: the earlier report found no obligation for the blocker stop. test-plan.md now has O18 with C24 (every owing group capped) and C25 (another group still has rounds left), each asserting `attention` at `review` and the cap message from `wfctl review start`. Both sources are cited (issue table row 4, design Level 1, FR-004).
- Why it matters: plan.md Approach 2 keeps the stop through `rounds_left_first`, and a branch that dropped it would now fail C25.
- Response: O18, C24, and C25 added.

### TR-004 · MINOR · fixed

- About: O3, C5, P10
- Evidence: test-plan.md C5 now covers a valid file, a malformed file, and an unreadable one (a directory at that path), and P10 names it.
- Why it matters: the unreadable branch is now a case.
- Response: C5 extended.

### TR-005 · MINOR · fixed

- About: C8, C9, C22, Cases `Fails before`
- Evidence: test-plan.md now gives C8, C9, C22 (and the new C23 - C26) a `no` with a reason, and C5 and C6 say yes or no with a reason.
- Why it matters: a reader can tell a regression guard from a missed failing test.
- Response: `Fails before` filled for every new case.

### TR-006 · MINOR · fixed

- About: O8, US3 AS2, record L4
- Evidence: test-plan.md now has O19 and C26, which grants auto-approve, adds rounds, starts the next round, and asserts `auto_approve` is still true.
- Why it matters: the continuation after added rounds is now shown with the mode on.
- Response: O19 and C26 added.

### TR-007 · MINOR · fixed

- About: O9, C15, FR-011
- Evidence: test-plan.md C15 now also asserts the round-cap section of `fanning-out-code-review/SKILL.md` tells the agent to ask with `wfctl ask` and names the three choices.
- Why it matters: deleting the instruction no longer passes.
- Response: C15 extended.

## Changes since the last review

spec.md Validation Strategy now points at the test plan's `Cases` table instead of listing cases, and the plan's spec.md Inputs row was recomputed to b73ab5d7. No case, obligation, or other input changed. spec.md Validation Strategy and the Cases table now agree, and every identity in the plan's Inputs table matches the file on disk. No new finding.

## Disagreements

- plan.md § Validation Strategy still says cases C1 - C9 fail before the change and that C10 - C14 pass unchanged. test-plan.md marks C6, C8, and C9 `no` and C11 and C13 as edited. This is not a gap in the test plan, whose own table is internally consistent, and it belongs to plan-review. The plan sentence does not decide which cases the implementer commits failing first.
