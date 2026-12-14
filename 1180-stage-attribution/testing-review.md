# Testing review: wfctl measure labels each call's activity from evidence

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | e25096cb74c1ca1b6592cbec05b208032973febc | test plan |
| design.md | 12e49d189eba6642120ec2e1c214574f40e24ea4 | design |
| spec.md | 6fc272c1f86d1e2a9e37f45099d1a48efc291142 | requirements |
| plan.md | 862902f33dedb212af8a69b7cb0500397056aa04 | plan |
| research.md | 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324 | research |
| data-model.md | 045277c1f31273603fad7c3d12c04136b5a5026b | data model |
| quickstart.md | a21044f0f691e58488baca51110f1f7dba6244c2 | validation steps |
| contracts/measurement-summary.md | 95699c8abf7ece617de6e2fa1eb7846eeee9ab39 | contract |
| issue #1180 | b7b4ba333b9104de4c63e3a0a34572226e837613 | issue |
| docs/architecture/call-activity-from-evidence.md | 91a65df95934bade133d551cbca473b7d0dc63a5 | record |
| docs/architecture/step-events-carry-task-counts.md | 7e8d882254902e2c66af1a46ceb28df426544c06 | record (proposed) |
| docs/architecture/design/1180-activity-evidence-ladder.md | 7dd4b5b22e005eb33170306f887f735c05d84e52 | design record |
| docs/architecture/design/1143-summary-derives-from-records.md | fc3f389ed548de9bf446df48c8d4c5e32e86dcda | design record |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 | record |
| docs/architecture/fix-commit-names-corrected-rule.md | 464145d6bc2cbb29a4520a7bd07d5b292cdf5272 | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk, including the refreshed spec.md, plan.md, data-model.md, issue, and record rows.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of c93db780ef05eec8839b68e35351ea0d7982b441
- Context: fresh
- Rubric: every part (cross-references 1 - 5, requirement and risk coverage, invariants, expected outcomes and their sources, scenario selection and techniques, test levels, reuse of existing tests, failure families, completion criteria; exemption claims not applicable, since none is claimed)

This re-review read the five open findings' rows again (O25, C11, C22, C26, C29, O14, C17, and C7's closers), and the new rows against their sources: O35 - O39 and C31 - C35 against spec.md US8 and FR-004b, FR-006, FR-020, plan.md § Where each rule's evidence comes from (the rule 7 bullet) and § Measuring time, data-model.md § Working state, § Summary values and § Label, the contract, and issue #1180's two criteria from #1039. Every obligation's `Cases` cell and every case's `Shows` cell were checked both ways again, including the five new pairs. The rows the earlier report quoted were read against that text and still match. The existing tests C13, C19, C20, and C23 name were confirmed in an earlier run, and their rows are unchanged.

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
- Fixed by: C29, listed under O19. The narrower gap it left was TR-027, now fixed.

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
- Fixed by: C22 now covers `review-start`, `review-sign-off`, and a `start` and a `resume` for each of `pre-open` and `complete`. The two sign-off events it left out were TR-028, now fixed.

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

### TR-027 · MAJOR · fixed

- About: O19 and C29 (which pairs of the order are tested)
- Evidence (at the earlier review): test-plan.md § Cases C29: "parametrized over each pair of neighboring rules in the order, a call carrying evidence for both takes the earlier rule's label and basis". design.md § Level 3 and data-model.md § Rule order: rules 1 - 3 and 9 apply only to subagents, rules 5 - 7 and 10 only to coordinator calls, and rule 4 to any call ("A call that runs ..."). So with rule 8 unbuilt (E1), the neighbors 7 and 9, and 9 and 10, can never share a call, and C29 can't construct them. The pairs that can share a call and aren't neighbors in the full list go untested: rule 4 over rule 9 (a non-reviewer subagent that runs `pytest`) and rule 7 over rule 10.
- Why it matters: an implementation that runs rule 9 before rule 4 labels a subagent's test run with its coordinator's label, and passes C29 and every other case, since C1 pins rule 1 over rule 4 and no case gives a non-reviewer subagent a verification command. Rule 7 over rule 10 is shown only in passing by C3.
- Response: define C29's pairs as neighbors among the rules that apply to the same kind of call (subagents: 1, 2, 3, 4, 9; coordinator calls: 4, 5, 6, 7, 10), so the parametrization includes 4 before 9 and 7 before 10, and say the 8 pairs wait on E1.
- Fixed by: C29 now reads "parametrized over each pair of neighboring rules that one call can carry", with subagent pairs "report link over description, pass writer over description, description over verification, and verification over its coordinator's label", coordinator pairs "verification over fix commit, fix commit over run window, run window over correction window, and correction window over position", and "The pairs with rule 8 wait on E1". That includes 4 over 9 and 7 over 10. Rules 1 and 2 both give `review` `recorded`, so no label could tell their order, which is why the plan leaves that pair out; see Disagreements.

