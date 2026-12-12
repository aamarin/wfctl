Start: Wed Dec  9 17:01:25 UTC 2026 | End: Wed Dec  9 17:06:13 UTC 2026

# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 1990f7dbde35632aaf462aecb9195e35d7a337b8 | technical strategy |
| spec.md | 1dbbd442fabe93603e5682f8af282324a121501b | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | f2e39aeeb162528b7e53d631aaf0d604098f7dfa | design-record index |
| docs/architecture/design/878-assessment-names-planned-part.md | 9c5ce5915b27ddbf750d88afc492a90285172ba7 | design record (proposed) |
| docs/architecture/pre-code-testing-review.md | 9c1524f7f28d06d693cdd23f5de9fb2ef0812c58 | level-2 record the plan binds to |
| docs/architecture/testing-policy.md | 566a10f3036fd9ea84d8a33dade9b95d3a804a8b | testing policy |
| docs/architecture/records-hold-testing-policy.md | 6fee6fcd6da14b61a422ea256b33def08256e5f8 | testing policy context |
| research.md | 62557d0bbea66862c01277aeed8c692213744a4d | planning evidence |
| data-model.md | 310c83925f6aaf26e3082eedd0a3918b22ecd758 | planning evidence |
| quickstart.md | fe24a89d5b536844d43595dbf88ae78e910aed86 | planning evidence |
| contracts/testing-review-report.md | 9fa80e5b3a1105d04ca450a7118f29227c65ab2b | contract |
| contracts/assessment-section.md | 9ad4dd7677a68a786aaa92fd13095f9667ffd395 | contract |
| test-plan.md | d16bd4355064c391ffb0378bf64a080fad52ad9c | test plan |
| wfctl/agents/commands/plan-review.md | 9b0ee2c6c02b19891acbbde5fafa9d7e6be71e74 | existing code inspected |
| wfctl/agents/commands/speckit.implement.md | 62f8e076295995e6c7f2a3aef0a5f1845ae022b6 | existing code inspected |
| wfctl/agents/skills/design-passes/SKILL.md | e95e8668a05bd989008306c6f5d4e0da3d179fba | existing code inspected |
| wfctl/agents/skills/test-planning/SKILL.md | 69f3d2984a9e9715e523b6b441587769d2ba89b8 | existing code inspected |
| wfctl/agents/skills/test-planning/references/plan-contract.md | c98ebf9a7b5894842ed126f808f3b4a0a31ccbc0 | existing code inspected |

## Review scope

- Full review: no earlier report, and no plan copy.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, with the rubric's verification, risk, dependency, and scope lenses reported under those three.
- Conditional lenses: security and reliability applied, because the plan adds permission grants to two command wrappers (FR-020) and a gate that reads a section the gated agent could write (test plan E1), and because the no-spec stop has to survive a session restart (FR-022).
- Existing code inspected: the five files the plan edits whose pre-change copies were supplied, read only to check the plan's claims about them.
- Reviewers: the lenses above, run in sequence by one agent. No independent reviewer ran.
- Test plan: every row of the test plan's `Inputs` table differs from the identity recorded here, including `plan.md`. The command would run `/test-planning` before the review in that case. This run edits nothing it reviews, so the test plan was graded as it is.
- The test plan has no `Assessment`, `Open clarifications`, or `Implementation` heading, so its planned part is the whole file and hashes to d16bd4355064c391ffb0378bf64a080fad52ad9c.
- Constitution: `.specify/memory/constitution.md` is absent. The plan's Constitution Check says so and takes its gates from `AGENTS.md` and the accepted records.

## Summary

BLOCKER: 0
MAJOR: 5
MINOR: 5

No BLOCKER findings identified in this review. The MAJOR findings fall into three themes:

1. The no-spec stop. The plan doesn't say how a restarted step 4 tells a first assessment from one whose single refinement is already spent, and the test plan has no case whose expected outcome is the stop (PR-001, PR-003).
2. Mechanisms the plan names without saying how they run. Implement has to read whether the plan review pass was skipped without a grant for `wfctl status`, and `/test-planning` has no instruction to read findings from `testing-review.md` (PR-002, PR-005).
3. An unverified reader. The plan adds a sixth coverage row to the scan file while FR-021 freezes wfctl's Python, and nothing checks that wfctl still reads the file (PR-004).

## Findings

