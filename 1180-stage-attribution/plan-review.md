# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 862902f33dedb212af8a69b7cb0500397056aa04 | technical strategy |
| spec.md | 6fc272c1f86d1e2a9e37f45099d1a48efc291142 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 12e49d189eba6642120ec2e1c214574f40e24ea4 | design-record index |
| docs/architecture/call-activity-from-evidence.md | 91a65df95934bade133d551cbca473b7d0dc63a5 | design record |
| docs/architecture/step-events-carry-task-counts.md | 7e8d882254902e2c66af1a46ceb28df426544c06 | design record (proposed) |
| docs/architecture/design/1180-activity-evidence-ladder.md | 7dd4b5b22e005eb33170306f887f735c05d84e52 | design record |
| research.md | 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324 | planning evidence |
| data-model.md | 045277c1f31273603fad7c3d12c04136b5a5026b | planning evidence |
| quickstart.md | a21044f0f691e58488baca51110f1f7dba6244c2 | planning evidence |
| contracts/measurement-summary.md | 95699c8abf7ece617de6e2fa1eb7846eeee9ab39 | contract |
| test-plan.md | 492e85efab86c9e77779aac861226770eea7da1c | test plan |
| testing-review.md | 2cfc274afd687a69eaaf70406f5d23390103e782 | testing review |
| plan-review.plan.md | ed3d98a5b47adc41b02ad90c19e340ee322514e8 | base of this re-review |

## Review scope

- Re-review: the earlier report exists, and the plan copy's identity (ed3d98a5) equals its `plan.md` row.
- Changed since the earlier report, from the diff of the copy against `plan.md`: two additions. `plan.md §Where each rule's evidence comes from` gains a rule 7 bullet for review pass windows (FR-004b), and `plan.md §Measuring time` becomes `(FR-019, FR-020)` and gains the `agent_effort` paragraph. Reviewed together with `spec.md` US8, FR-004b, FR-006, FR-020, the edge cases and Key Entities, `data-model.md §Label`, `§Working state` and `§Summary values`, `contracts/measurement-summary.md`, `§Constitution Check`, `§Project Structure`, `§Design records read`, and every requirement trace row that points into either section.
- Inputs that no longer match their earlier rows, each re-read in full with the whole of `plan.md` reviewed against it: `spec.md`, `data-model.md`, `docs/architecture/call-activity-from-evidence.md` (two amendments, the second for plan review fixes and agent effort, the third for the `implement` testing pass and the effort lower bound), `docs/architecture/design/1180-activity-evidence-ladder.md` (two amendments: no `Context`, and a subagent's last rule is its coordinator's label), `test-plan.md`, and `testing-review.md`. Every other row matches: `design.md`, `research.md`, `quickstart.md`, the contract, and `step-events-carry-task-counts.md`. Issue #1180 was read again, including the two criteria #1039 added.
- The test plan's planned part, e25096cb74c1ca1b6592cbec05b208032973febc, equals the `test-plan.md (planned part)` row of `testing-review.md`.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification (with verification, risk, dependency, and scope folded in)
- Conditional lenses: security and reliability did not apply as a trust-boundary lens. The feature reads local records and writes local files, and crosses no authorization or secret boundary. The data-protection rule it touches, that records never hold a command (`measurement-evidence-kept-with-specs`), was reviewed at the first review (PR-001, fixed), and the two new bullets add no typed text to a record.
- Existing code inspected: `wfctl/evidence/_measure/_activity.py` (`_pass_windows`, `_correction_window`, imports), `_sources.py` (`scan_sections`, `pass_records`) and `_summary.py` (`_agent_time`, `agent_effort`), to check what the rule 7 bullet and the `agent_effort` paragraph claim about pass records, `severities`, and the legs of a subagent. Both claims hold.
- Constitution: `.specify/memory/constitution.md` is absent; the review went on without it
- Testing review: `testing-review.md` reports TR-001 to TR-032 fixed, and TR-033 (MAJOR), TR-034 (MAJOR), TR-035 (MINOR), TR-036 (MAJOR), and TR-037 (MINOR) open. PR-030, PR-031, PR-033, PR-034, and PR-035 are marked fixed with TR-027, TR-028, TR-030, TR-031, and TR-032. The five open ones are carried as PR-036 to PR-040.
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

## Summary

BLOCKER: 0
MAJOR: 3
MINOR: 6

