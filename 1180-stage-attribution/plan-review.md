# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | ed3d98a5b47adc41b02ad90c19e340ee322514e8 | technical strategy |
| spec.md | cb7e9ace938a3e79393707261f9113a8d408063a | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 12e49d189eba6642120ec2e1c214574f40e24ea4 | design-record index |
| docs/architecture/call-activity-from-evidence.md | ef46b0e3b2c4278fc907c24f171742667dc0f12d | design record |
| docs/architecture/step-events-carry-task-counts.md | 7e8d882254902e2c66af1a46ceb28df426544c06 | design record (proposed) |
| docs/architecture/design/1180-activity-evidence-ladder.md | ee7e1bb0eac916ffd4b8a45994f368502a96cc0e | design record |
| research.md | 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324 | planning evidence |
| data-model.md | 47720007f7074def5596539feea316a0ba6b3ac8 | planning evidence |
| quickstart.md | a21044f0f691e58488baca51110f1f7dba6244c2 | planning evidence |
| contracts/measurement-summary.md | 95699c8abf7ece617de6e2fa1eb7846eeee9ab39 | contract |
| test-plan.md | 3ecda494790abb35be4f80b1b72c221b76164dd4 | test plan |
| testing-review.md | 91ba1c464cc4e77e389ca8111cad971c5f1b2188 | testing review |
| plan-review.plan.md | 63aa936b7617bc0fca09683abb8a0ef765616baf | base of this re-review |

## Review scope

