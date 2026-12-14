# Testing review: wfctl measure labels each call's activity from evidence

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | c93db780ef05eec8839b68e35351ea0d7982b441 | test plan |
| design.md | 12e49d189eba6642120ec2e1c214574f40e24ea4 | design |
| spec.md | cb7e9ace938a3e79393707261f9113a8d408063a | requirements |
| plan.md | ed3d98a5b47adc41b02ad90c19e340ee322514e8 | plan |
| research.md | 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324 | research |
| data-model.md | 47720007f7074def5596539feea316a0ba6b3ac8 | data model |
| quickstart.md | a21044f0f691e58488baca51110f1f7dba6244c2 | validation steps |
| contracts/measurement-summary.md | 95699c8abf7ece617de6e2fa1eb7846eeee9ab39 | contract |
| issue #1180 | 0b36f2b33010ece792652930744a44c57c9c33c0 | issue |
| docs/architecture/call-activity-from-evidence.md | ef46b0e3b2c4278fc907c24f171742667dc0f12d | record |
| docs/architecture/step-events-carry-task-counts.md | 7e8d882254902e2c66af1a46ceb28df426544c06 | record (proposed) |
| docs/architecture/design/1180-activity-evidence-ladder.md | ee7e1bb0eac916ffd4b8a45994f368502a96cc0e | design record |
| docs/architecture/design/1143-summary-derives-from-records.md | fc3f389ed548de9bf446df48c8d4c5e32e86dcda | design record |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 | record |
| docs/architecture/fix-commit-names-corrected-rule.md | 464145d6bc2cbb29a4520a7bd07d5b292cdf5272 | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk, including the revised plan.md row.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of bb23b8edb5e9ff7ef1a475a8a7ef169256eacc59
- Context: fresh
- Rubric: every part (cross-references 1 - 5, requirement and risk coverage, invariants, expected outcomes and their sources, scenario selection and techniques, test levels, reuse of existing tests, failure families, completion criteria; exemption claims not applicable, since none is claimed)

This re-review read the revised plan.md § Where each rule's evidence comes from (the concurrency bullet, the new non-built-in step bullet, and the rule 10 bullet) against data-model.md's position mapping, the contract's `breakdowns.position` keys, spec.md FR-006 and FR-007 and US3, and the refined plan rows: the plan.md `Inputs` row, O31, C11, and C27. Every obligation's `Cases` cell and every case's `Shows` cell were checked both ways again, and every other planned row was compared with the earlier planned part. The reused tests C13, C19, C20, and C23 name were confirmed in the earlier run, and their rows are unchanged.

## Findings

### TR-001 · BLOCKER · fixed

- About: O27, and FR-009's `attribution` block
- Evidence (at an earlier review): test-plan.md § Cases C9 and C10 asserted nothing about the `attribution` block or `outcome.verify[*].seconds`.
- Why it matters: code omitting the block or `seconds` passed every planned case.
- Response: extend C9 and C10 and list O27 in their `Shows`.
- Fixed by: C9 and C10 assert both and list O27. The narrower gap was TR-017, now fixed too.

### TR-002 · MAJOR · fixed

- About: O23 and C13 (invariant: classification changes no record)
- Evidence (at the earlier review): C13 asserted equal labels only, and its `Shows` lacked O23.
- Why it matters: an in-place, idempotent mutation passed C13.
- Response: deep copy before, equality after, and O23 in C13's `Shows`.
- Fixed by: test-plan.md § Cases C13 now asserts "a deep copy of the records taken before classifying equals the records after" and shows O13, O23.

### TR-003 · MAJOR · fixed

- About: O25, C7, C8 (the concurrency boundary)
- Evidence (at the earlier review): no case pinned touching or sequential spans.
- Why it matters: a rule marking any two sessions in a window concurrent passed C7.
- Response: overlapping, sequential, and touching spans, and O25 in C7's and C8's `Shows`.
- Fixed by: C7 now has spans that overlap, follow one another, and touch at one second; C7 and C8 list O25, and O25's outcome matches plan.md's touching-spans bullet.

### TR-004 · MAJOR · fixed