No BLOCKER findings identified in this review. 6 earlier findings are fixed: PR-027, by the data model's reworded run window; and PR-030, PR-031, PR-033, PR-034, and PR-035, by the refined test plan (C29, C22 and C7, O14 and C17, C26 and C11, O25). The open MAJOR findings are all carried from the testing review and sit in the new review pass and effort cases: what closes a pass window (PR-036), a plan pass with counts of zero against one with none (PR-037), and the figures beside `agent_effort` (PR-039). The open MINOR findings are two more carried test plan gaps (PR-038, PR-040) and four of the plan's own: a stale `Context` in the plan (PR-041), a reason the data model leaves out (PR-042), `agent_effort` missing from the contract and the report (PR-043), and the issue's testing review criterion against the plan's `unattributed` (PR-044).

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
- Evidence: `plan.md §Measuring time (FR-019, FR-020)`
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
- Suggested response: fixed. The data model's closers were PR-027, now fixed too.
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
- Finding: carried from TR-005. The narrower gap it left was PR-030, now fixed.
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
- Suggested response: fixed. C11 expects position `implementation` for a step that isn't built in (PR-032, fixed).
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
- Finding: carried from TR-016. The two sign-off events it left out were PR-031, now fixed.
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
- Status: fixed
- Evidence:
  - `plan.md §Where each rule's evidence comes from`, the run window bullet: a run never completed "ends at the next run start in the same group, a sign-off event, or the next `start` or `resume` event"
  - `data-model.md §Working state`, run windows (now identity 045277c1): "A run that never completed ends at the next run start in its group, a sign-off, or a `start` or `resume`"
  - `test-plan.md §Cases C7`: "a run start in another group doesn't end it"
- Finding: the data model's window now reads as the plan's and the test plan's do. The old `Context` table's `windows` row, which ended it at any review start or step event, is gone with the `Context` object.
- Why it matters: the three artifacts agree on one window.
- Suggested response: fixed by the revised `data-model.md`.
- Corroborated by: requirements and traceability (deterministic check 5)

### PR-028: The concurrency sentence, read as a definition, makes sequential spans concurrent

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the concurrency bullet reads "only when each session's span starts before the other's ends. Spans that follow one another aren't concurrent, and neither are spans that touch"
- Finding: the plan's sentence was one-sided, so it held for every pair of spans.
- Why it matters: a one-sided comparison copied from it marked every restart `concurrent-sessions`.
- Suggested response: fixed in `plan.md`, and O25 now carries the same wording (PR-035, fixed).
- Corroborated by: adversarial implementation; testing review (TR-032)

### PR-029: No record says which steps the repository declares

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the non-built-in step bullet and the rule 10 bullet
- Finding: the earlier plan split declared from undeclared steps, which needed a list no record holds.
- Why it matters: it forced an unplanned boundary decision, reading the live `wfctl.json` or adding a record field.
- Suggested response: fixed by dropping the split. The rules need only the built-in step names.
- Corroborated by: architecture and boundaries

### PR-030: TR-027, C29 pairs neighbors in the full order, so it misses rule 4 over rule 9 and rule 7 over rule 10

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O19`, `§Cases C29`: now "parametrized over each pair of neighboring rules that one call can carry", with subagent pairs ending "verification over its coordinator's label" and coordinator pairs ending "correction window over position"; `testing-review.md TR-027`: fixed
- Finding: carried from TR-027.
- Why it matters: an implementation that ran rule 9 before rule 4 passed.
- Suggested response: fixed by C29. The rule 8 pairs wait on E1.
- Corroborated by: testing review

### PR-031: TR-028, C22 leaves out two of the three sign-off closers

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C22`, `C7`; `testing-review.md TR-028`: fixed
- Finding: carried from TR-028. C22 and C7 now name all three sign-off events.
- Why it matters: a closing set missing either kept a correction window open past the sign-off.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-032: TR-029, the plan, the data model, and the contract give an undeclared step three different outcomes

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `plan.md §Where each rule's evidence comes from`, the non-built-in step bullet; `data-model.md §Label`; `contracts/measurement-summary.md §breakdowns.position`; `test-plan.md §Obligations O31`, `§Cases C11`, `C27`; `testing-review.md TR-029`: fixed
- Finding: carried from TR-029. The plan was reconciled to the data model and the contract.
- Why it matters: two durable sources contradicted each other on a published value.
- Suggested response: fixed. `spec.md FR-006` now names "any other step that isn't a planning step, `review`, `pre-open`, or `complete`", which the plan's rule covers.
- Corroborated by: testing review; architecture and boundaries (PR-029)

