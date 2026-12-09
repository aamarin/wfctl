# Testing review: Skip an unchanged plan review

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 7170251c231c769c1b398196505cf03df80b5278 | test plan |
| design.md | 480531d2eacfd39c0bc624beb6104a0e227e6ad0 | design |
| spec.md | de55f7bb88ca6b6ba0aac2dea5343e203c289741 | requirements |
| plan.md | 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4 | plan |
| research.md | 8ae5cc38fb889c9f0c7d30bdab971217562695c8 | research |
| data-model.md | 2413b322c57cc95df6e1d54e4ae1cab049e6e408 | data model |
| quickstart.md | d7e0f19bf519c3949e5f0b071759b70b98b1e14d | walkthroughs |
| contracts/plan-review-command.md | c4cc7a135bd32c4e958fbbb4008e0c895bc6bdd3 | contract |
| issue #1065 | ac23a6248788f30653287c0b6941103a49bf8ec1 | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| docs/architecture/plan-edit-requires-new-review.md | f3de99cf11f873dde766ca89c014ceaa77b942b4 | accepted record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 68b94d3219344a200df70fd7ca7314be78a67285
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: P5, section 8 of the command, FR-008
- Evidence: the earlier report found test-plan.md § Failure families marking P5 `no` while the no-run outcome lets a false input match skip a review, and the "misfires only ever chooses review" sentence going stale with no case.
- Why it matters: code could leave the old safety sentence in place, now false, with every case green.
- Response: fixed. O14 and C15 now own it (FR-010, research.md R5), P5 names C15, and C15 asserts the sentence no longer says a misfire only chooses review and that a report with no `## Reviewed inputs` table or no row left counts as changed.

### TR-002 · MAJOR · fixed

- About: O2, O12, C7
- Evidence: the earlier report found C7 comparing only the report hash and the scan section count.
- Why it matters: a run that started the testing reviewer or rewrote `Assessment` would pass C7.
- Response: fixed. C7 now checks that no subagent started after each replay and that the hashes of `plan-review.md`, `plan-review.plan.md`, `testing-review.md`, `test-plan.md` (whole file) and `scans/plan-review.md` are unchanged, and quickstart.md Setup records the same five.

### TR-003 · MAJOR · fixed

- About: O7, C10, C11
- Evidence: the earlier report found O7 reusing two tests that show only the test plan BLOCKER routing.
- Why it matters: a rewrite could drop the revise row's input condition and leave C10 and C11 green.
- Response: fixed. O7 now lists C16, which reads the `N BLOCKER findings open` rows and asserts revise when every checked input matches and review when one doesn't. C10 and C11 exist in tests/test_plan_review_skill.py under the names the plan gives.

### TR-004 · MAJOR · fixed

- About: O3, SC-003, C3
- Evidence: the earlier report found the owed-review reason shown only by a text check.
- Why it matters: an agent could skip an owed review or review an unowed one.
- Response: fixed. C17 is a walkthrough that removes `testing-review.md` and expects review, and sets the last `Testing adequacy` row to a `Deferred` reason other than no reviewer could start and expects no run. quickstart.md carries both steps. The narrower gap, C17 missing from O9's Cases cell, is TR-008.

### TR-005 · MAJOR · open

- About: Escalations E1, O12
- Evidence: test-plan.md § Escalations E1 still reads "Held: the command reviews on a request in the invocation's arguments, as it does today, and the text says the agent shouldn't supply that request itself ... No obligation tests who may ask until the maintainer answers." The same file's `Open clarifications` says "E1 answered: ... on a `done` pass with nothing changed the command reviews nothing, whatever its arguments say", and O12 expects it.
- Why it matters: the plan states opposite behavior for the same case in two sections, and `Open clarifications` sits outside the planned part. An implementer or the post-code reviewer who reads `Escalations` as in force would build or accept the held behavior, which C13 then fails.
- Response: in `Escalations`, mark E1 answered and drop the held behavior, pointing at the `Open clarifications` line, or remove the entry.

### TR-006 · MINOR · fixed

