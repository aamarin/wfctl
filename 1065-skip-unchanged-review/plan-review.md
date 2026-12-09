# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4 | technical strategy |
| spec.md | de55f7bb88ca6b6ba0aac2dea5343e203c289741 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 480531d2eacfd39c0bc624beb6104a0e227e6ad0 | design-record index |
| docs/architecture/plan-edit-requires-new-review.md | f3de99cf11f873dde766ca89c014ceaa77b942b4 | accepted record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| research.md | 8ae5cc38fb889c9f0c7d30bdab971217562695c8 | planning evidence |
| data-model.md | 2413b322c57cc95df6e1d54e4ae1cab049e6e408 | planning evidence |
| quickstart.md | d7e0f19bf519c3949e5f0b071759b70b98b1e14d | planning evidence |
| contracts/plan-review-command.md | c4cc7a135bd32c4e958fbbb4008e0c895bc6bdd3 | planning evidence |
| test-plan.md | ad8916928fb30ea73a76531fedc339943c878806 | test plan |
| testing-review.md | be7c231abcffef3c7cfd7e354a8af2ca99521d3c | testing review |
| plan-review.plan.md | 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity (4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4) equals the `plan.md` row of the earlier report, so the copy was the base. The copy and `plan.md` are identical, so the diff is empty.
- Changed since the earlier report: `spec.md` (was ca94799f7766d2f293bd7243b5c1114997e96ff4), `data-model.md` (was 861004d53dd56606d0ed56d773197d9b1589d625), `quickstart.md` (was 99474e96152c8e80b45381ff064fdaf1bfacaea5), and the planned part of `test-plan.md`, with `testing-review.md` rewritten by the testing reviewer, which is expected. Each was re-read in full and the whole of `plan.md` was reviewed against it, since the plan diff is empty. `design.md`, `research.md`, the contract, and the three repository records match their earlier rows. `design.md` lists no level-3 records.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, with the open finding of `testing-review.md` (TR-005) carried in under verification. TR-001 to TR-004 and TR-006 to TR-010 are fixed there, so PR-012 to PR-014 are marked fixed.
- Conditional lenses: security and reliability did not apply, since the change edits agent-facing prose and one test file and crosses no authorization, secret, or data boundary. The one reliability concern, a wrong input match skipping a review, is covered by FR-010 and C15.
- Existing code inspected: none beyond the earlier review's reading of `wfctl/agents/commands/plan-review.md` and `tests/test_plan_review_skill.py`, whose current text the contract's anchors were checked against by that review. This run changed no claim about them.
- Identities: every file was hashed with `cat <path> | git hash-object --stdin`, and no shell hook refused a command. The test plan's planned part computes to 7170251c231c769c1b398196505cf03df80b5278, which equals the `testing-review.md` row. The empty-input sanity value was not needed.
- Reviewers: the lenses above, run in sequence by one agent in a fresh context.

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 1

No BLOCKER findings identified in this review. Fourteen earlier findings are fixed (PR-001 to PR-004, PR-006 to PR-014, PR-016), four of them since the earlier review (PR-012 to PR-014 and PR-016). The open MAJOR is PR-005, carried from TR-005. The open MINOR is PR-015, three stale walkthrough counts in `plan.md`.

## Findings

### PR-001: The input check's "misfires only choose review" sentence goes stale, and P5 has no case (carried from TR-001)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/plan-review-command.md §The input check`: the misfire sentence is reworded
  - `spec.md §FR-010`, `research.md §R5`
  - `test-plan.md` O14, C15, P5; `testing-review.md` TR-001 is fixed
- Finding: The contract now rewrites the sentence and C15 asserts it no longer says a misfire only chooses review.
- Why it matters: The sentence was false after the change, and no case read it.
- Suggested response: Fixed by FR-010, O14, and C15.
- Corroborated by: testing reviewer, adversarial implementation and verification

### PR-002: C7 does not show that the no-run starts no reviewer or writes no `Assessment` (carried from TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C7 and `quickstart.md §Setup`: now check five hashes and that no subagent started
  - `testing-review.md` TR-002 is fixed
- Finding: C7 and the quickstart cover `plan-review.md`, the plan copy, `testing-review.md`, the whole `test-plan.md`, and the scan file.
- Why it matters: SC-001's walkthrough can now fail on the waste it names.
- Suggested response: Fixed.
- Corroborated by: testing reviewer

### PR-003: O7's reused cases show only the test plan routing (carried from TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O7 now lists C16, which reads the `N BLOCKER findings open` rows
  - `tests/test_plan_review_skill.py`: C10 and C11 exist under the names given
  - `testing-review.md` TR-003 is fixed