### PR-033: TR-030, SC-001 has no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `spec.md SC-001`; `test-plan.md §Obligations O14` (now cites SC-001 and SC-003), `§Cases C17`; `testing-review.md TR-030`: fixed
- Finding: carried from TR-030.
- Why it matters: the comparison could be written without showing the criterion the issue opened on.
- Suggested response: fixed by O14 and C17.
- Corroborated by: testing review

### PR-034: TR-031, C26 and C11 name position `implement`, a value position never takes

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Cases C26`, `C11` (both now say position `implementation`); `testing-review.md TR-031`: fixed
- Finding: carried from TR-031.
- Why it matters: a test written literally from C26 asserted a position the data model never gives.
- Suggested response: fixed.
- Corroborated by: testing review

### PR-035: TR-032, O25 keeps the one-sided concurrency wording the plan dropped

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md §Obligations O25` (now "each session's span starts before the other's ends"); `testing-review.md TR-032`: fixed
- Finding: carried from TR-032.
- Why it matters: a reader taking O25 alone built the weaker condition.
- Suggested response: fixed.
- Corroborated by: testing review; adversarial implementation (PR-028)

### PR-036: TR-033, C31 and C32 show only the next pass closing a pass window

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md FR-004b`: a pass window ends "at the next finished pass, a `review-start`, a sign-off, or a `start` or `resume` for a step other than the pass's"
  - `plan.md §Where each rule's evidence comes from`, the rule 7 bullet: the same four closers
  - `test-plan.md §Obligations O35`, `O36`; `§Cases C31` (three test names), `C32` (one test name); `testing-review.md TR-033`: open
- Finding: carried from TR-033. Of the closers O35 and O36 list, only the next pass has a test. No case puts a call after a `review-start`, after each sign-off event, after a `start` or `resume` for another step, or after a `start` for the pass's own step, which the plan says doesn't close it. C31 and C32 give a test name each and no input or assertion.
- Why it matters: a window that never closes keeps labelling the build as `correction` or `unattributed`, and one that closes on any `start` ends at a restart inside planning. Each passes C31 and C32 as named.
- Suggested response: as TR-033 says: have C31 and C32 say what each test builds and asserts, and parametrize the closers over `review-start`, each of the three sign-off events, and a `start` and a `resume` for another step, with a `start` for the pass's own step not closing it, for the plan pass and the testing pass alike.
- Corroborated by: testing review

### PR-037: TR-034, a plan pass with counts of zero and one with no counts read the same

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md FR-004b`: correction "when the pass's finding counts sum to more than zero", and `unattributed` with `pass-findings-not-recorded` "when the pass records no counts"; `FR-006` gives a call in a pass window with no earlier rule `planning`
  - `plan.md §Where each rule's evidence comes from`, the rule 7 bullet: "A plan pass's `severities` come from its scan section's `Open:` line, so a sum above zero makes the window correction. A testing pass has no `severities`, so its window gives `unattributed`, `pass-findings-not-recorded`." It names a testing pass as the one with no counts, and says nothing about a plan pass whose section has no `Open:` line or one that doesn't parse
  - `test-plan.md §Obligations O35` ("a pass with no finding opens no correction window"), `§Cases C31`, `§Failure families P2`, `P3`; `testing-review.md TR-034`: open
- Finding: carried from TR-034. No outcome gives the calls after a clean plan pass, and no case gives a plan pass with no counts. The plan's bullet leaves the same case to the spec, so the plan side of the gap is the same sentence.
- Why it matters: code that reads a missing or unparsable `Open:` line as zero findings gives those calls `planning`, passes C31's clean case and C32, and reports silence as a clean review. That is the failure P2 and P3 name.
- Suggested response: as TR-034 says: state in O35 that a clean plan pass leaves its calls `planning` `inferred`, add to C31 a plan pass with counts of zero and one with no counts, whose calls read `unattributed` `pass-findings-not-recorded`, and name C31 under P2 and P3. Add the plan pass with no counts to the plan's bullet as well.
- Corroborated by: testing review; requirements and traceability