- About: O7 and C7 (incomplete or replaced reviews)
- Evidence (at the earlier review): no case put a call after the end of a never-completed run's window.
- Why it matters: a window that never closes passed C7.
- Response: calls after each closer, and one after another group's run start.
- Fixed by: C7 now ends a never-completed run's window at a same-group run start, a sign-off, and the next `start` or `resume`, and asserts a run start in another group doesn't end it.

### TR-005 · MAJOR · fixed

- About: O19 (rule order)
- Evidence (at the earlier review): one pair of the order was pinned.
- Why it matters: most swaps of neighboring rules passed.
- Response: a parametrized case over the order.
- Fixed by: C29, listed under O19. The narrower gap it leaves is TR-027.

### TR-006 · MAJOR · fixed

- About: spec.md US1 acceptance scenario 4
- Evidence (at the earlier review): no obligation named the run window's positive case.
- Why it matters: rule 6's main outcome was shown only in passing.
- Response: an obligation and case for a single session inside a completed run's window.
- Fixed by: O34, sourced to US1 scenario 4 and design.md rule 6, with C30.

### TR-007 · MAJOR · fixed

- About: Failure families P8
- Evidence (at an earlier review): P8's reason said the change didn't touch the Claude Code reader.
- Why it matters: the stated reason was false.
- Response: restate the reason.
- Fixed by: P8 names the FR-019 edit and the single host. The reason holds.

### TR-008 · MAJOR · fixed

- About: C15 and Failure families P1 (hyphenated step names)
- Evidence (at the earlier review): C15 used only `implement`.
- Why it matters: a trim stopping at the first non-letter kept `pre` and passed.
- Response: parametrize C15 with a hyphenated step.
- Fixed by: C15 now stores "pre-open 0/3 checks — run `wfctl pre-open`" as `pre-open`, and C25 trims the same value on merge.

### TR-009 · MAJOR · fixed

- About: O6 and C6 (FR-005, "at the subagent's first call")
- Evidence (at the earlier review): no subagent's calls crossed a window's end.
- Why it matters: labelling each subagent call at its own time passed C6.
- Response: a subagent whose later calls fall after the window closes.
- Fixed by: C6 now asserts such a subagent "keeps `correction` on every call", and O6 cites plan.md's rule 9 bullet.

### TR-010 · MAJOR · fixed