- Finding: C16 shows the revise and review rows, so SC-004 no longer rests on two tests that read only the test plan routing.
- Why it matters: A rewrite that drops the revise row's input condition now fails a case.
- Suggested response: Fixed.
- Corroborated by: testing reviewer

### PR-004: The owed testing review has no run and the other-reason deferral has no case (carried from TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C17 and `quickstart.md §C17`: remove `testing-review.md` and expect review, and set a `Deferred` reason other than no reviewer could start and expect no run
  - `testing-review.md` TR-004 is fixed
- Finding: Both halves of SC-003's second reason now have a walkthrough.
- Why it matters: SC-003 counts 2 of 2 runs, and both are now run.
- Suggested response: Fixed. The narrower cross-reference gap is carried as PR-012.
- Corroborated by: testing reviewer

### PR-005: E1 in `Escalations` still holds the behavior the user reversed (carried from TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Escalations` E1: "Held: the command reviews on a request in the invocation's arguments, as it does today"
  - `test-plan.md §Open clarifications` and O12: the arguments start no review
  - `spec.md §Clarifications`, `§FR-006`
  - `testing-review.md` TR-005 is open, and the test plan's `Assessment` reads `Verdict: gaps`
- Finding: The test plan states opposite behavior for the same case in two sections. The spec, design, plan, and contract all agree with the second.
- Why it matters: A reader of `Escalations` as in force builds the held behavior, which C13 then fails.
- Suggested response: In `Escalations`, mark E1 answered and drop the held behavior, pointing at the `Open clarifications` line, or remove the entry.
- Corroborated by: testing reviewer

### PR-006: The sign-off outcome has no walkthrough (carried from TR-006)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Assumptions`: O6 has no walkthrough, with a reason
  - `testing-review.md` TR-006 is fixed
- Finding: The testing review accepted the recorded reason, since a sign-off needs a person on the branch. C6 shows the text the agent reads.
- Why it matters: The exclusion is shown as written text, and the gap is now a stated choice.
- Suggested response: Fixed by the recorded reason.
- Corroborated by: testing reviewer

### PR-007: C2's `Shows` cell omits O12 (carried from TR-007)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C2 now shows "O2, O10, O12"
  - `testing-review.md` TR-007 is fixed
- Finding: The obligation and case tables now agree on C2.
- Why it matters: A reader tracing C2 finds the arguments wording.
- Suggested response: Fixed.
- Corroborated by: testing reviewer

### PR-008: The no-run outcome has no rule for a report whose input table cannot be read

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-010` and §Edge Cases: a report with no `## Reviewed inputs` table, or no row left to check, counts as changed
  - `contracts/plan-review-command.md §The input check`: the same rule on the `done` rows
  - `research.md §R5`, `plan.md §Summary`, `test-plan.md` O14 and C15
- Finding: The plan, spec, contract, and test plan now state the rule and give it a case.
- Why it matters: The sign-off path that leaves a `done` pass over an unreadable report now ends in review, not in a skip with nothing compared.
- Suggested response: Fixed. The data model has not caught up, and is PR-016.
- Corroborated by: single reviewer

### PR-009: The contract leaves three passages in the command that the no-run outcome contradicts

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/plan-review-command.md`: now has §The opening list of modes, §User Input, and says "Neither is a reason to write nothing" is gone
  - `wfctl/agents/commands/plan-review.md`: the three passages exist as the earlier review read them
  - `plan.md §Source Code` lists the mode list among the edited passages
- Finding: The contract names each passage and what replaces it.
- Why it matters: A reader who meets the mode list or the arguments line first now reads the same outcome as the table.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-010: The plan's counts and a research claim are stale beside the test plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Technical Context`: 9 new tests, 8 failing first and one guard; `§Project Structure`: O1-O14. These equal C1, C2, C3, C5, C6, C13, C14, C15 and C16, and O1 to O14.
  - `research.md §R1`: now names the scan-annotation case
- Finding: The counts and the R1 claim match the test plan and `_plan_review_scan`.
- Why it matters: The counts read as a closed list an implementer checks against.
- Suggested response: Fixed. A different count that is still stale is PR-015.
- Corroborated by: single reviewer

### PR-011: Freshness of the non-plan inputs now rests on a table the agent wrote

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `research.md §R5`: states the higher cost of a false match, that the table is the reviewer's record, and that wfctl still decides whether `plan.md` matches
- Finding: R5 puts the residual cost on the record and answers it with the rule that anything the check cannot compare counts as changed.
- Why it matters: A later reader sees that the no-run path trades a review for the check's accuracy.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-012: C17 is missing from O9's `Cases` cell (carried from TR-008)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O9 now lists "C7, C8, C9, C17"
  - `testing-review.md` TR-008 is fixed