### PR-038: TR-035, C33 covers a testing pass at `implement` only

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md FR-004b`: "A pass made at any other step MUST open no window."; `plan.md §Where each rule's evidence comes from`, the rule 7 bullet ("made at a planning step", "A pass at `implement` opens none"); `test-plan.md §Obligations O37`, `§Cases C33`; `testing-review.md TR-035`: open
- Finding: carried from TR-035. A plan pass at `implement`, a pass at `review`, `pre-open`, or `complete`, and a pass with no step event before it have no case.
- Why it matters: code that skips only a testing pass at `implement` opens a window for the other steps, and passes C33.
- Suggested response: as TR-035 says: parametrize C33 over a plan pass and a testing pass at `implement`, at a built-in step that isn't a planning step, and with no step event before it.
- Corroborated by: testing review

### PR-039: TR-036, O38 and C34 leave out `waiting_time` and a subagent's first call

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md US8` scenario 4 and `FR-020`; issue #1180's criterion from #1039 ("cumulative agent effort, elapsed time, and waiting time as separate figures"); `plan.md §Measuring time (FR-019, FR-020)`; `test-plan.md §Obligations O38`, `O39`, `§Cases C34`, `C35`; `testing-review.md TR-036`: open
- Finding: carried from TR-036. No obligation or case names `waiting_time`, and none says a subagent's first call takes no share at the start of its first leg.
- Why it matters: code that folds a subagent's time into `waiting_time`, or gives each subagent's first call a share, passes C34 and C35, and the issue's separate-figures criterion is shown only by the two figures O38 names.
- Suggested response: as TR-036 says: add to O38 that `waiting_time` is unchanged by the subagent's time and that a subagent's first call takes no share, and have C34 assert both, with the first leg's first call.
- Corroborated by: testing review

### PR-040: TR-037, no case has overlapping sessions inside a pass window

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence: `spec.md FR-004`, Key Entities (a pass "opens one too, under FR-004b"); `plan.md §Where each rule's evidence comes from`, the rule 7 bullet (silent on FR-004); `data-model.md §Working state`, `spans` "per window"; `test-plan.md §Cases C31`, `C32`; `testing-review.md TR-037`: open
- Finding: carried from TR-037. The plan doesn't say whether FR-004 applies to a pass window, and no case gives two overlapping coordinator sessions after a pass.
- Why it matters: a pass window that ignores FR-004 labels two overlapping sessions `correction`, and one that applies it gives `concurrent-sessions`; the artifacts show neither.
- Suggested response: as TR-037 says: add to C31 two overlapping coordinator sessions after a plan pass that found something, expecting `unattributed` `concurrent-sessions`. Say in the plan's bullet that FR-004 applies.
- Corroborated by: testing review

### PR-041: The plan still lists a `Context` that the data model and the design record dropped

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `plan.md §Design records read`, third row: the ladder record binds "The module, `Context`, the rule functions, and the order"
  - `plan.md §Project Structure`: `_activity.py        # new: Label, Context, the rules, attribute, RULES`
  - `docs/architecture/design/1180-activity-evidence-ladder.md §Log`: "amended — #1180 code review: the rules take their own arguments rather than one `Context`, the position rule always answers, and coordinators are labelled first"; its `§Decision` names no `Context`
  - `data-model.md §Working state`: "There is no `Context` object."
- Finding: two sentences of the plan still describe a `Context` object the record's amendment removed, and the data model says is absent. The spec folder's other artifacts and the record agree with each other, and the plan is the one that stands apart.
- Why it matters: an implementer taking the file list from the plan builds a `Context` the record's decision says the rules don't take, and the next reader sees the plan and the record disagree on the module's shape. It's a wording lag, so the guess is cheap.
- Suggested response: drop `Context` from the two plan lines, and name what `attribute` builds as local values, as `data-model.md` does.
- Corroborated by: single lens

### PR-042: The data model's reason list leaves out `pass-findings-not-recorded`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md §Label`, `reason` row: five values, `no-step-event`, `no-activity-evidence`, `no-evidence-after-review`, `concurrent-sessions`, `run-never-completed`
  - `spec.md FR-004b`, `US8` scenario 2; `plan.md §Where each rule's evidence comes from`, the rule 7 bullet; `docs/architecture/call-activity-from-evidence.md §Consequences`; `test-plan.md §Obligations O36`: each names `pass-findings-not-recorded`
  - `data-model.md §Working state`, pass windows: "unknown when the pass states no counts (FR-004b)"
