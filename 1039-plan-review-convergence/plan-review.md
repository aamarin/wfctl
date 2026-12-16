# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 3add92160afbc54f5ce25563b30e1bbf27f57280 | technical strategy |
| spec.md | b0e448b9d1b135f1bd56c5c49c8ef611b746065a | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | c9c1210d4e643870e710018c63501185a35681f3 | design-record index |
| docs/architecture/design/1039-plan-majors-resolved-in-review-run.md | 91239bd8056e6c36e5ced6590cf483c0671775e3 | design record |
| docs/architecture/design/1039-plan-repeats-counted-from-report.md | 97c040492409555bb8644ba67f9a9ca6685814fc | design record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record the plan names as a constraint |
| research.md | 9f10692b962ae7cb46bd7ba541542381df293548 | planning evidence |
| data-model.md | 46d26d4e1634b50cb48edc1f7da4835d8c15d317 | planning evidence |
| quickstart.md | 47cc2dee997eb054e29385e79a807caacb729a83 | planning evidence |
| contracts/report-and-handoff.md | 32a5ec92ed10f7df6ca6e3f1c526cfabee884f30 | contract |
| test-plan.md | 23397f1f87229ec7a0653b456a8b29ce889d5107 | test plan |
| testing-review.md | fda95f8d57c3967fd4d3c7bcd81c5b820b8f9cd9 | testing review |
| docs/architecture/scans/1040-evaluation.md | 912ff9d2978325b303b2654e5e119dab113aa59f | planning evidence |
| .agents/skills/resolving-engineering-findings/references/reassessment.md | 8009d9d8a970012d7376f524aa0aea0eb53c672a | shared method reference the plan reuses |
| wfctl/agents/commands/plan-review.md | 99e64c6e42c799df06d1cc2b17eaeeacf9cba4f7 | the #1174 command the plan edits |
| wfctl/agents/commands/speckit.tasks.md | 1120e4aa9ef01ae76d672ac1589f4ebba7ce69c8 | the tasks command `§Design 7` edits |
| plan-review.plan.md | 82e1f215e40d2996bbedcb5da69e0936ab3018a1 | base of this re-review |

## Review scope