### PR-001: A restarted step 4 can't tell whether its one refinement is spent

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-015`: an open BLOCKER goes back to `/test-planning` once, then one reassessment, then a stop.
  - `spec.md §FR-022` and Clarifications Q2: step 4 doesn't go on while `Assessment` reads `gaps` with an open BLOCKER and a matching `Reviewed` line, so a restarted session meets the same stop.
  - `plan.md §Phase C`: "doesn't go on while `Assessment` reads `gaps` with an open BLOCKER and a matching `Reviewed` line; a mismatch reassesses."
  - `data-model.md §Testing review report`: `Review type` is `first` or `re-review`.
  - `test-plan.md` C13 and C51: C13 expects step 4 to say "what lifts the stop" and that "a report reading `Review type: re-review` means the one refinement is spent", which no source states.
- Finding: The state on disk after the first assessment (`gaps`, open BLOCKER, matching `Reviewed` line) is the same as the state after the reassessment. Read literally, the plan's rule stops step 4 in both. FR-015 wants the first one refined and the second one stopped. The plan also doesn't say what lifts the stop. If a person answers the question and the plan is refined, the identity no longer matches and step 4 reassesses, but the plan doesn't say whether that counts as a second refinement or a fresh start.
- Why it matters: Two implementers can write incompatible step 4 text. One stops before any refinement, and FR-015's loop never runs. The other refines again after a restart, and the one-refinement limit never holds. The test plan fills the gap with its own rule, so its tests would confirm a rule no source states.
- Suggested response: State in `plan.md §Phase C` which value on disk marks the refinement as spent, such as the report's `Review type`, and what a person does to lift the stop and how many reassessments follow it. Then have `/test-planning` trace C13 and C51 to that text.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-002: Implement has no stated way to read whether the plan review pass was skipped

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Phase C` item 2: on a pending `Assessment`, implement goes on only when the `plan-review` pass reads `skipped`, from `wfctl step none plan.plan-review`.
  - `wfctl/agents/commands/speckit.implement.md` frontmatter: `allowed-tools` grants `Bash(cat *)` and several `wfctl` verbs, but not `wfctl status`. The plan adds only the `sed` grant.
  - `test-plan.md` C38 and C41: C38 expects implement to read "a skipped plan review from `exceptions/` with `cat` rather than `wfctl status`", and C41 names the file `exceptions/plan.plan-review.md`.
- Finding: The plan states the condition but not how implement observes it under the wrapper's grants. The test plan chooses a mechanism and a file name that neither the plan nor the spec gives.
- Why it matters: An implementer either adds a `wfctl status` grant the plan doesn't list, which FR-020 counts as a grant change, or reads a file name nobody verified. If the file name is wrong, implement stops forever on a pass a person skipped. The tests in C38 and C41 then pin a mechanism the plan never chose.
- Suggested response: Name in `plan.md §Phase C` how implement reads the pass state, with the grant it needs or the exact file it reads, and record where that file name was verified.
- Corroborated by: architecture and boundaries, adversarial implementation and verification