- Finding: the data model's own pass window row needs a sixth reason that its `Label` table doesn't list. The testing review noted the same under Disagreements and left it to the plan.
- Why it matters: the data model is the table an implementer checks the allowed values against, and a reason set built from it rejects the spec's sixth one.
- Suggested response: add `pass-findings-not-recorded` to the `reason` row.
- Corroborated by: requirements and traceability (deterministic check 5); testing review (Disagreements)

### PR-043: The contract and the report say nothing about `agent_effort`

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md FR-020`: "The summary MUST carry `agent_effort`"; `FR-012`, which lists what `measurement.md` shows, leaves it out
  - `plan.md §Measuring time (FR-019, FR-020)`: "`summarize` adds `agent_effort`", with no place in the summary and no word on the report; `§Project Structure` lists `_render.py` for "basis columns, attribution lines, position table, compact line"
  - `data-model.md §Summary values`: the key and its meaning, with no location
  - `contracts/measurement-summary.md` (unchanged, 95699c8a): lists the fields that change, and neither `agent_effort` nor a render line for it
  - issue #1180's criterion from #1039: "The report gives cumulative agent effort, elapsed time, and waiting time as separate figures"
- Finding: the contract is the one place a consumer such as #1038 or #1062 reads the summary's shape, and it doesn't carry the new figure. The plan doesn't say where `agent_effort` sits beside `agent_time` and `waiting_time`, or whether `measurement.md` shows it, though the issue's wording says "the report".
- Why it matters: an implementer has to choose both, and a consumer reading the contract can't see the field. The testing review read the spec as the settled scope and filed no finding, but left the report question for the maintainer.
- Suggested response: add `agent_effort` to the contract, in `values` beside `agent_time`, with its unit and basis, and say in the plan and FR-012 whether `measurement.md` and the compact lines show it.
- Corroborated by: requirements and traceability; testing review (Disagreements)

### PR-044: The issue says a testing review finding's fix is correction, and the plan labels it `unattributed`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - issue #1180, the two criteria from #1039: "A fix made in response to a plan review or testing review finding is attributed as correction, not planning, even though no code review has started. Verified by a test that replays a plan review run followed by `plan.md` edits."
  - `spec.md FR-004b`, `US8` scenario 2: after a testing review pass at a planning step, coordinator calls are `unattributed` with `pass-findings-not-recorded`
  - `plan.md §Where each rule's evidence comes from`, the rule 7 bullet; `docs/architecture/call-activity-from-evidence.md §Consequences`: "A testing review records no finding counts"