- Re-review: the earlier report and the plan copy exist, and the copy's identity equals the earlier report's `plan.md` row, so the diff of the copy against `plan.md` is the base.
- Targeted, as the maintainer set it for this round: whether the corrections for PR-043 to PR-058 resolve them, whether they introduce regressions or contradict the spec or the design records, and the dependencies they touch. Earlier fixed findings were re-checked only where the corrections touch them. A new finding outside the corrections would be raised only at BLOCKER, and none was.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, applied to the changed parts and their dependencies.
- Conditional lenses: security and reliability applied to the changed hold paths (the stop row for maintainer items, the tasks-command check), as in round 4.
- Changed since the earlier report: `plan.md` (§Summary, §Technical Context, §Constitution Check, §Design 3.4, 3.5, 4.1, 4.4, 4.5, 4.6, 4.9, the new 4.10 and 7, §Project Structure, "Open for the maintainer" items 1 to 4, §Limitations items 5 and 6, and `§Reassessment`'s round 4 note). `spec.md`, `design.md`, `test-plan.md`, `testing-review.md`, and both `1039-` records no longer match their rows, so each was re-read and checked against the whole of `plan.md` within the scope above. `research.md`, `data-model.md`, `quickstart.md`, the contract, `plan-review-boundaries`, the #1040 evaluation, `reassessment.md`, and the #1174 command match. The `testing-review.md` row changes on every review, which is expected.
- Issue #1039's body changed, as the invocation said. `wfctl issue content 1039 | git hash-object --stdin` gives 0828a8c95b7fbdffa42db24dd3514b6343b62f08, which matches neither the test plan's `Inputs` row (47bd1ff6…) nor the identity the testing review read (d513d17b…): the body was edited again after the testing review, to split the finding-ownership work package. The issue has no row above, since the command's input check resolves each row as a file. The comment the plan cites, issuecomment-7706987439, was read with `gh api`: authored by `aamarin` at 2026-12-14T16:58:29Z.
- The test plan's `Inputs` rows for `plan.md` (4c9d1e86…) and issue #1039 don't match today. The invocation ruled the testing review out for this round, so this review didn't run `/test-planning`. `/speckit.tasks` already recomputes those rows before generating tasks and runs `/test-planning` on a mismatch, so the refresh is owed there in any case.
- Existing code inspected: `wfctl/agents/commands/plan-review.md` section 1 (every row of the mode table, the handoff paragraph, and the input check); `wfctl/agents/commands/speckit.tasks.md` (frontmatter and the steps before generation); `docs/architecture/vendor-upstream-skills.md` (command wrappers aren't listed as vendored); `git diff 6a8008d8 a31c0539 -- docs/architecture/design/` for what changed in both records.
- Testing review: TR-024 to TR-032 are `fixed` in `testing-review.md`, so PR-043 to PR-051 are marked `fixed`. The open TR-033 is carried as PR-059 at BLOCKER.
- Vocabulary: #1174's handoff line for a finding the check doesn't bear out is called the "declined line" here, as in round 4, so that verdict words stay out of the report.
- Reviewers: one agent in a fresh context, running the lenses in sequence. No second model.
- The plan copy does not match the plan the review read. The worktree guard refused `cp` into the spec folder, which sits in another worktree, and section 5 rules out making the copy by reading `plan.md` and writing it back. `plan-review.plan.md` is left as it was, at 82e1f215e40d2996bbedcb5da69e0936ab3018a1, the round 4 plan.

## Summary

BLOCKER: 1
MAJOR: 1
MINOR: 3

PR-043 to PR-052 and PR-054 to PR-058 are fixed. PR-052 is fixed: "Open for the maintainer" item 3 now records the maintainer's answer to E2, with who and where, and the spec's round 4 clarification and the MAJOR-resolution record's Log carry the same answer.

The one open BLOCKER is PR-059, carried from TR-033. The plan's item 4 answers its scope question with who and where, and the #1039 body and comment bear it out, so in substance it is resolved for this plan. It stays open here because a carried BLOCKER follows its `TR` finding, which is still open in `testing-review.md`. The testing reviewer read the plan before item 4 existed, so closing it takes the next testing review.

The one open MAJOR is PR-053, narrowed. The route it asked for now exists (the `none` row excludes an undecided MAJOR, and `/speckit.tasks` runs `/plan-review` first), but the revise row the plan widens still requires `in_progress` with a BLOCKER annotation, so a `done` pass with an undecided MAJOR matches no row as the edits are written. The new MINORs are a fresh overlap between the widened stop row and the revise row (PR-060, the PR-016 and PR-056 family), `design.md` not tracking the sixth file (PR-061), and the tasks command's grants (PR-062).

## Findings

### PR-001: TR-001, no obligation shows dispositions set under auto-approve reach the PR body

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-001`: fixed
- Finding: Carried from TR-001, which stays fixed.
- Why it matters: Under auto-approve the artifacts O22 names are where the user reads a disposition the agent made alone.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-002: TR-002, no source says how an open MAJOR citing test-plan.md is resolved

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-002`: fixed; `spec.md §FR-019` and `§Clarifications` after round 4; `test-plan.md` E1, O36
- Finding: Carried from TR-002, which stays fixed. E1 is now recorded as an engineering decision under the maintainer's grant, which the spec's round 4 clarification states, so the source still holds.
- Why it matters: The outcome has a source.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-003: TR-003, a skipped or interrupted continuation has no obligation or acceptance

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-003`: fixed; `test-plan.md` O23 `accepted risk`, E2 answered
- Finding: Carried from TR-003, which stays fixed.
- Why it matters: Only a person can accept the way FR-001 fails, and one now has.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-004: TR-004, O14 reuses a case that tests BLOCKER routing, not FR-015

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-004`: fixed
- Finding: Carried from TR-004, which stays fixed.
- Why it matters: A reused case that tests something else shows nothing.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-005: TR-005, C12 doesn't say which mode row it enters

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-005`: fixed
- Finding: Carried from TR-005, which stays fixed.
- Why it matters: The walkthrough has to reach the continuation.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-006: TR-006, C11 doesn't read SKILL.md step 5's required-lens list

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-006`: fixed
- Finding: Carried from TR-006, which stays fixed.
- Why it matters: Step 5 is where lens 8 becomes required.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-007: TR-007, O6 and C6 leave out the user's answers to the table

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-007`: fixed
- Finding: Carried from TR-007, which stays fixed.
- Why it matters: The command can't wait for an answer and ignore it with C6 passing.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-008: TR-008, a dangling Repeats link and the fix-resolves-both edge case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-008`: fixed
- Finding: Carried from TR-008, which stays fixed.
- Why it matters: A dangling link is reported to the user.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-009: TR-009, the Assumption Challenge check reads a section the checked actor writes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-009`: fixed
- Finding: Carried from TR-009, which stays fixed.
- Why it matters: An empty heading doesn't silence the check.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-010: TR-010, no case checks the grants the deferral and the redesign need

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-010`: fixed
- Finding: Carried from TR-010, which stays fixed. The tasks command's grants for `§Design 7` are PR-062.
- Why it matters: A deferral under auto-approve doesn't stop at an unanswered prompt.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-011: TR-011, success criteria have no obligation or disposition

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-011`: fixed
- Finding: Carried from TR-011, which stays fixed.
- Why it matters: Each criterion has a disposition.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-012: TR-012, C12's Shows omits O19

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-012`: fixed
- Finding: Carried from TR-012, which stays fixed.
- Why it matters: The reference runs both ways.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-013: TR-013, no run exercises a chain with an open link

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-013`: fixed
- Finding: Carried from TR-013, which stays fixed.
- Why it matters: A count of all findings rather than `fixed` ones shows.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-014: The Repeats link doesn't say which earlier finding it names

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Design 1.1`, unchanged this round
- Finding: Fixed, unchanged.
- Why it matters: The count doesn't depend on which ID a reviewer picks.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-015: A deferred or declined MAJOR stays open, and the continuation isn't told to skip it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Design 4.1`: the *undecided* MAJOR; `§Design 7` reads the same definition ("no counting `deferred` or [declined] line")
- Finding: Fixed. The new tasks-command step uses the same definition, so it doesn't break the fix.
- Why it matters: No duplicate follow-up issues on later rounds.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-016: Widening the revise row overlaps the section 1 row that stops

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 4.1`: the stop row now requires that no undecided MAJOR is open
- Finding: Fixed for the overlap it named. The stop row's other new clause opens a different overlap, PR-060.
- Why it matters: The mode table needs one row per report.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-017: A security MAJOR put to the user under auto-approve has nothing holding the pass

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Design 3.5` item 1 and `§Design 4.6`
- Finding: Fixed. The materiality test now comes from the command (`§Design 4.10`), which doesn't change the hold.
- Why it matters: The run doesn't go on to tasks with the finding unseen.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-018: The cap table's trigger never fires on the case US5 AS2 describes

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 4.8`, unchanged
- Finding: Fixed, unchanged.
- Why it matters: The case a `done` pass leaves at round 3 is listed.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability; dependency and feasibility

### PR-019: The no-subagent fallback makes a run that loads the skill also edit the plan

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Design 4.9`: the continuation still doesn't run after an in-place review
  - `plan.md` "Open for the maintainer" item 1 now records E3 as an engineering decision under the maintainer's grant, which `spec.md §Clarifications` after round 4 states
- Finding: Fixed. Recasting item 1 from a maintainer answer to an engineering decision changes who the artifacts credit, not the decision, and `plan-review-boundaries` still holds.
- Why it matters: The skill's read-only promise holds on the fallback path.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries; testing review

### PR-020: The attended table takes in BLOCKERs, which the spec doesn't ask for

- Priority: MAJOR
- Category: Scope Expansion
- Status: fixed
- Evidence:
  - `plan.md §Design 4.5`
- Finding: Fixed, unchanged.
- Why it matters: #1174's attended BLOCKER behavior is unchanged.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-021: The contract spells the two lines wfctl reads in a form wfctl doesn't read

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/report-and-handoff.md`, unchanged
- Finding: Fixed, unchanged.
- Why it matters: The contract doesn't lead an implementer to lines wfctl reads as missing.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-022: The plan's test list leaves out C20

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 6`
- Finding: Fixed, unchanged.
- Why it matters: The two lists can't drift.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-023: The command text the continuation contradicts isn't in the edit list

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Design 4.3`; `test-plan.md` C34
- Finding: Fixed, and C34 now reads the five places.
- Why it matters: The command won't contradict itself after the edit.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-024: File counts and #1040 references disagree across the artifacts

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Summary`, `§Technical Context`, `§Project Structure` now say six files
- Finding: Fixed in `plan.md`. `design.md` still says five, which is PR-061.
- Why it matters: C17 asserts what `§Design 5` says.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-025: Reading the plan's complexity table is in the design's scope and dropped from the plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 3.4` and `§Design 4.10`
- Finding: Fixed. The rubric reads "the plan's own table of justified complexity", and the command names `## Complexity Tracking`.
- Why it matters: Lens 8 reads the input the template gives it.
- Suggested response: Fixed.
- Corroborated by: scope and simplicity

### PR-026: The Assumption Challenge check runs only in a re-review

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 2.3`; `spec.md §FR-011`
- Finding: Fixed, unchanged.
- Why it matters: A copy mismatch doesn't skip the check.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation; architecture and boundaries

### PR-027: TR-014, O22 leaves out the reassessment's place in the PR body under auto-approve

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-014`: fixed
- Finding: Carried from TR-014, which stays fixed.
- Why it matters: The reassessment is named among the traceable artifacts.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-028: TR-015, the completion criteria leave out C22, C23, E1, and E2

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-015`: fixed
- Finding: Carried from TR-015, which stays fixed.
- Why it matters: Done is checkable against the criteria.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-029: TR-016, O3's Cases omits C16

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-016`: fixed
- Finding: Carried from TR-016, which stays fixed.
- Why it matters: The reference runs both ways.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-030: TR-017, O14's disposition holds two values

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-017`: fixed
- Finding: Carried from TR-017, which stays fixed.
- Why it matters: Each row has one disposition.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-031: The plan doesn't say which part of its design waits on the maintainer's answers to E1 and E2

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` "Open for the maintainer" items 2 and 3: E1 settled as an engineering decision, E2 answered
- Finding: Fixed. Both items now say how they were settled.
- Why it matters: Tasks cut from the plan don't answer E1 or E2 by default.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-032: TR-018, the interim rule for a MAJOR citing only test-plan.md has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-018`: fixed
- Finding: Carried from TR-018, which stays fixed.
- Why it matters: The rule tasks implement has an obligation.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-033: TR-019, C27 and C10 look for skills under the gitignored .agents/skills/

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-019`: fixed
- Finding: Carried from TR-019, which stays fixed.
- Why it matters: CI checks the shipped tree.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-034: TR-020, O28 cites an open question, and E3 omits the spec's other outcome

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-020`: fixed
- Finding: Carried from TR-020, which stays fixed.
- Why it matters: O28 rests on a decided source.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-035: TR-021, C24 is new with an empty Fails before

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-021`: fixed
- Finding: Carried from TR-021, which stays fixed.
- Why it matters: A reader can tell C24 is meant to fail first.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-036: TR-022, C29's one-section fixture can't show a review count per branch

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-022`: fixed
- Finding: Carried from TR-022, which stays fixed.
- Why it matters: The case can tell a count of reviews from the latest review.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-037: TR-023, C20 shows O20, and O20 lists no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-023`: fixed
- Finding: Carried from TR-023, which stays fixed.
- Why it matters: The reference runs both ways.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-038: The spec still counts a Repeats chain and limits the check to a re-review

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §US3`, `§FR-010`, `§FR-011`, `§Key Entities`; `design.md §How the repeat count works`
- Finding: Fixed, and `design.md` no longer says "chain" anywhere.
- Why it matters: The spec and plan describe one count.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability; testing review

### PR-039: The security hold reuses report-block, which records a host refusal and which the agent can lift itself

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Design 3.5`, `§Design 4.6`, `§Limitations` item 1
- Finding: Fixed. The stop row extension (`§Design 4.6` item 3) changes what the run says while the hold stands, not the hold.
- Why it matters: The spec's security edge case rests on wfctl's existing reader.
- Suggested response: Fixed.
- Corroborated by: security and reliability; dependency and feasibility

### PR-040: Nothing that writes the PR body is told to read the dispositions

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `spec.md §Out of scope`; `plan.md §Design 4.5`; `design.md §Scope` Out item 9
- Finding: Fixed, unchanged.
- Why it matters: The plan doesn't instruct a step nobody runs.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries; requirements and traceability

### PR-041: Which revise-row clauses gain MAJOR, and what the run does after revising, are unstated

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Design 4.1`; `test-plan.md` O26, C26 now give both branches
- Finding: Fixed. The revise row's state cell is PR-053.
- Why it matters: Two implementers widen the same clause.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-042: The plan calls E2 an accepted risk, and no one has accepted it

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` "Open for the maintainer" item 3 now records the maintainer's acceptance, with where
- Finding: Fixed. The plan now calls E2 an accepted risk because a person accepted it.
- Why it matters: A PR body copied from the plan claims only a ruling a person made.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-043: TR-024, C31 checks that a maintainer item is unanswered, not that its answer names who and where

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-024`: fixed
  - `test-plan.md` O35, C31, P5: an answer without who and where counts as no answer; `plan.md §Design 3.5.2` says the same
- Finding: Carried from TR-024, now fixed.
- Why it matters: The reviewer is the only check on an answer the agent writes.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-044: TR-025, O26 and C26 stop after revising either way

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-025`: fixed
  - `test-plan.md` O26, C26: hand back when `plan.md` was edited, stop when it wasn't; matches `plan.md §Design 4.1`
- Finding: Carried from TR-025, now fixed.
- Why it matters: The PR-041 fix has a case.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-045: TR-026, no case reads the five command sentences that must name the continuation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-026`: fixed
  - `test-plan.md` C34 reads the five places `plan.md §Design 4.3` lists
- Finding: Carried from TR-026, now fixed.
- Why it matters: The command can't contradict itself with every case passing.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-046: TR-027, no case pins the `### <first ID>` heading the command writes and the skill matches

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-027`: fixed
  - `test-plan.md` C9, C10, P4
- Finding: Carried from TR-027, now fixed.
- Why it matters: Both sides of the heading are read.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-047: TR-028, O10 and C10 omit that the reassessment's item 3 reads the report

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-028`: fixed; `test-plan.md` O10, C10; `plan.md §Design 4.4` now says "family"
- Finding: Carried from TR-028, now fixed.
- Why it matters: Item 3 is answered from the report.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-048: TR-029, plan-review-boundaries has no Inputs row in the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-029`: fixed; `test-plan.md §Inputs` row at d42bf897…, which matches the file
- Finding: Carried from TR-029, now fixed.
- Why it matters: A change to the record O28 rests on sends the test plan back.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-049: TR-030, C29 is marked Fails before yes, and no text makes it pass

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-030`: fixed; `test-plan.md` C29 `Fails before` "no"
- Finding: Carried from TR-030, now fixed.
- Why it matters: The completion criterion can be met.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-050: TR-031, no case shows O36's "edits plan.md for none of it"

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-031`: fixed; `test-plan.md` C32
- Finding: Carried from TR-031, now fixed.
- Why it matters: Routing the MAJOR and also editing `plan.md` fails C32.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-051: TR-032, no case checks the family definition is written in report-format.md alone

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md §TR-032`: fixed; `test-plan.md` C9
- Finding: Carried from TR-032, now fixed.
- Why it matters: The PR-021 family's drift can't come back unseen.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-052: An item in "Open for the maintainer" has no answer, so the plan's own rule makes it a BLOCKER

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md` "Open for the maintainer" item 3: "Answered: the maintainer, in the conversation on 2026-12-14, accepted the risk until #1159 delivers the finding record", with the condition that every MAJOR is resolved or escalated from the persisted report before tasks, and that this survives a restart and a compaction
  - `spec.md §Clarifications` after round 4 records the same answer; the record `1039-plan-majors-resolved-in-review-run` Log has the 2026-12-14 `revised` line and its Consequences name the two prose steps
  - `test-plan.md` E2 answered, O23 `accepted risk`
- Finding: The item names who (the maintainer) and where (the conversation on 2026-12-14), which is what FR-017 and `§Design 3.5.2` ask. A conversation can't be checked afterwards, which `§Limitations` item 2 names, but the spec, the record, and the test plan carry the same answer and condition, so the answer has a durable trace. The condition the answer attaches is carried out by `§Design 4.1` and `§Design 7`, and the gap left in `§Design 4.1` is PR-053.
- Why it matters: The hold was waiting on a person, and a person answered.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability; security and reliability

### PR-053: After an in-place review, the undecided MAJORs wait for a run no mode row starts

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Design 4.1`: the `none` row gains "and no undecided MAJOR is open"; "A `done` pass with an undecided MAJOR then selects the revise row"; the revise row's only listed change is its third clause, "or an undecided MAJOR is open"
  - #1174 command section 1: the revise row's first cell is "`in_progress`, annotation `N BLOCKER findings open`", and the two `done` rows are the `none` row and the review row for a changed input or an owed testing review
  - `plan.md §Design 7`: `/speckit.tasks` runs `/plan-review` first when an open MAJOR is undecided; `spec.md §Edge Cases` first item; the record's Consequences item 1; `plan.md` "Open for the maintainer" item 3 names `§Design 4.1` as half of how the maintainer's condition is met
  - `test-plan.md` O38, C35: "a `done` pass with an undecided MAJOR selects the revise row"
- Finding: The route the round 4 finding asked for now exists. The spec's edge case, the record, and `§Design 7` agree, and the tasks command sends the pipeline back before tasks. One link is missing. As the edits are listed, a `done` pass with no annotation, matching inputs, no owed testing review, and an undecided MAJOR matches no row: the `none` row now excludes it, the `done` review row needs a changed input, and the revise row still requires `in_progress` with a BLOCKER annotation. `/speckit.tasks` would then call a `/plan-review` with no mode, and the plan's sentence that the pass "then selects the revise row" has no row edit behind it. The input check paragraph names the `done` rows it runs on, so it would also need to cover the new case.
- Why it matters: This is the route the maintainer's E2 acceptance depends on. An implementer who makes exactly the listed edits leaves it undefined. C35 would probably catch it, but the plan is what tasks are cut from.
- Suggested response: In `§Design 4.1`, name the revise row's first-cell change: it also matches `done` with no annotation, every checked input matching, no testing review owed, and an undecided MAJOR open. Or add a separate `done` row that selects revise. Say that the input check covers it like the other `done` rows.
- Corroborated by: adversarial implementation; requirements and traceability

### PR-054: The rubric would name wfctl's own plan sections and skills, which the skill keeps out

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Design 3.4` item 4 and `§Design 3.5`: the rubric reads "the plan's own table of justified complexity", "an item the plan reserves for a named decision-maker", and "the materiality test the invoking command names", and "names no section, skill, or template heading of this pipeline"
  - `plan.md §Design 4.10`: command section 4 gains the three names; `test-plan.md` O11, O35, C11, C31 read both places and assert the rubric doesn't name them
- Finding: Fixed as suggested. The split matches `plan-review-boundaries §Decision`.
- Why it matters: The method stays pipeline-neutral.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-055: A maintainer-decision BLOCKER loops through revise until the stall count stops it

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Design 4.1`: the stop row also matches when each open BLOCKER is declined or an unanswered "Open for the maintainer" item, and names the items that wait; `§Design 4.6` item 3 points to it; `test-plan.md` O40, C37
- Finding: Fixed. The run now says it waits on the maintainer. Recording an answer edits `plan.md`, so the pass reads stale and the next run reviews, and the stop row doesn't trap it. That the new clause overlaps the revise row is PR-060.
- Why it matters: The user sees the right cause.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation; security and reliability

### PR-056: "The revise row wins" doesn't make the stop row and the revise row disjoint

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 4.1`: the stop row "matches only when no undecided MAJOR is open"; `test-plan.md` C26
- Finding: Fixed for the declined-BLOCKER case it named. See PR-060 for the maintainer-item case.
- Why it matters: The table matches one row per report in that case.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-057: Leftover restatements of the count after the drift redesign

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Constitution Check`: "the report's `Repeats` family"; `§Design 4.4`: "the earlier findings in the family"
  - `design.md §Decisions for the maintainer` item 1: "the five changes above"; item 3: "the `Repeats` family is in the report"
  - the record `1039-plan-repeats-counted-from-report §Decision`: "an earlier finding in the report that a revision fixed", matching FR-009
- Finding: Fixed in all three places. The `design.md` file count is a different leftover, PR-061.
- Why it matters: The next change to the rule edits one file.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-058: A declined MAJOR's check lives only in the handoff, which isn't pushed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Design 4.5`: the check "stays only in the handoff line, which `wfctl store specs` doesn't push, until #1159"; `§Limitations` item 5
- Finding: Fixed as suggested. The plan no longer claims every disposition outlasts the session.
- Why it matters: The claim matches what is stored.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-059: TR-033, the test plan's issue #1039 row is stale, and the edited issue asks for a disposition at every priority

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-033`: open, `Decides: maintainer`
  - `test-plan.md §Inputs`: `issue #1039 | 47bd1ff6a2ef406db6276cf71148ea2e266f039c`; the issue body now hashes to 0828a8c95b7fbdffa42db24dd3514b6343b62f08; `test-plan.md §Assessment` "Verdict: gaps", TR-033
  - `plan.md` "Open for the maintainer" item 4: the maintainer kept this branch to BLOCKER and MAJOR findings and moved MINOR dispositions to #1184, "in the conversation on 2026-12-14", linking issuecomment-7706987439
  - issue #1039 as it reads now: the work package says "Give every open BLOCKER and MAJOR finding an owner and a disposition … The `1039-plan-review-convergence` branch delivers this. MINOR findings are still recorded in each report, with no new resolution or review obligation", and #1184 is a separate work package; the comment, by `aamarin` at 2026-12-14T16:58:29Z, says the same and that escalating a finding a re-review reports again "stays here for BLOCKER and MAJOR findings, through the `Repeats` field"
  - `spec.md §FR-015`, `§Edge Cases` last item, `§Out of scope`; `test-plan.md` O24, C24
- Finding: Carried from TR-033 at BLOCKER. Judged against this plan, the recorded answer resolves the question TR-033 put to the maintainer. It names who and where, the where is a checkable issue comment, and the issue body now agrees with FR-015 and O24, so no obligation reads against the issue any more. What TR-033 asked for and the plan doesn't do is refresh the `Inputs` row, which item 4 defers by the maintainer's ruling. Item 4 also leaves out the second half TR-033 named, escalating a finding a re-review reports again with no change, which the comment places on this branch through `Repeats`. The finding stays open here only because the command ties a carried BLOCKER to its `TR` finding, and TR-033 is still open in `testing-review.md`. The testing reviewer read `plan.md` at 4c9d1e86…, before item 4 was written.
- Why it matters: Until the testing review records TR-033 as fixed, this report's count holds the pass. Nothing in the plan itself still needs a maintainer decision.
- Suggested response: Run the testing review on the next round. `/test-planning` refreshes the issue and `plan.md` rows first, as section 4 item 6 and `/speckit.tasks` both require for a mismatched row. The testing reviewer then reads item 4 and the issue as they stand. Optionally, add one clause to item 4 saying the re-reported-finding half stays here through `Repeats`, as the comment says. Don't change O24.
- Corroborated by: testing review; requirements and traceability

### PR-060: The stop row's maintainer-item clause overlaps the revise row

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Design 4.1`: the stop row "also matches a report whose open BLOCKERs are each either [declined] or an unanswered 'Open for the maintainer' item", and the plan says "it and the revise row never match one report"
  - the revise row's clause, unchanged for BLOCKERs: "an open BLOCKER has no [declined] entry at the current `plan.md` identity"
  - `test-plan.md` P11: "no two rows match one report"; C37
- Finding: A maintainer-item BLOCKER has no declined entry, so a report whose only open BLOCKER is an unanswered maintainer item, with no undecided MAJOR, matches both the widened stop row and the revise row. The stop row comes first in the table, so in practice it probably wins, but the plan claims the rows are disjoint, and PR-016 and PR-056 were about this kind of claim. This is the third finding in that family, after two fixes, so by the plan's own rule, once it ships, the next fix is due a reassessment.
- Why it matters: Small. An implementer who trusts the disjointness claim leaves the overlap in place, and C37 passes on it.
- Suggested response: Exclude maintainer items from the revise row's BLOCKER clause ("an open BLOCKER that is neither declined at the current identity nor an unanswered 'Open for the maintainer' item"), or state that the table's rows are read top to bottom and the first match wins.
- Corroborated by: adversarial implementation

### PR-061: design.md still says five files and doesn't describe the tasks-command step

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §Design levels` item 4: "The change lands in five files", listing them without `speckit.tasks.md`
  - `plan.md §Summary`, `§Technical Context`, `§Project Structure`: six files, including `wfctl/agents/commands/speckit.tasks.md`
  - `design.md §How the MAJOR resolution runs` doesn't mention the `none` row change or `/speckit.tasks` running `/plan-review` first; the record it points to does, in Consequences
- Finding: The round 4 corrections updated the plan and the record and left `design.md` one file behind. Same kind of drift as PR-024 and PR-057.
- Why it matters: Small. A reader of `design.md` alone misses the second file the E2 condition depends on.
- Suggested response: Say six in `§Design levels` item 4 and name `speckit.tasks.md`. Point `§How the MAJOR resolution runs` at the record's Consequences for the two prose steps.
- Corroborated by: requirements and traceability

### PR-062: The tasks command's new step needs a grant it doesn't have

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md §Design 7`: the command reads "the handoff's `## In Flight` lines"
  - #1174 command section 1: the handoff is `$(wfctl state-dir)/session-summary.md`
  - `wfctl/agents/commands/speckit.tasks.md` frontmatter `allowed-tools`: grants `Bash(cat *)` and `Bash(wfctl feature-paths*)`, not `Bash(wfctl state-dir*)`
  - `test-plan.md` P7 lists C5, C27, and C10, which cover the plan-review command's grants only
- Finding: The tasks command needs `wfctl state-dir` to find the handoff. The plan lists no frontmatter change for it, and no case checks the grant.
- Why it matters: Small. An unattended run can stop at a permission prompt or skip the handoff read and treat every MAJOR as undecided. That costs a `/plan-review` run, not a missed MAJOR.
- Suggested response: Add `Bash(wfctl state-dir*)` to `speckit.tasks.md`'s `allowed-tools` in `§Design 7`, and let C36 assert it.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Design 4.3, 4.7, 7 | covered; PR-053 |
| FR-002 | plan.md §Design 4.7 | covered |
| FR-003 | plan.md §Design 4.1, 4.7 | covered; PR-060 |
| FR-004 | plan.md §Design 4.2 | covered |
| FR-005 | plan.md §Design 4.5 | covered |
| FR-006, FR-006a | plan.md §Design 4.1, 4.3 | covered |
| FR-007 | plan.md §Design 4.3 | covered |
| FR-008 | plan.md §Design 1.1 | covered |
| FR-009 | plan.md §Design 2.2 | covered |
| FR-010 | plan.md §Design 4.4, 4.5 | covered |
| FR-011 | plan.md §Design 2.3 | covered |
| FR-012 | plan.md §Design 2.1, 3, 4.10 | covered |
| FR-013 | plan.md §Design 4.8 | covered |
| FR-014 | plan.md §Design 1.2 | covered |
| FR-015 | plan.md §Technical Context, "Open for the maintainer" item 4 | covered; PR-059 |
| FR-016 | plan.md §Design 5 | covered |
| FR-017 | plan.md §Design 3.5, 4.1, 4.6, 4.10 | covered; PR-060 |
| FR-018 | plan.md §Design 3.5, 4.10 | covered |
| FR-019 | plan.md §Design 4.3 | covered |
| US2 AS4, US1 AS5 | plan.md §Design 4.5, §Limitations 5 | covered |
| SC-001 - SC-005 | test-plan.md O29 - O33 | covered |
| Edge case: no subagent | plan.md §Design 4.9, 4.1, 7 | PR-053 |
| Edge case: security MAJOR | plan.md §Design 3.5, 4.3, 4.6 | covered |
| Edge case: a decision needs the maintainer | plan.md §Design 4.1, 4.6 | covered; PR-060 |
| Edge case: dangling Repeats | plan.md §Design 1.1, 4.4 | covered |
| Edge case: MINOR findings | spec.md §Edge Cases, plan.md "Open for the maintainer" item 4 | covered; PR-059 |
| E2 acceptance condition (before tasks, survives restart and compaction) | plan.md §Design 4.1, 7, §Limitations 6 | PR-053, PR-062 |

## Assumptions challenged

- The maintainer's E2 answer is met by two prose steps that read the report on disk. True for `§Design 7`, which reads `plan-review.md` and the handoff, both on disk. The second step, the mode table selecting revise for a `done` pass, isn't fully written (PR-053). `§Limitations` item 6 names that neither step is deterministic.
- The tasks-command check isn't a new gate (#100, "No new gate"). It is a prose precondition in a wfctl command wrapper, of the same shape as that command's existing check that sends a stale test plan to `/test-planning`, and the record's Consequences now name it. Not a new wfctl hold, so no conflict with the record's Considered item 1.
- Editing `speckit.tasks.md` doesn't touch a vendored file. True: `vendor-upstream-skills` lists `speckit-tasks` (the skill) as upstream and says the command wrappers under `wfctl/agents/commands/` aren't listed.
- Recasting "Open for the maintainer" items 1 and 2 as engineering decisions takes them out of the BLOCKER test. True, since the rubric test reads items the plan reserves for a named decision-maker, and the spec's round 4 clarification records the grant they rest on. Those two items now sit in a section headed for the maintainer while saying they aren't reserved for one. A reviewer applying `§Design 3.5.2` literally could read them as unanswered. Their text says otherwise, so this isn't raised.

## Reviewer disagreement

- None identified. One agent ran every lens. This review agrees with the testing review's round 5 resolutions of TR-024 to TR-032, and with its reading of TR-033 as written against the plan it read. The difference is only that this review read item 4, which came later.

## Strengths worth preserving

- Each round 4 correction cites the finding it answers, and the corrections stay inside existing mechanisms: the mode table, the tasks command's existing pre-generation checks, and `§Limitations`. No new stored state or wfctl reader.
- The E2 answer and its condition are carried consistently in the plan, the spec's clarifications, the record's Log and Consequences, and the test plan's E2 and O23.
- The rubric is pipeline-neutral again, and the command's section 4 is the one place that names this pipeline's sections and skills.
- Item 4 cites an issue comment for the scope ruling, which `§Limitations` item 2 calls the checkable kind of answer, and the comment and body bear it out.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