- Finding: The reference now runs both ways.
- Why it matters: A reader tracing O9 finds all four walkthroughs.
- Suggested response: Fixed.
- Corroborated by: testing reviewer

### PR-013: A refined test plan has no walkthrough on a `done` pass (carried from TR-009)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C8 has a second step that adds a line above `## Assessment` and expects review, and O4 lists C8
  - `quickstart.md §C8` step 3 carries the same step
  - `testing-review.md` TR-009 is fixed
- Finding: The planned part comparison now has its own walkthrough step on a `done` pass.
- Why it matters: The comparison uses its own command and record row, so the `spec.md` step alone did not reach it.
- Suggested response: Fixed.
- Corroborated by: testing reviewer

### PR-014: The absent, gone, and malformed-identity non-match rules have no case (carried from TR-010)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C15 now keeps the four ways a row does not match: a different hash, a file now gone, an `absent` file that now exists, a malformed identity
  - `testing-review.md` TR-010 is fixed
- Finding: One text check now names each of the spec's edge cases, so P5's reason has a case under it.
- Why it matters: On a `done` pass a misread of one skips a review.
- Suggested response: Fixed.
- Corroborated by: testing reviewer

### PR-015: `plan.md` still counts three walkthroughs where the test plan has four

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Technical Context` (Testing): "the three walkthroughs in [quickstart.md]"
  - `plan.md §Project Structure`: "the three walkthroughs" on the `quickstart.md` line
  - `plan.md §Scale/Scope` and `test-plan.md §Completion criteria`: four, C7, C8, C9, and C17
  - `spec.md §Validation Strategy` and `quickstart.md` opening line now say four, C7 to C9 and C17
- Finding: The spec and quickstart are corrected, and the plan still contradicts itself between two sections and the other artifacts.
- Why it matters: A reader who runs the listed walkthroughs by count skips C17, the only run of SC-003's second reason.
- Suggested response: Say four in `plan.md §Technical Context` and `§Project Structure`.
- Corroborated by: single reviewer

### PR-016: The data model's `Changed` result omits the cases FR-010 adds

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md §Input check result`: `Changed` now includes "there's nothing to compare, because the report has no `## Reviewed inputs` table or no row left to check (FR-010)"
  - `spec.md §FR-010`, `contracts/plan-review-command.md §The input check`
- Finding: The data model now classifies a report with nothing to compare as changed.
- Why it matters: An implementer reading the data model alone no longer writes "every checked row matches" over zero rows.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | contract §The input check, §Mode table | covered |
| FR-003 | contract §Mode table, §Section 8 | covered |
| FR-004 | contract §Mode table second `done` row | covered |
| FR-005 | contract §Mode table second `done` row | covered; C17 |
| FR-006 | contract §The paragraph under the table, §User Input | covered; PR-005 |
| FR-007 | contract §The input check | covered |
| FR-008 | contract §The paragraph under the table | covered |
| FR-009 | plan §Constraints | covered; C16 |
| FR-010 | contract §The input check, research R5 | covered |
| SC-001 | plan §Performance Goals, quickstart C7 | covered |
| SC-002 | quickstart C9 | covered |
| SC-003 | quickstart C8, C17 | covered; PR-015 |
| SC-004 | plan §Constraints, C16 | covered |

## Assumptions challenged

- A restart replays `/plan-review` with or without arguments, and both reach the no-run. Explicit in `spec.md §Assumptions` and covered by C7 and C13. Not verified against what `wfctl resume` writes, which design.md lists as an unchecked key assumption.
- A hand back after a no-run cannot reach the auto-continue stall cap. Stated in `research.md` R1, and supported by `plan_review`. Not run under auto-approve, which design.md also leaves unchecked.
- The reviewer's `## Reviewed inputs` table is a sound record of what it read. Stated in `research.md` R5 as an accepted cost, and bounded by the four non-match conditions, which C15 now checks (PR-014).

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The change stays in prose and tests, with no wfctl code, and keeps the decision of whether a review matches `plan.md` in wfctl, as `plan-edit-requires-new-review.md` has it.
- The contract names a test anchor for each changed passage, so a reworded passage still has to end in its outcome.
- A false match on the `done` rows is met by a rule that anything the check cannot compare counts as changed, and R5 records the cost it accepts.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