### TR-028 · MINOR · fixed

- About: C22 (the two remaining sign-off closers)
- Evidence (at the earlier review): spec.md FR-004a and Clarifications Q2 name three sign-off events, `review-sign-off`, `review-first-sign-off`, and `review-agent-sign-off`. test-plan.md § Cases C22 parametrizes over `review-sign-off` only.
- Why it matters: a closing set missing `review-first-sign-off` or `review-agent-sign-off` keeps a correction window open past the sign-off, and C22 passes.
- Response: add `review-first-sign-off` and `review-agent-sign-off` to C22's parametrization, and to C7's never-completed window closers.
- Fixed by: C22 now names "a `review-start`, a `review-sign-off`, a `review-first-sign-off`, a `review-agent-sign-off`, and a `start` and a `resume` for each of `pre-open` and `complete`", and C7 ends a never-completed window "at each of `review-sign-off`, `review-first-sign-off`, and `review-agent-sign-off`".

### TR-029 · BLOCKER · fixed

- About: O31, C11, and C27 (a step neither built in nor declared)
- Evidence (at the earlier review): test-plan.md § Cases C11 expects "a step neither built in nor declared appears under its own name", and C27 expects calls after an undeclared step `ghost` to be `unattributed` `no-activity-evidence`; O31 sources both to plan.md, which says "A step event naming a step that is neither built in nor declared gives that name as the position. Rule 10 gives such a call `unattributed`, `no-activity-evidence`". data-model.md § Label: position takes one of `planning`, `implementation`, `review`, `pre-open`, `complete`, `unknown`, and "any other step gives `implementation`". contracts/measurement-summary.md § `breakdowns.position`: "Keys `planning`, `implementation`, `review`, `pre-open`, `complete`, and `unknown`". spec.md FR-006 names only `implement` and declared steps, so it doesn't settle the undeclared case.
- Why it matters: the sources give two outcomes for one input. Code built to data-model.md labels a `ghost` call position `implementation` and activity `implementation`, failing C11 and C27; code built to C11 writes a `ghost` key into `breakdowns.position` that the contract doesn't allow. Either way a stated source goes unshown.
- Response: reconcile the sources, by amending data-model.md and the contract to the plan's rule or plan.md to data-model.md's, and point O31's `Source` and C11 at the reconciled line; or move the undeclared-step half of O31 to `Escalations` naming who decides.
- Fixed by: plan.md was reconciled to data-model.md. Its new bullet reads "A step that isn't one of the built-in steps maps to position `implementation`, as data-model.md says, and rule 10 gives it `implementation`, `inferred` ... the contract's six position keys stay as they are", and its rule 10 bullet gives `implementation` "for `implement` and any step that isn't built in". O31's `Source` now cites that bullet, data-model.md's position mapping, and the contract's `breakdowns.position`, and expects "position `implementation` with activity `implementation` `inferred`". C11 asserts "a call after a step that isn't built in has position `implementation`, no position key outside the contract's six appears", and C27 asserts calls after `ui-design` "are `implementation` `inferred`". spec.md FR-006 names `implement` and declared steps only, which the plan's rule covers; see Disagreements. The narrower wording gap left in C26 and C11 is TR-031.

### TR-030 · MAJOR · fixed

- About: spec.md SC-001 and O14, C17
- Evidence (at the earlier review): spec.md SC-001: "On the 1167 branch, the 382,442 output tokens of coordinator work with no write, commit, or verification after the first review are no longer all review. Each is review, correction, or unattributed according to its window." test-plan.md § Obligations O14 cites "issue #1180, additional criterion 8; spec SC-003" and names changed figures, limits, gaps, and the row sums; no obligation cites SC-001.
- Why it matters: the comparison can be written with every figure and still never state what became of those 382,442 tokens, so the success criterion the issue opened on is shown only in passing.
- Response: add SC-001 to O14's `Source`, and to C17 that the comparison gives the activity split of the 1167 branch's coordinator calls after the first review with no write, commit, or verification, under both rules versions.
- Fixed by: O14's `Source` now reads "issue #1180, additional criterion 8; spec SC-001, SC-003", and C17 gives "the activity split of the 1167 branch's coordinator calls after the first review with no write, commit, or verification under both rules versions".