- About: O6, US1 scenario 2, row 7
- Evidence: the earlier report found no walkthrough for a pass that reads `done` by sign-off.
- Why it matters: a text check shows the exclusion is written down, not that an agent takes the no-run outcome.
- Response: fixed by a recorded reason. test-plan.md § Assumptions now says O6 has no walkthrough because a pass that reads `done` by sign-off needs a person's sign-off on the branch, which the agent can't give. The reason holds, and C6 shows the text the agent reads.

### TR-007 · MINOR · fixed

- About: O12, C2
- Evidence: the earlier report found C2's `Shows` cell omitting O12.
- Why it matters: a reader following C2 wouldn't find O12's "whatever its arguments say" wording.
- Response: fixed. C2's `Shows` cell now reads "O2, O10, O12".

### TR-008 · MINOR · fixed

- About: O9, C17 (cross-reference check 4)
- Evidence: test-plan.md § Cases C17's `Shows` cell names "O3, O9", and § Obligations O9's `Cases` cell lists "C7, C8, C9" without C17.
- Why it matters: a one-way reference. A reader who follows O9 to its cases misses the walkthrough that replays the owed-review and deferral rows on an installed tree.
- Response: fixed. test-plan.md § Obligations O9's `Cases` cell now reads "C7, C8, C9, C17", so the reference runs both ways.

### TR-009 · MINOR · fixed

- About: O4, C3, C8, spec.md US3 scenario 2
- Evidence: test-plan.md § Obligations O4 expects a `done` pass with "a test plan planned part that changed" to review, and shows it by C3 (a table text check) and C8. C8 changes `spec.md` only. spec.md FR-004 and US3 scenario 2 give the planned part comparison as its own reason to review.
- Why it matters: on a `done` pass the planned part comparison now decides review against no-run, and no walkthrough shows an agent taking review when the test plan was refined after the testing review. The comparison uses a separate command and a different record row from the input check, so C8 doesn't reach it.
- Response: fixed. C8 now has a second step that adds a line to `test-plan.md` above `## Assessment` on a fresh copy, replays `/plan-review`, and expects review. O4 lists C8.

### TR-010 · MINOR · fixed

- About: spec.md Edge Cases, O14, C15, P5
- Evidence: spec.md Edge Cases says an input recorded `absent` that now exists, an input recorded with an identity that is now gone, and a malformed identity cell each count as changed. test-plan.md has no obligation or case for them, and P5 names only C15, which covers the missing or empty `## Reviewed inputs` table.
- Why it matters: those three conditions are the input check's non-match rules, and on a `done` pass a misread of one now skips a review instead of costing one more run. The plan's P5 reason ("a report it can't compare counts as changed") rests on them.
- Response: fixed. C15 now says the text keeps the four ways a row doesn't match (a different hash, a file now gone, an `absent` file that now exists, a malformed identity), so one text check names each of the spec's edge cases.

## Disagreements

- E1's answer is a line reading "the user left a forced review out of this change". The skill accepts an `answered:` line from the person `Decides` names, or the maintainer, and the line names "the user". This review treats them as the same person, since the issue and the repository belong to one account, but the files don't show it. O12's outcome rests on spec.md FR-003 and FR-006 as well, so it isn't a finding. #1065's own text asks to show "an authorized explicit re-review"; the plan and spec drop it by that decision, and this review reads the drop as decided.
- C17's second step expects no run for a deferral whose reason isn't "no reviewer could start". spec.md FR-005 states only the review half. The expected outcome comes from the command's existing input-check text ("the other rows decide") together with FR-003, so this review reads it as sourced.
- `wfctl arch context` and `wfctl issue content` were refused in the earlier run. In this run `cat` of the spec folder files and `wfctl issue content 1065` ran, so every identity above was recomputed with `git hash-object --stdin` and matches the plan's `Inputs` table, and the planned part computes to 7170251c231c769c1b398196505cf03df80b5278. One `grep` of the spec folder was refused by the shell hook (it read `four"` in the pattern as a non-read command) and was not worked around; the files were read with the file reader instead. The policy row comes from `docs/architecture/testing-policy.md`, the only file there whose name starts with `testing-policy`; `wfctl arch context` was not run in this review.