- Re-review: the earlier report exists, and the plan copy's identity equals its `plan.md` row
- Changed since the earlier report: `plan.md §Where each rule's evidence comes from`, three bullets: the concurrency bullet (reworded to "each session's span"), the undeclared-step bullet (replaced by a bullet mapping every step that isn't built in to position `implementation`), and the rule 10 bullet ("any step that isn't built in" in place of "any step the repository declares"). Reviewed together with `§Constitution Check` (the records-only import rule), the position bullet beside them, `data-model.md §Label`, `contracts/measurement-summary.md §breakdowns.position`, `spec.md FR-006` and `FR-007`, and every requirement trace row that points into the section.
- Inputs that no longer match their earlier rows, each re-read in full with the whole of `plan.md` reviewed against it: `test-plan.md` and `testing-review.md`. Every other row matches. The test plan's planned part, c93db780ef05eec8839b68e35351ea0d7982b441, equals the `test-plan.md (planned part)` row of `testing-review.md`.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification (with verification, risk, dependency, and scope folded in)
- Conditional lenses: security and reliability did not apply as a trust-boundary lens. The feature reads local records and writes local files, and crosses no authorization or secret boundary. The data-protection rule it touches, that records never hold a command (`measurement-evidence-kept-with-specs`), was reviewed under the adversarial lens at the earlier review (PR-001, fixed), and the changed bullets don't touch it.
- Existing code inspected: none beyond the earlier review. The new bullet's claim that `extraction_record` keeps only the `wfctl.json` blob ID is the one the earlier review checked for PR-029.
- Constitution: `.specify/memory/constitution.md` is absent; the review went on without it
- Testing review: `testing-review.md` reports TR-001 to TR-026 and TR-029 fixed, and TR-027 (MAJOR), TR-028 (MINOR), TR-030 (MAJOR), TR-031 (MINOR), and TR-032 (MINOR) open. PR-032 is marked fixed with TR-029; the three still open are carried as PR-030, PR-031, and PR-033, and the two new ones as PR-034 and PR-035.
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 4

No BLOCKER findings identified in this review. 3 earlier findings are fixed: PR-032 (carried from TR-029) and PR-029, by the plan's new rule that every step that isn't built in maps to position `implementation`, which matches `data-model.md §Label` and the contract's six position keys and needs no list of declared steps; and PR-028, by the reworded concurrency bullet. The open MAJOR findings are both carried from the testing review: C29's rule pairs (PR-030) and SC-001's missing obligation (PR-033). The open MINOR findings are the data model's never-completed window closers (PR-027, the plan's own, unchanged since `data-model.md` is unchanged), and three test plan wording and coverage gaps carried from the testing review (PR-031, PR-034, PR-035).

## Findings

### PR-001: A new event field changes the event's ID, so re-collection duplicates events and keeps the command text

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Record identity and migration` items 1 - 3: the digest keeps its current input with `step` raw, `seconds` and the trimmed step are left out of it, and `merge` trims every stored `event` record's step through a shared `_records.step_name`
  - `spec.md FR-013`; `data-model.md §Record changes`, `step` row; `test-plan.md §Cases C24`, `C25`
- Finding: the plan before the earlier review let the new fields and the trimmed step move every event's ID.
- Why it matters: a re-collection doubled verify runs and sign-offs and kept the `end` event's command text.
- Suggested response: fixed by `plan.md §Record identity and migration`; unchanged in this revision.
- Corroborated by: adversarial implementation, requirements and traceability (SC-005)

### PR-002: The summary half of FR-019 is not in the plan

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `plan.md §Measuring time (FR-019)`
- Finding: an earlier plan located FR-019 in `_claude.py` alone.
- Why it matters: an implementer would have met C23 failing with no file named.
- Suggested response: fixed; unchanged in this revision.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: No rule reads the `session` the collector is asked to keep on events

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence: `spec.md FR-013`, `US4`; `research.md R2`; `plan.md §Where each rule's evidence comes from`, the coordinator sessions bullet
- Finding: an earlier plan kept a field with no reader.
- Why it matters: it was one cause of PR-001.
- Suggested response: fixed by dropping the field.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-004: `_activity.py` needs `_PLANNING_STEPS`, which lives in `_summary.py`

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, first bullet
- Finding: the import claim was false until the set moved.
- Why it matters: a circular import.
- Suggested response: fixed.
- Corroborated by: architecture and boundaries

### PR-005: Rule 10 gives no activity for positions `review`, `pre-open`, and `complete` before a review run

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `spec.md FR-006`; `plan.md §Where each rule's evidence comes from`, the rule 10 bullet
- Finding: no rule covered those positions before a review run.
- Why it matters: it left a mapping to the implementer.
- Suggested response: fixed.
- Corroborated by: adversarial implementation

### PR-006: Which records bound a run window is left open

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the run window bullet
- Finding: an earlier plan let the window come from the run records or the events.
- Why it matters: it changed which calls read `run-never-completed`.
- Suggested response: fixed. The data model's closers are PR-027.
- Corroborated by: adversarial implementation

### PR-007: The verification rule's commands are wider than the design lists

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the rule 4 bullet; `test-plan.md §Cases C10`
- Finding: an earlier plan didn't say which set rule 4 reads.
- Why it matters: it moved `pre-open` calls between two labels.
- Suggested response: fixed.
- Corroborated by: requirements and traceability

### PR-008: "The coordinator's label at the subagent's first call" has two readings

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the rule 9 bullet
- Finding: an earlier plan didn't say which reading rule 9 used.
- Why it matters: it decided whether a subagent inherits a single call's flag.
- Suggested response: fixed.
- Corroborated by: adversarial implementation

### PR-009: The hold on #1159 has no fallback

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `plan.md §Implementation order`, last paragraph
- Finding: an unattended run had nothing to do next at step 1.
- Why it matters: a stalled pipeline.
- Suggested response: fixed.
- Corroborated by: single lens

### PR-010: TR-001, the `attribution` block and `outcome.verify` `seconds` have no case

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C9`, `C10`; `testing-review.md TR-001`: fixed
- Finding: carried from TR-001.
- Why it matters: code omitting the block passed every planned case.
- Suggested response: fixed by C9 and C10.
- Corroborated by: testing review

### PR-011: TR-002, C13 doesn't assert that classification changes no record

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C13`; `testing-review.md TR-002`: fixed
- Finding: carried from TR-002.
- Why it matters: FR-017's invariant went unverified.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-012: TR-003, the concurrency boundary has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C7`; `testing-review.md TR-003`: fixed
- Finding: carried from TR-003.
- Why it matters: a rule marking any two sessions concurrent passed.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-013: TR-004, no case ends a never-completed run's window

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C7`; `testing-review.md TR-004`: fixed
- Finding: carried from TR-004.
- Why it matters: an unending window repeated the issue's defect.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-014: TR-005, the rule order is pinned for one pair only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C29`; `testing-review.md TR-005`: fixed
- Finding: carried from TR-005. The narrower gap left is PR-030.
- Why it matters: a swap of adjacent rules passed.
- Suggested response: fixed by C29.
- Corroborated by: testing review

### PR-015: TR-006, the run window's positive case has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O34`, `§Cases C30`; `testing-review.md TR-006`: fixed
- Finding: carried from TR-006.
- Why it matters: rule 6's main outcome was shown only in passing.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-016: TR-007, the P8 reason is false for this change

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Failure families P8`; `testing-review.md TR-007`: fixed
- Finding: carried from TR-007.
- Why it matters: the row couldn't be checked against the plan.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-017: TR-008, C15 doesn't trim a hyphenated step name

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C15`, `C25`; `testing-review.md TR-008`: fixed
- Finding: carried from TR-008.
- Why it matters: a trim keeping `pre` passed.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-018: TR-009, C6 doesn't show a subagent keeping its first call's label

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C6`; `testing-review.md TR-009`: fixed
- Finding: carried from TR-009.
- Why it matters: per-call relabelling passed.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-019: TR-010, C12 doesn't cover the no-calls and partial-usage states

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O12`, `§Cases C12`; `testing-review.md TR-010`: fixed
- Finding: carried from TR-010.
- Why it matters: a divide by zero or a `measured` line for partial usage passed.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-020: TR-011, SC-003's real-branch reconciliation isn't in C17

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O14`, `§Cases C17`; `testing-review.md TR-011`: fixed
- Finding: carried from TR-011.
- Why it matters: SC-003 was shown only on synthetic records.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-021: TR-012, C19 and C20 are one-way references

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O4`, `O20`; `testing-review.md TR-012`: fixed
- Finding: carried from TR-012.
- Why it matters: a reader tracing O20 missed its guard.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-022: TR-013, C13 and C20 leave `Fails before` blank

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C13`, `C20`; `testing-review.md TR-013`: fixed
- Finding: carried from TR-013.
- Why it matters: unclear whether they were committed failing first.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-023: TR-014, C11 doesn't cover position `unknown` or an undeclared step

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C11`; `testing-review.md TR-014`: fixed
- Finding: carried from TR-014.
- Why it matters: the fallback mapping had no case.
- Suggested response: fixed. C11 now expects position `implementation` for a step that isn't built in (PR-032, fixed).
- Corroborated by: testing review

### PR-024: TR-015, O13 leaves out enrollment

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O13`, `§Cases C13`; `testing-review.md TR-015`: fixed
- Finding: carried from TR-015.
- Why it matters: enrollment wasn't asserted after reclassification.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-025: TR-016, C22 exercises two of the correction window's closers

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C22`; `testing-review.md TR-016`: fixed
- Finding: carried from TR-016. The two sign-off events still missing are PR-031.
- Why it matters: a closer left out went unseen.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-026: TR-017, C9 doesn't check the `attribution` shares against the stage rows

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C9`; `testing-review.md TR-017`: fixed
- Finding: carried from TR-017.
- Why it matters: swapped `recorded` and `inferred` shares passed.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-027: The data model still ends a never-completed run's window at any review start or step event

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Where each rule's evidence comes from`, the run window bullet (unchanged): a run never completed "ends at the next run start in the same group, a sign-off event, or the next `start` or `resume` event"
  - `data-model.md §Context`, `windows` (unchanged, identity 47720007): "for a run never completed, to the next review start, sign-off, or step event"
  - `test-plan.md §Cases C7`: "a run start in another group doesn't end it"
- Finding: the plan and test plan end the window only at a same-group run start and only at a `start` or `resume`, while the data model still ends it at any group's review start and any step event, `end` included.
- Why it matters: an implementer reading the data model's `Context` table builds a window that C7 fails. The plan is the newer and more specific text, so the guess is cheap, but two planning artifacts state different windows.
- Suggested response: bring `data-model.md §Context` `windows` in line with the plan's bullet.
- Corroborated by: requirements and traceability (deterministic check 5)

### PR-028: The concurrency sentence, read as a definition, makes sequential spans concurrent

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the concurrency bullet now reads "only when each session's span starts before the other's ends. Spans that follow one another aren't concurrent, and neither are spans that touch"
- Finding: the plan's sentence was one-sided, so it held for every pair of spans.
- Why it matters: a one-sided comparison copied from it marked every restart `concurrent-sessions`.
- Suggested response: fixed in `plan.md`. O25 still carries the one-sided wording, which the testing review now reports as TR-032 and this report carries as PR-035.
- Corroborated by: adversarial implementation; testing review (TR-032)

### PR-029: No record says which steps the repository declares

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Where each rule's evidence comes from`, the new bullet: "A step that isn't one of the built-in steps maps to position `implementation`, as data-model.md says ... The records don't list the steps a repository declares ... so the rules can't tell a declared step from a mistyped one without reading the working tree, which the records-only rule forbids"
  - the rule 10 bullet: `implementation` "for `implement` and any step that isn't built in"
- Finding: the earlier plan split declared from undeclared steps, which needed a list no record holds.
- Why it matters: it forced an unplanned boundary decision, reading the live `wfctl.json` or adding a record field.
- Suggested response: fixed by dropping the split, the first of the two options the earlier report gave. The rules now need only the built-in step names, which `_activity.py` holds.
- Corroborated by: architecture and boundaries

### PR-030: TR-027, C29 pairs neighbors in the full order, so it misses rule 4 over rule 9 and rule 7 over rule 10

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence: `test-plan.md §Obligations O19`, `§Cases C29`; `design.md §Level 3` and `data-model.md §Rule order` (rules 1 - 3 and 9 apply to subagents, 5 - 7 and 10 to coordinator calls, 4 to any call); `testing-review.md TR-027`: open
- Finding: carried from TR-027. With rule 8 unbuilt, the neighbors 7 and 9, and 9 and 10, can never share a call, and the pairs that can share one and aren't neighbors in the full list go untested.
- Why it matters: an implementation that runs rule 9 before rule 4 gives a subagent's test run its coordinator's label and passes every case.
- Suggested response: as TR-027 says: define C29's pairs as neighbors among the rules that apply to the same kind of call (subagents 1, 2, 3, 4, 9; coordinator calls 4, 5, 6, 7, 10), and say the rule 8 pairs wait on E1.
- Corroborated by: testing review

### PR-031: TR-028, C22 leaves out two of the three sign-off closers

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md FR-004a`, Clarifications Q2; `test-plan.md §Cases C22`, `C7`; `testing-review.md TR-028`: open
- Finding: carried from TR-028. C22 parametrizes over `review-sign-off` only, not `review-first-sign-off` or `review-agent-sign-off`.
- Why it matters: a closing set missing either keeps a correction window open past the sign-off, and C22 passes.
- Suggested response: as TR-028 says: add both to C22 and to C7's never-completed window closers.
- Corroborated by: testing review

### PR-032: TR-029, the plan, the data model, and the contract give an undeclared step three different outcomes

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Where each rule's evidence comes from`, the new bullet and the rule 10 bullet: a step that isn't built in gives position `implementation` and activity `implementation`, `inferred`, and "the contract's six position keys stay as they are"
  - `data-model.md §Label`: "any other step gives `implementation`"; `contracts/measurement-summary.md §breakdowns.position`: six keys. Both unchanged, and both now agree with the plan
  - `test-plan.md §Obligations O31`, `§Cases C11`, `C27` expect the reconciled rule; `testing-review.md TR-029`: fixed
- Finding: carried from TR-029. The plan was reconciled to the data model and the contract.
- Why it matters: two durable sources contradicted each other on a published value.
- Suggested response: fixed. `spec.md FR-006` names `implement` and declared steps, and the plan's rule covers both; the testing review's Disagreements read the rest as the plan settling a case the spec leaves open, and this review reads it the same way (see Assumptions challenged).
- Corroborated by: testing review; architecture and boundaries (PR-029)

### PR-033: TR-030, SC-001 has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md SC-001`; `test-plan.md §Obligations O14` (cites SC-003, not SC-001), `§Cases C17`; `testing-review.md TR-030`: open
- Finding: carried from TR-030. No obligation states what became of the 1167 branch's 382,442 post-review coordinator output tokens.
- Why it matters: the comparison can be written with every figure and never show the success criterion the issue opened on.
- Suggested response: as TR-030 says: add SC-001 to O14's `Source`, and to C17 the activity split of those calls under both rules versions.
- Corroborated by: testing review

### PR-034: TR-031, C26 and C11 name position `implement`, a value position never takes

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `test-plan.md §Cases C26`: "session A's later calls take position `implement`"; `C11`: "a correction call at position `implement`"; `data-model.md §Label`: "`implement` gives `implementation`"; `spec.md US3`; `testing-review.md TR-031`: open
- Finding: carried from TR-031. The two cases use the step name where the position value belongs.
- Why it matters: a test written literally from C26 asserts a position of `implement`, which code built to the data model never gives, and which C11's own six-key assertion forbids.
- Suggested response: as TR-031 says: in C26 and C11, say position `implementation` (from a `start` for `implement`).
- Corroborated by: testing review

### PR-035: TR-032, O25 keeps the one-sided concurrency wording the plan dropped

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `test-plan.md §Obligations O25`: "only when one's span starts before the other's ends"; `plan.md §Where each rule's evidence comes from`, the concurrency bullet: "only when each session's span starts before the other's ends"; `testing-review.md TR-032`: open
- Finding: carried from TR-032. O25's outcome no longer matches the bullet its `Source` cites, and read alone it holds for spans that follow one another. This is the test plan half of PR-028.
- Why it matters: C7 pins the right outcome, but a reader taking O25 alone builds the weaker condition.
- Suggested response: as TR-032 says: change O25's "one's span" to "each session's span".
- Corroborated by: testing review; adversarial implementation (PR-028)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | plan.md §Summary, §Project Structure (`_activity.py`); design.md §Level 3; data-model.md §Rule order | covered; PR-007, PR-008 fixed; PR-030 |
| FR-004, FR-004a | plan.md §Where each rule's evidence comes from (run window, concurrency); data-model.md §Context | covered; PR-006, PR-028 fixed; PR-027, PR-031, PR-035 |
| FR-005 | plan.md §Where each rule's evidence comes from (rule 9) | covered; PR-008, PR-018 fixed |
| FR-006, FR-007 | plan.md §Where each rule's evidence comes from (position, non-built-in step, rule 10); data-model.md §Label | covered; PR-005, PR-023, PR-029, PR-032 fixed; PR-034 |
| FR-008, FR-009, FR-010, FR-011 | plan.md §Summary; contracts/measurement-summary.md | covered; PR-010, PR-026 fixed |
| FR-012 | plan.md §Project Structure (`_render.py`); contracts | covered; PR-019 fixed |
| FR-013 | plan.md §Record identity and migration 1 | covered; PR-001, PR-003 fixed |
| FR-014 | plan.md §Record identity and migration 1, 3; research.md R3 | covered; PR-001, PR-017 fixed |
| FR-015 | research.md R4; plan.md §Record identity and migration 4 | covered |
| FR-016 | plan.md §Implementation order step 6; step-events-carry-task-counts (proposed) | held for the maintainer, as the spec allows |
| FR-017 | data-model.md §Context; plan.md §Constitution Check | covered; PR-011, PR-029 fixed |
| FR-018 | design.md §Level 1 state 4 | covered |
| FR-019 | plan.md §Measuring time (FR-019) | covered; PR-002, PR-016 fixed |
| SC-001 | plan.md §Implementation order step 5; quickstart.md step 3 | covered in the plan; PR-033 |
| SC-002 | contracts/measurement-summary.md | covered |
| SC-003 | plan.md §Implementation order step 5 | covered; PR-020 fixed |
| SC-004 | data-model.md §Context; contracts Invariant 4 | covered; PR-029 fixed |
| SC-005 | plan.md §Record identity and migration 3 | covered; PR-001 fixed |

## Assumptions challenged

- A declared pass "runs as part of building the change, so `implementation` is the label it would have taken anyway" (`plan.md §Where each rule's evidence comes from`). Not quite for the repository's own example (`ui-design` under `brainstorm`), whose work is design; but FR-006 already asks for `implementation` for a declared step, so the plan follows the spec there. A mistyped step also reads `implementation`, `inferred`, so a typo in a `start` event is invisible in the summary rather than showing as its own key. The plan states this trade and its reason (records-only), and FR-006 doesn't forbid it; the comparison is where a surprising share would show.
- "Every change is an added field", so the records format stays 2 (`plan.md §Technical Context`, `research.md R8`). The stored `step` is trimmed and `measurement` changes meaning. The format can still stay 2, now that event IDs hold and a stored step is trimmed on merge, but the stated reason is narrower than the change.
- A stored call record takes the re-read's `measurement` (`plan.md §Record identity and migration` item 4). A call read again only from a fork's copy has another session, and `_better_evidence` then keeps the stored value. `data-model.md` covers the case in words.
- A commit's time to the second falls between the committing call and that session's next call. Stated, not verified; the comparison is where it would show.
- Coordinator sessions rarely overlap. Stated, and the comparison counts `concurrent-sessions`.

## Reviewer disagreement

- None identified. The testing review's own disagreements (O1's `Cases` naming E1, O28's level, C19 kept under O4, and FR-006 against the non-built-in step rule) are the testing reviewer's and are not carried as findings; this review reads the FR-006 one the same way.

## Strengths worth preserving

- The non-built-in step bullet resolves PR-029 and PR-032 together by taking the mapping the data model and the contract already had, and says why the alternative needs a record the collector doesn't write.
- `plan.md §Record identity and migration` settles the ID question by keeping the digest input fixed and trimming on merge.
- `plan.md §Where each rule's evidence comes from` answers each open question in one bullet, with the reason, so the data model and tests can point at a line.
- The #1159 fallback lets an unattended run proceed without editing beyond the lines named in the contracts comment.
- Rule 8 stays gated on the proposed record in both the plan's order and the design's MVP scope.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