### TR-031 · MINOR · fixed

- About: C26, C11, and O30 (position value against the step name)
- Evidence (at the earlier review): test-plan.md § Cases C26: "session A's later calls take position `implement`"; C11: "position and activity differ for a correction call at position `implement`". data-model.md § Label: position takes one of `planning`, `implementation`, `review`, `pre-open`, `complete`, `unknown`, and "`implement` gives `implementation`"; spec.md US3: "while the branch sits at `implement` shows position implementation". C11 itself asserts "no position key outside the contract's six appears".
- Why it matters: a test written literally from C26 asserts a position of `implement`, which code built to data-model.md never gives, so the case either fails correct code or tempts a `implement` position that C11's own assertion forbids. The intended outcome is clear from the sources, which is why this is MINOR.
- Response: in C26 and C11, say position `implementation` (from a `start` for `implement`), so the step name and the position value aren't read as one.
- Fixed by: C26 reads "session A's later calls take position `implementation`", and C11 reads "position and activity differ for a correction call at position `implementation`".

### TR-032 · MINOR · fixed

- About: O25 (concurrency wording)
- Evidence (at the earlier review): test-plan.md § Obligations O25: "Two sessions are concurrent in a window only when one's span starts before the other's ends". plan.md § Where each rule's evidence comes from, the reworded concurrency bullet: "only when each session's span starts before the other's ends". Read as written, O25's condition holds for two spans that follow one another, since the first starts before the second ends, which contradicts O25's own second clause.
- Why it matters: C7 pins sequential and touching spans as not concurrent, so a test written from C7 still shows plan.md's rule; but O25's outcome text no longer matches the bullet its `Source` cites, and a reader taking O25 alone would build the weaker condition.
- Response: change O25's "one's span" to "each session's span", matching plan.md.
- Fixed by: O25 now reads "Two sessions are concurrent in a window only when each session's span starts before the other's ends; spans that follow one another or touch at one second aren't", matching plan.md's concurrency bullet.

### TR-033 · MAJOR · open

- About: O35, O36, C31, C32 (what closes a pass window)
- Evidence: spec.md FR-004b: a finished pass's window "MUST ... end at the next finished pass, a `review-start`, a sign-off, or a `start` or `resume` for a step other than the pass's." test-plan.md § Cases C31 names three tests: a plan review that found something gives `correction`, "a clean plan review or an interrupted one opens no correction window", and "the next plan review ends the last one's correction window". C32 names one test, "work after a testing review is unattributed since its findings are not recorded". Neither case gives an input or an assertion beyond its test name. Of the closers O35 and O36 list, only the next pass has a test. No case puts a call after a `review-start`, after each sign-off event, after a `start` or `resume` for another step, or after a `start` for the pass's own step, which FR-004b says doesn't close it.
- Why it matters: a window that never closes at a `review-start`, a sign-off, or a step change keeps labelling the build as `correction` or `unattributed`, and one that closes on any `start` ends at a restart inside planning. Each passes C31 and C32 as named, and C22 and C7 check only the run windows' closers.
- Response: have C31 and C32 say what each test builds and asserts, and parametrize the closers over `review-start`, each of the three sign-off events, and a `start` and a `resume` for another step, with a `start` for the pass's own step not closing it, for the plan pass and the testing pass alike.

### TR-034 · MAJOR · open

- About: O35, C31, and Failure families P2, P3 (a pass with counts of zero against a pass with none recorded)
- Evidence: spec.md FR-004b: the window "MUST be correction when the pass's finding counts sum to more than zero, and MUST make its coordinator calls unattributed with `pass-findings-not-recorded` when the pass records no counts"; FR-006 gives a call in a pass window with no earlier rule `planning` from a planning position. plan.md § Where each rule's evidence comes from, the rule 7 bullet: "A plan pass's `severities` come from its scan section's `Open:` line". test-plan.md § Obligations O35 says "a pass with no finding opens no correction window", and O36 is about a testing review pass. No outcome gives the calls after a clean plan pass, and no case gives a plan pass whose scan section has no `Open:` line or one that doesn't parse.
- Why it matters: code that reads a missing or unparsable `Open:` line as zero findings gives those calls `planning`, passes C31's clean case and C32's testing pass, and reports silence as a clean review. That's the failure P2 and P3 name, so their rows don't hold for FR-004b's second half.
- Response: state in O35 that a clean plan pass leaves its calls `planning` `inferred`, add to C31 a plan pass with counts of zero and one with no counts, whose calls read `unattributed` `pass-findings-not-recorded`, and name C31 under P2 and P3.