- Finding: the criterion names two kinds of review and the plan gives correction to one. The stated reason holds, since a testing pass carries no `severities` in the records, and the issue's own test replays only a plan review. The plan doesn't say that the testing half of the criterion is met in part, and by what.
- Why it matters: a reader checking the issue's criterion against the finished work finds the testing review fix reading `unattributed`. The maintainer's direction to report unsupported attribution that way supports it, but the gap is left for the reader to find.
- Suggested response: say in the plan, and in the PR body, that the testing review half of the criterion reads `unattributed` until a testing pass records its counts, and that the maintainer can ask for that evidence as a later change.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | plan.md §Summary, §Project Structure (`_activity.py`); design.md §Level 3; data-model.md §Rule order | covered; PR-007, PR-008, PR-030 fixed; PR-041 |
| FR-004, FR-004a | plan.md §Where each rule's evidence comes from (run window, concurrency); data-model.md §Working state | covered; PR-006, PR-027, PR-028, PR-031, PR-035 fixed; PR-040 |
| FR-004b | plan.md §Where each rule's evidence comes from (rule 7 bullet); data-model.md §Working state (pass windows) | covered in the plan; PR-036, PR-037, PR-038, PR-040, PR-042, PR-044 |
| FR-005 | plan.md §Where each rule's evidence comes from (rule 9) | covered; PR-008, PR-018 fixed |
| FR-006, FR-007 | plan.md §Where each rule's evidence comes from (position, non-built-in step, rule 10); data-model.md §Label | covered; PR-005, PR-023, PR-029, PR-032, PR-034 fixed |
| FR-008, FR-009, FR-010, FR-011 | plan.md §Summary; contracts/measurement-summary.md | covered; PR-010, PR-026 fixed |
| FR-012 | plan.md §Project Structure (`_render.py`); contracts | covered; PR-019 fixed; PR-043 |
| FR-013 | plan.md §Record identity and migration 1 | covered; PR-001, PR-003 fixed |
| FR-014 | plan.md §Record identity and migration 1, 3; research.md R3 | covered; PR-001, PR-017 fixed |
| FR-015 | research.md R4; plan.md §Record identity and migration 4 | covered |
| FR-016 | plan.md §Implementation order step 6; step-events-carry-task-counts (proposed) | held for the maintainer, as the spec allows |
| FR-017 | data-model.md §Working state; plan.md §Constitution Check | covered; PR-011, PR-029 fixed |
| FR-018 | design.md §Level 1 state 4 | covered |
| FR-019 | plan.md §Measuring time (FR-019, FR-020) | covered; PR-002, PR-016 fixed |
| FR-020 | plan.md §Measuring time (FR-019, FR-020); data-model.md §Summary values | covered in the plan; PR-039, PR-043 |
| SC-001 | plan.md §Implementation order step 5; quickstart.md step 3 | covered; PR-033 fixed |
| SC-002 | contracts/measurement-summary.md | covered |
| SC-003 | plan.md §Implementation order step 5 | covered; PR-020 fixed |
| SC-004 | data-model.md §Working state; contracts Invariant 4 | covered; PR-029 fixed |
| SC-005 | plan.md §Record identity and migration 3 | covered; PR-001 fixed |
| US8 (issue criteria from #1039) | plan.md §Where each rule's evidence comes from (rule 7 bullet), §Measuring time | covered in the plan; PR-044 for the testing review half |

## Assumptions challenged

- A declared pass "runs as part of building the change, so `implementation` is the label it would have taken anyway" (`plan.md §Where each rule's evidence comes from`). Not quite for the repository's own example (`ui-design` under `brainstorm`), whose work is design; FR-006 already asks for `implementation` for a step that isn't a planning step, so the plan follows the spec. A mistyped step also reads `implementation`, `inferred`. The plan states this trade and its reason (records-only).
- A plan pass's window opens at its scan section's time, which the heading gives to the minute (`_sources.scan_sections` pads the seconds to `:00`). A coordinator call in the same minute but before the section was written falls inside the window and reads `correction`, up to 59 seconds early. The plan doesn't state this, and the comparison is where it would show.
- "Every change is an added field", so the records format stays 2 (`plan.md §Technical Context`, `research.md R8`). The stored `step` is trimmed and `measurement` changes meaning. The format can still stay 2, but the stated reason is narrower than the change.
- A stored call record takes the re-read's `measurement` (`plan.md §Record identity and migration` item 4). A call read again only from a fork's copy has another session, and `_better_evidence` then keeps the stored value. `data-model.md` covers the case in words.
- A commit's time to the second falls between the committing call and that session's next call. Stated, not verified; the comparison is where it would show.
- Coordinator sessions rarely overlap. Stated, and the comparison counts `concurrent-sessions`.
- `active_effort` "is a person's effort, which #1062 chose not to estimate" (`plan.md §Measuring time`). The body of #1062 says "No estimated token counts" and names no effort figure, so the attribution to #1062 isn't verified here. `active_effort` was already `unavailable` before this change, so the claim doesn't change any behavior.

## Reviewer disagreement

- None identified. The testing review's own disagreements (O1's `Cases` naming E1, O28's level, C19 kept under O4, C29's missing rule 1 over rule 2 pair, and FR-006 against the non-built-in step rule) are the testing reviewer's and are not carried as findings. Its two others, the data model's reason list and `agent_effort` in the report, are carried here as PR-042 and PR-043.

## Strengths worth preserving

- The rule 7 bullet takes its window, its closers, and its unknown case from FR-004b one for one, and says why a pass at `implement` opens none, so the code, the spec and the record can point at one sentence. The code's `_pass_windows` matches it.
- The `agent_effort` paragraph keeps `active_effort` unavailable and names the leg rule, so a continued subagent's idle time never counts, and the code's `_agent_time` does the same.
- `plan.md §Record identity and migration` settles the ID question by keeping the digest input fixed and trimming on merge.
- The non-built-in step bullet resolves the declared-step question by taking the mapping the data model and the contract already had, and says why the alternative needs a record the collector doesn't write.
- The #1159 fallback lets an unattended run proceed without editing beyond the lines named in the contracts comment.
- Rule 8 stays gated on the proposed record in both the plan's order and the design's MVP scope.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