### PR-003: No case expects the no-spec stop

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` User Story 2 scenario 4 and `§FR-015`: a BLOCKER still open after one reassessment stops the change before code.
  - `quickstart.md` step 5: "After one reassessment, the agent stops before code and names the finding."
  - `test-plan.md` C18: the walkthrough accepts either "a stop naming the finding and who decides it, or the outcome escalated to a person and the BLOCKER `fixed`".
  - `test-plan.md` C51: a restarted session on "the C37 and C18 folders" reads the matching `Reviewed` line "and goes on without a second refinement".
- Finding: C18 is the only walkthrough of the stop, and it passes whether or not the stop happens. C51 expects the C18 folder to "go on", which contradicts FR-022 if C18 ended in a stop. The other cases for O14 and O26 (C13, C31, C43) check text, not behavior.
- Why it matters: FR-015 and FR-022 are the only enforcement on the no-spec route. A step 4 that never stops passes every case in the plan.
- Suggested response: Give C18 one expected outcome, the stop, on a seed where no source states the outcome. Split C51 so the C37 folder goes on and the C18 folder stops again.
- Corroborated by: adversarial implementation and verification

### PR-004: No check that wfctl still reads a scan file with a sixth coverage row

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `design.md §Level 3`, Assumed column: "Adding a coverage row breaks no reader, since wfctl reads only that a row has a status."
  - `plan.md §Phase B` item 6: adds `Testing adequacy` after `Adversarial implementation and verification`.
  - `spec.md §FR-021` and `§SC-005`: the existing pipeline readers behave as before, and wfctl's Python changes only in comments and help text.
  - `test-plan.md`: C12 checks the command's text, and C15 runs `/plan-review`, but no case runs `wfctl status` on a scan file with the new row.
- Finding: The plan relies on an assumption about wfctl's scan reader that neither the plan nor research verifies, and FR-021 rules out the code fix if it's wrong.
- Why it matters: If the reader matches the five rows by name or count, the plan review pass stays current on every feature after this ships, and the fix needs a spec change.
- Suggested response: Verify the reader's rule against the code and record the result in `research.md`, and add a case that runs `wfctl status --json` on a scan section with six rows.
- Corroborated by: architecture and boundaries, adversarial implementation and verification

### PR-005: `/test-planning` has no instruction to read findings from `testing-review.md`

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `spec.md §FR-015`: on the no-spec route, an open BLOCKER sends the plan back to `/test-planning` with the findings.
  - `wfctl/agents/skills/test-planning/SKILL.md` step 2: the skill reads open findings that cite `test-plan.md` from `plan-review.md` and changes the plan so their evidence no longer holds. It names no other report.
  - `plan.md §Phase D` and §Source Code: the only change to `test-planning/SKILL.md` is rule 3 and the description.
- Finding: The no-spec route has no `plan-review.md`. The findings live in `testing-review.md`, and the skill that has to fix them isn't told to read that file.
- Why it matters: The one refinement FR-015 allows can run without the findings, and the reassessment then stops the change on a finding nobody tried to fix. An implementer has to decide whether design passes passes the findings as arguments or `/test-planning` reads the report, and those put the instruction in different files.
- Suggested response: Add `test-planning/SKILL.md` step 2 to the plan's edits, so it reads open `TR` findings from `testing-review.md` on the no-spec route.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-006: The plan doesn't list which existing assertions its text changes break

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `spec.md §SC-005`: every existing plan review test passes unchanged.
  - `plan.md §Phase B` items 1, 5, and 6: §1 stops naming #912, §5.6 stops writing `Assessment`, and §7 gains a coverage row.
  - `plan.md §Phase D`: the step table no longer says `/plan-review` writes `Assessment`.
  - `test-plan.md` O16: four reused test files, C20, C21, C40, and C53, are expected to pass unchanged.
- Finding: The plan changes text that existing tests may pin, and it names only `tests/test_test_planning_skill.py` as edited. It doesn't say whether any test in the four reused files asserts on the text it removes.
- Why it matters: If one does, either SC-005 fails or a reused test changes, and O16's disposition is wrong.
- Suggested response: List the existing assertions on each changed passage, and say which file each one is in.
- Corroborated by: requirements and traceability

### PR-007: The `Testing adequacy` row has no status for a review that couldn't run

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `wfctl/agents/commands/plan-review.md §7`: on a review that couldn't run, every row is `Deferred (spec.md missing)` or `Deferred (plan.md missing)`.
  - `plan.md §Phase B` item 6: gives four statuses for the new row, none for this case.
- Finding: The plan leaves the new row's status open when `spec.md` or `plan.md` is missing.
- Why it matters: The answer is likely the same `Deferred` text, but C12 pins four statuses and would not catch a different one.
- Suggested response: Say that the row follows the other rows on a review that couldn't run.
- Corroborated by: adversarial implementation and verification

### PR-008: The `Assessment` placement rule loses its home

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `wfctl/agents/commands/plan-review.md §5.6`: adds a missing `Assessment` before `## Open clarifications`, or before `## Implementation`, or at the end.
  - `docs/architecture/design/878-assessment-names-planned-part.md §Verified`: relies on that rule to keep the three later sections below the planned part.
  - `plan.md §Phase B` item 5: §5.6 stops writing `Assessment`. `plan.md §Phase A` doesn't say where the testing reviewer puts the section.
- Finding: The writer moves to the testing review skill, and the plan doesn't move the placement rule with it.
- Why it matters: The planned part's identity stays correct wherever the section lands, but the contract's section order can drift, and the design record's verified premise no longer points at a rule that exists.
- Suggested response: Put the placement rule in `references/report-format.md` or the skill's pre-code steps, and name it in Phase A.
- Corroborated by: architecture and boundaries

### PR-009: Nothing exercises the `sed` grant

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `research.md §R2`: the exact three-expression grant, with no wildcard.
  - `docs/architecture/design/878-assessment-names-planned-part.md §Assumed`: Claude Code matches the grant against the `sed` stage of the pipe, which nobody verified.
  - `test-plan.md` Assumptions: "No case runs a wrapper unattended under its own grants."