### TR-035 · MINOR · open

- About: O37, C33 (which steps open no window)
- Evidence: spec.md FR-004b: "A pass made at any other step MUST open no window." test-plan.md § Cases C33 names one test, a testing review at `implement`. The plan pass at `implement`, a pass at `review`, `pre-open`, or `complete`, and a pass with no step event before it (position `unknown`) have no case.
- Why it matters: code that skips only a testing pass at `implement` opens a window for the other steps, and passes C33.
- Response: parametrize C33 over a plan pass and a testing pass at `implement`, at a built-in step that isn't a planning step, and with no step event before it.

### TR-036 · MAJOR · open

- About: O38, O39, C34 (the figures beside `agent_effort`)
- Evidence: spec.md US8 scenario 4: "its time adds to `agent_effort` and not to `agent_time`, and `waiting_time` stays its own figure"; FR-020: "A subagent's first call, and its first call after a prompt in its session, MUST take no share, so effort is a lower bound"; issue #1180's criterion from #1039: "cumulative agent effort, elapsed time, and waiting time as separate figures". test-plan.md § Obligations O38 names `agent_effort` and `agent_time`, and O39 the gap between two legs. No obligation or case names `waiting_time`, and none says a subagent's first call takes no share at the start of its first leg.
- Why it matters: code that folds a subagent's time into `waiting_time`, or that gives each subagent's first call a share, passes C34 and C35, and the issue's separate-figures criterion is shown only by the two it names.
- Response: add to O38 that `waiting_time` is unchanged by the subagent's time and that a subagent's first call takes no share, and have C34 assert both, with the first leg's first call.

### TR-037 · MINOR · open

- About: O35, O36 (concurrent sessions inside a pass window)
- Evidence: spec.md FR-004: a coordinator call is labelled "by a run window or a correction window only when no other coordinator session's call span overlaps"; Key Entities: a pass "opens one too, under FR-004b"; data-model.md § Working state: `spans` is kept "per window". test-plan.md § Cases C31 and C32 have no overlapping sessions, and the plan's rule 7 bullet doesn't say whether FR-004 applies to a pass window.
- Why it matters: a pass window ignoring FR-004 labels two overlapping sessions `correction`, and a window applying it gives `concurrent-sessions`; the plan shows neither.
- Response: add to C31 two overlapping coordinator sessions after a plan pass that found something, expecting `unattributed` `concurrent-sessions` as FR-004 gives it.

## Disagreements

- test-plan.md § Obligations O1's `Cases` cell names E1, an escalation, not a case. Read against check 1 this is a dangling reference, but the disposition is `escalated` and E1 exists under `Escalations` with who decides and what holds until then, so the reviewer reads it as a pointer rather than a gap.
- test-plan.md § Obligations O28's level is `integration`, and C24 calls `event_records` directly. Read as integration across two versions of the collector's output, that holds, so it isn't a gap.
- test-plan.md § Cases C19 is withdrawn and still listed in O4's `Cases` and shows O4. The reviewer reads that as keeping the withdrawal visible from O4, as TR-012 asked, not as a planned case missing.
- spec.md FR-006 now reads "implementation from `implement` or any other step that isn't a planning step, `review`, `pre-open`, or `complete`", so the earlier reading that the spec left a step that is neither declared nor built in open no longer applies, and O31 and C27 match it.
- test-plan.md § Cases C29 leaves out the pair of rule 1 (report link) over rule 2 (pass writer). Both give `review` `recorded`, so a swapped order changes no label or basis and no test through the summary could tell them apart. The reviewer reads the omission as right, not as a gap.
- data-model.md § Label lists five unattributed reasons and not `pass-findings-not-recorded`, which spec.md FR-004b and O36 name. The test plan follows the spec, so it isn't a plan gap, but data-model.md is out of step with the spec and the plan's input row will need its identity refreshed when it's amended.
- Issue #1180's criterion from #1039 says "the report gives cumulative agent effort, elapsed time, and waiting time as separate figures", and spec.md FR-020 and O38 put `agent_effort` in the summary only; FR-012 and O12 don't list it among the figures `measurement.md` shows. The reviewer reads the spec as the settled scope and files no finding, but a reader of the issue could expect it in the rendered report, and the maintainer can say if so.