- About: O12 and C12 (the report's states)
- Evidence (at the earlier review): C12 covered only a populated, fully collected summary.
- Why it matters: a divide by zero or a `measured` line for partial usage passed.
- Response: parametrize C12 over no calls and partial usage.
- Fixed by: O12 and C12 now name a measured input, an input with no calls (`attribution: no calls`), and a partial-usage input.

### TR-011 · MAJOR · fixed

- About: spec.md SC-003 and C17
- Evidence (at the earlier review): reconciliation on the three branches was shown only in passing.
- Why it matters: real records' edge shapes might not reach the synthetic cases.
- Response: C17 checks the sums on each branch.
- Fixed by: O14 cites SC-003, and C17 checks "each branch's activity rows and position rows add up to its totals".

### TR-012 · MINOR · fixed

- About: cross-references, one-way
- Evidence (at the earlier review): C19 and C20 were one-way references from O4 and O20.
- Response: add them to the obligations' `Cases`.
- Fixed by: O4's `Cases` is C3, C5, C19 and O20's is C5, C20.

### TR-013 · MINOR · fixed

- About: C13 and C20, `Fails before`
- Evidence (at the earlier review): both cells were blank.
- Response: mark both `yes`.
- Fixed by: both read `yes`.

### TR-014 · MINOR · fixed

- About: C11 (position values)
- Evidence (at the earlier review): no case for position `unknown` or an undeclared step.
- Response: add both to C11.
- Fixed by: C11 now has a call before any step event with position `unknown` and a step neither built in nor declared. What C11 expected for that step was TR-029, now fixed.

### TR-015 · MINOR · fixed

- About: O13 (enrollment)
- Evidence (at the earlier review): O13 left out enrollment.
- Response: add enrollment and assert `intervals`.
- Fixed by: O13 names "the enrollment intervals", and C13 asserts `intervals` match the stored enrollment.

### TR-016 · MINOR · fixed

- About: C22 (correction window closers)
- Evidence (at the earlier review): C22 used `review-sign-off` and `resume` for `pre-open` only.
- Response: parametrize C22 over every closer FR-004a lists.
- Fixed by: C22 now covers `review-start`, `review-sign-off`, and a `start` and a `resume` for each of `pre-open` and `complete`. The two sign-off events still left out are TR-028.

### TR-017 · MAJOR · fixed

- About: O27 and C9 (`attribution` shares against the stage rows)
- Evidence (at the earlier review): C9 checked only that `attribution` adds up to the totals.
- Why it matters: swapped `recorded` and `inferred` shares passed.
- Response: compare each share with the stage rows.
- Fixed by: C9 asserts "`attribution`'s recorded and inferred shares equal the sums of the stage rows' `basis` entries and its unattributed share equals the unattributed row".

### TR-018 · BLOCKER · fixed

- About: O30 and C26 (position scoped to a session)
- Evidence (at the earlier review): O30 scoped position to the event's `session`, against spec.md FR-007.
- Why it matters: C26 pinned an outcome contradicting FR-007.
- Response: amend the spec, or escalate.
- Fixed by: plan.md now says "Position is branch-wide, as FR-007 says ... whichever session logged it", events keep no session (spec.md US4, call-activity-from-evidence amended 2026-12-14), and O30 expects "A `start` logged by one session sets the position of every session's later calls", with C26 asserting session A takes session B's `implement`.

### TR-019 · BLOCKER · fixed

- About: O31 and C27 (rule 10 at `review`, `pre-open`, and `complete` before any review run)
- Evidence (at the earlier review): O31 gave `no-evidence-after-review` before any review run, against FR-006 and the no-review-runs edge case.
- Why it matters: C27 pinned the reverse of the spec.
- Response: amend the spec, or escalate.
- Fixed by: spec.md FR-006 now reads "At position review, pre-open, or complete it MUST be unattributed with `no-activity-evidence`", the edge case and design.md rule 10 say the same, and O31 and C27 expect `no-activity-evidence`. The undeclared-step half of O31 was TR-029, now fixed.

### TR-020 · BLOCKER · fixed

- About: FR-012's position table in `measurement.md`
- Evidence (at the earlier review): neither O12 nor C12 named the position table.
- Why it matters: a render with no position table passed.
- Response: add it to O12 and C12.
- Fixed by: O12 and C12 both name the position table.

### TR-021 · MAJOR · fixed

- About: O28 and C24 (event IDs across the change)
- Evidence (at the earlier review): C24 didn't say what its log held.
- Why it matters: a digest over the trimmed step or new fields passed on a log without them.
- Response: state the log's content and pin literal IDs.
- Fixed by: O28 and C24 name a `verify` event with `seconds` and an `end` event whose step is status text, with "the IDs pinned from the code before the change". The `session_id` half no longer applies, since events keep no session.

### TR-022 · MAJOR · fixed

- About: O32 and C23 (`agent_time` beside `measuring_time`)
- Evidence (at the earlier review): C23 didn't assert `agent_time` or list O32.
- Why it matters: double counting the measuring call's share passed.
- Response: assert `agent_time` and list O32.
- Fixed by: C23 asserts "an `agent_time` of the first two calls' share" and shows O26, O32.

### TR-023 · MAJOR · fixed

- About: O30 and C26 (a `start` without a `session`)
- Evidence (at the earlier review): C26 had no `start` without a session.
- Why it matters: old records would get position `unknown`.
- Response: add a session-less `start`.
- Fixed by: the evidence no longer holds. Events keep no session (spec.md US4, plan.md, research.md), so every `start` is session-less and position is branch-wide; C26 shows one session's `start` setting another's position.

### TR-024 · MAJOR · fixed

- About: plan.md § Record identity and migration item 4
- Evidence (at the earlier review): no obligation named stored commit and call records taking the re-read's values.
- Why it matters: old commits would never read as fix commits and old calls keep a turn-wide `measurement`.
- Response: an obligation and a merge case.
- Fixed by: O33, sourced to item 4, with C28 merging a stored commit without `corrects` and a stored call with a stale `measurement`.

### TR-025 · MINOR · fixed

- About: O9 and C10
- Evidence (at the earlier review): C10 ran `wfctl verify` only.
- Response: parametrize over the three commands.
- Fixed by: O9 and C10 name `wfctl verify`, `wfctl pre-open`, and `wfctl arch check`.

### TR-026 · MINOR · fixed

- About: Failure families P9
- Evidence (at the earlier review): P9 read "nothing is installed".
- Response: mark P9 with the migration cases.
- Fixed by: P9 names C24, C25, C28 and the records collected by the previous version.

### TR-027 · MAJOR · open

- About: O19 and C29 (which pairs of the order are tested)
- Evidence: test-plan.md § Cases C29: "parametrized over each pair of neighboring rules in the order, a call carrying evidence for both takes the earlier rule's label and basis". design.md § Level 3 and data-model.md § Rule order: rules 1 - 3 and 9 apply only to subagents, rules 5 - 7 and 10 only to coordinator calls, and rule 4 to any call ("A call that runs ..."). So with rule 8 unbuilt (E1), the neighbors 7 and 9, and 9 and 10, can never share a call, and C29 can't construct them. The pairs that can share a call and aren't neighbors in the full list go untested: rule 4 over rule 9 (a non-reviewer subagent that runs `pytest`) and rule 7 over rule 10.
- Why it matters: an implementation that runs rule 9 before rule 4 labels a subagent's test run with its coordinator's label, and passes C29 and every other case, since C1 pins rule 1 over rule 4 and no case gives a non-reviewer subagent a verification command. Rule 7 over rule 10 is shown only in passing by C3.
- Response: define C29's pairs as neighbors among the rules that apply to the same kind of call (subagents: 1, 2, 3, 4, 9; coordinator calls: 4, 5, 6, 7, 10), so the parametrization includes 4 before 9 and 7 before 10, and say the 8 pairs wait on E1.

### TR-028 · MINOR · open

- About: C22 (the two remaining sign-off closers)
- Evidence: spec.md FR-004a and Clarifications Q2 name three sign-off events, `review-sign-off`, `review-first-sign-off`, and `review-agent-sign-off`. test-plan.md § Cases C22 parametrizes over `review-sign-off` only.
- Why it matters: a closing set missing `review-first-sign-off` or `review-agent-sign-off` keeps a correction window open past the sign-off, and C22 passes.
- Response: add `review-first-sign-off` and `review-agent-sign-off` to C22's parametrization, and to C7's never-completed window closers.

### TR-029 · BLOCKER · fixed

- About: O31, C11, and C27 (a step neither built in nor declared)
- Evidence (at the earlier review): test-plan.md § Cases C11 expects "a step neither built in nor declared appears under its own name", and C27 expects calls after an undeclared step `ghost` to be `unattributed` `no-activity-evidence`; O31 sources both to plan.md, which says "A step event naming a step that is neither built in nor declared gives that name as the position. Rule 10 gives such a call `unattributed`, `no-activity-evidence`". data-model.md § Label: position takes one of `planning`, `implementation`, `review`, `pre-open`, `complete`, `unknown`, and "any other step gives `implementation`". contracts/measurement-summary.md § `breakdowns.position`: "Keys `planning`, `implementation`, `review`, `pre-open`, `complete`, and `unknown`". spec.md FR-006 names only `implement` and declared steps, so it doesn't settle the undeclared case.
- Why it matters: the sources give two outcomes for one input. Code built to data-model.md labels a `ghost` call position `implementation` and activity `implementation`, failing C11 and C27; code built to C11 writes a `ghost` key into `breakdowns.position` that the contract doesn't allow. Either way a stated source goes unshown.
- Response: reconcile the sources, by amending data-model.md and the contract to the plan's rule or plan.md to data-model.md's, and point O31's `Source` and C11 at the reconciled line; or move the undeclared-step half of O31 to `Escalations` naming who decides.
- Fixed by: plan.md was reconciled to data-model.md. Its new bullet reads "A step that isn't one of the built-in steps maps to position `implementation`, as data-model.md says, and rule 10 gives it `implementation`, `inferred` ... the contract's six position keys stay as they are", and its rule 10 bullet gives `implementation` "for `implement` and any step that isn't built in". O31's `Source` now cites that bullet, data-model.md's position mapping, and the contract's `breakdowns.position`, and expects "position `implementation` with activity `implementation` `inferred`". C11 asserts "a call after a step that isn't built in has position `implementation`, no position key outside the contract's six appears", and C27 asserts calls after `ui-design` "are `implementation` `inferred`". spec.md FR-006 names `implement` and declared steps only, which the plan's rule covers; see Disagreements. The narrower wording gap left in C26 and C11 is TR-031.

### TR-030 · MAJOR · open

- About: spec.md SC-001 and O14, C17
- Evidence: spec.md SC-001: "On the 1167 branch, the 382,442 output tokens of coordinator work with no write, commit, or verification after the first review are no longer all review. Each is review, correction, or unattributed according to its window." test-plan.md § Obligations O14 cites "issue #1180, additional criterion 8; spec SC-003" and names changed figures, limits, gaps, and the row sums; no obligation cites SC-001.
- Why it matters: the comparison can be written with every figure and still never state what became of those 382,442 tokens, so the success criterion the issue opened on is shown only in passing.
- Response: add SC-001 to O14's `Source`, and to C17 that the comparison gives the activity split of the 1167 branch's coordinator calls after the first review with no write, commit, or verification, under both rules versions.

### TR-031 · MINOR · open

- About: C26, C11, and O30 (position value against the step name)
- Evidence: test-plan.md § Cases C26: "session A's later calls take position `implement`"; C11: "position and activity differ for a correction call at position `implement`". data-model.md § Label: position takes one of `planning`, `implementation`, `review`, `pre-open`, `complete`, `unknown`, and "`implement` gives `implementation`"; spec.md US3: "while the branch sits at `implement` shows position implementation". C11 itself asserts "no position key outside the contract's six appears".
- Why it matters: a test written literally from C26 asserts a position of `implement`, which code built to data-model.md never gives, so the case either fails correct code or tempts a `implement` position that C11's own assertion forbids. The intended outcome is clear from the sources, which is why this is MINOR.
- Response: in C26 and C11, say position `implementation` (from a `start` for `implement`), so the step name and the position value aren't read as one.

### TR-032 · MINOR · open

- About: O25 (concurrency wording)
- Evidence: test-plan.md § Obligations O25: "Two sessions are concurrent in a window only when one's span starts before the other's ends". plan.md § Where each rule's evidence comes from, the reworded concurrency bullet: "only when each session's span starts before the other's ends". Read as written, O25's condition holds for two spans that follow one another, since the first starts before the second ends, which contradicts O25's own second clause.
- Why it matters: C7 pins sequential and touching spans as not concurrent, so a test written from C7 still shows plan.md's rule; but O25's outcome text no longer matches the bullet its `Source` cites, and a reader taking O25 alone would build the weaker condition.
- Response: change O25's "one's span" to "each session's span", matching plan.md.

## Disagreements

- test-plan.md § Obligations O1's `Cases` cell names E1, an escalation, not a case. Read against check 1 this is a dangling reference, but the disposition is `escalated` and E1 exists under `Escalations` with who decides and what holds until then, so the reviewer reads it as a pointer rather than a gap.
- test-plan.md § Obligations O28's level is `integration`, and C24 calls `event_records` directly. Read as integration across two versions of the collector's output, that holds, so it isn't a gap.
- test-plan.md § Cases C19 is withdrawn and still listed in O4's `Cases` and shows O4. The reviewer reads that as keeping the withdrawal visible from O4, as TR-012 asked, not as a planned case missing.
- spec.md FR-006 gives `implementation` to "`implement` or a step the repository declares" and says nothing of a step that is neither; plan.md and O31 give `implementation` to every step that isn't built in, mistyped ones included, because the records don't list declared steps. The reviewer reads that as the plan settling a case the spec leaves open, consistent with data-model.md and the contract, not as a contradiction of FR-006. C27's `ui-design` is a declared step in this repository's own example, so the case shows FR-006's stated half directly.