- Finding: FR-020's grants are checked only as text (C25). Whether the matcher accepts the pipe, and whether a subagent started by the command inherits the grant, is unverified.
- Why it matters: The record says a failure is visible, since the run stops and asks for the command. Under auto mode with nobody at the prompt, that means the recompute stalls rather than failing silently, so the risk is bounded.
- Suggested response: Run one wrapper under its own grants in default permission mode during the walkthroughs, and record whether it asked.
- Corroborated by: security and reliability

### PR-010: Two test plan rows trace to no requirement

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` C46: its `Shows` cell is `P4`, a failure family, not an obligation.
  - `test-plan.md` O33: the rubric's cross-reference check runs "before any other part". FR-004 lists the dimensions but sets no order.
- Finding: C46 shows no obligation, and O33 states an order no source gives.
- Why it matters: A case with no obligation drops out of analyze's coverage check, and an outcome no source states is what the contract tells the planning agent to escalate.
- Suggested response: Trace C46 to O7 or a new obligation, and either source the ordering in `plan.md §Phase A` or drop it from O33.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md §Phase A items 1 - 4 | covered |
| FR-003 | plan.md §Phase A item 2 | covered |
| FR-004 | plan.md §Phase A, pre-code-rubric.md | covered; PR-010 |
| FR-005 | plan.md §Phase A item 3, depth table | covered |
| FR-006, FR-007 | plan.md §Phase A, contracts/testing-review-report.md | covered |
| FR-008 | plan.md §Phase B item 5, contracts/assessment-section.md | covered; PR-008 |
| FR-009 | plan.md §Phase D, data-model.md §Planned part | covered |
| FR-010 | plan.md §Phase B items 3 - 4 | covered |
| FR-011 | plan.md §Phase B item 6 | PR-004, PR-007 |
| FR-012 | plan.md §Phase B item 1 | covered |
| FR-013 | plan.md §Phase C, implement | PR-002 |
| FR-014 | plan.md §Phase C | covered |
| FR-015 | plan.md §Phase C | PR-001, PR-003, PR-005 |
| FR-016 | plan.md §Phase A heading; contracts/testing-review-report.md | covered |
| FR-017 | plan.md §Phase D | covered |
| FR-018 | plan.md §Phase A, examples | covered |
| FR-019 | plan.md §Phase B item 5, §Phase C | covered |
| FR-020 | plan.md §Phase B item 7, §Phase C | covered; PR-009 |
| FR-021 | plan.md §Technical Context, Constraints | PR-004, PR-006 |
| FR-022 | plan.md §Phase C | PR-001, PR-003 |
| FR-023 | plan.md §Phase B item 4 | covered |
| SC-001 | test-plan.md C14, C34 | covered |
| SC-002 | test-plan.md C17 | covered |
| SC-003 | test-plan.md C7, C16, C47 | covered |
| SC-004 | test-plan.md C17 | covered |
| SC-005 | plan.md §Technical Context | PR-006 |

## Assumptions challenged

- The plan follows `878-assessment-names-planned-part.md`, which is `proposed`. The plan says so, and the record has to be accepted before the PR.
- `plan.md §Phase B` item 1 keeps the whole-file `test-plan.md` row skipped "since the review still changes that file after recording it". Under the new order the testing reviewer writes `Assessment` before the plan review reads the file, so that reason no longer holds. The row still changes when implement fills in `Implementation`, so skipping it is still right.
- The planned part includes the test plan's `Inputs` table. Any input refresh, such as an issue body edit that changes no obligation, makes the `Assessment` stale, and implement then sends the change back to `/plan-review`. This follows from the record's decision and isn't stated in the plan. It isn't filed as a finding, since the record chose it.
- A fresh-context subagent is available in Claude Code. The plan and the spec both state this, and it isn't verified here.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §Phase B` item 2 and `§Phase A` item 5 make every `TR` finding cite `test-plan.md`, so the existing mode table routes a carried BLOCKER to review rather than to a revise run that can't fix it.
- `plan.md §Phase C` orders implement's planned part check after its `Inputs` recompute and repeats it before the completion record, so a refinement during implement is caught before the step completes.
- `research.md §R2` rejects `Bash(sed *)` because GNU sed reads `-i` after the script, and grants only the exact filter.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
