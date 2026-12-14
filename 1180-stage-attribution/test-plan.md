# Test plan: wfctl measure labels each call's activity from evidence

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 12e49d189eba6642120ec2e1c214574f40e24ea4 |
| spec.md | 6fc272c1f86d1e2a9e37f45099d1a48efc291142 |
| plan.md | 862902f33dedb212af8a69b7cb0500397056aa04 |
| research.md | 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324 |
| data-model.md | 045277c1f31273603fad7c3d12c04136b5a5026b |
| quickstart.md | a21044f0f691e58488baca51110f1f7dba6244c2 |
| contracts/measurement-summary.md | 95699c8abf7ece617de6e2fa1eb7846eeee9ab39 |
| issue #1180 | b7b4ba333b9104de4c63e3a0a34572226e837613 |
| docs/architecture/call-activity-from-evidence.md | 91a65df95934bade133d551cbca473b7d0dc63a5 |
| docs/architecture/step-events-carry-task-counts.md | 7e8d882254902e2c66af1a46ceb28df426544c06 |
| docs/architecture/design/1180-activity-evidence-ladder.md | 7dd4b5b22e005eb33170306f887f735c05d84e52 |
| docs/architecture/design/1143-summary-derives-from-records.md | fc3f389ed548de9bf446df48c8d4c5e32e86dcda |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 |
| docs/architecture/fix-commit-names-corrected-rule.md | 464145d6bc2cbb29a4520a7bd07d5b292cdf5272 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

docs/architecture/testing-policy.md applies. The change alters behavior, so each new or changed case is committed failing before the code that makes it pass. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1180, acceptance criterion 1; step-events-carry-task-counts | After a completed review, `implement` reopening with an incomplete task makes the following coordinator calls `implementation`, unless a fix commit, a review window, or a correction window covers them | unit | planned | C36, C37, C38 |
| O2 | issue #1180, acceptance criterion 2; design.md rules 5 and 7 | A coordinator call fixing a review finding reads as `correction`: in the window after a completed run that reported a finding, and on a commit carrying `Corrects` | unit | planned | C3, C4 |
| O3 | issue #1180, acceptance criterion 3; call-activity-from-evidence | Every stage row in `measurement.json` carries its calls and tokens by basis, `recorded` and `inferred`, and the unattributed row carries its reasons | unit | planned | C9 |
| O4 | issue #1180, additional criterion 1 | Replaying a return to work after review distinguishes correction from implementation, and an ambiguous case reads `unattributed` with `no-evidence-after-review` | unit | planned | C3, C5, C19 |
| O5 | issue #1180, additional criterion 2; design.md rules 1 - 3 | A reviewer linked to a run slot or a plan or testing pass writer is `review` `recorded`, including a plan review before any code review, and a reviewer found by description alone is `review` `inferred` | unit | planned | C1, C2 |
| O6 | issue #1180, additional criterion 2; design.md rule 9; plan.md § Where each rule's evidence comes from, the rule 9 bullet | A non-reviewer subagent takes the label of its coordinator's latest call at or before the subagent's first call, as `inferred`, for every call it makes, never review or correction from its role or the time alone | unit | planned | C6 |
| O7 | issue #1180, additional criterion 3; design.md rule 6 | Two coordinator sessions with calls in one review window give `unattributed` `concurrent-sessions`, and a run that never completed gives `unattributed` `run-never-completed` | unit | planned | C7 |
| O8 | issue #1180, additional criterion 3 | A session restart in a fix loop, so a new coordinator session with a `start` for `implement`, keeps the correction window's label | unit | planned | C8 |
| O9 | issue #1180, additional criterion 4; design.md level 1 state 4; plan.md § Where each rule's evidence comes from, the rule 4 bullet | A call running `wfctl verify`, `wfctl pre-open`, or `wfctl arch check` is `verification` `inferred`, and a failed verify event isn't counted as passed in the report | unit | planned | C10 |
| O10 | issue #1180, additional criterion 5; spec FR-007; plan.md § Where each rule's evidence comes from | Each call carries a position, the step of the last `start` or `resume` before it from any session, or `unknown`, separate from its activity, and the summary has a `position` breakdown | unit | planned | C11, C26 |
| O11 | issue #1180, additional criterion 6 | The activity rows, and the position rows, each add up to the delivery's call and token totals, so no call counts twice or not at all | unit | planned | C9, C11 |
| O12 | issue #1180, additional criterion 6; design.md level 1; spec FR-012 | `measurement.md` shows the basis columns, the attribution coverage line, the unattributed reasons, the usage collection line apart from the attribution, and the position table, and the compact lines show the attributed share, for a measured input, an input with no calls, and an input with partial usage | unit | planned | C12 |
| O13 | issue #1180, additional criterion 7; 1143-summary-derives-from-records | Reclassifying the records file after the logs are deleted keeps every call's identity and tokens and the enrollment intervals, and two runs give the same labels and digest | unit | planned | C13 |
| O14 | issue #1180, additional criterion 8; spec SC-001, SC-003 | A bounded comparison of the 1078, 354, and 1167 branches under `classify 2` and `classify 3` is written, naming changed figures, limits, and gaps, claiming no savings, and showing that each branch's activity and position rows add up to its totals | walkthrough | planned | C17 |
| O15 | design.md; call-activity-from-evidence Consequences | The summary's `rules` is `classify 3` | unit | planned | C9 |
| O16 | call-activity-from-evidence Consequences; spec FR-013 | A verify event's record keeps `seconds` | unit | planned | C14 |
| O17 | call-activity-from-evidence Consequences; measurement-evidence-kept-with-specs | An `end` event's `step` keeps only the step's name, hyphenated names included, so no command text from the status line reaches a record | unit | planned | C15 |
| O18 | call-activity-from-evidence Consequences; fix-commit-names-corrected-rule | A commit record says whether the commit carries a `Corrects` trailer, read from git's parsed trailers, so a trailer quoted in a body doesn't count | integration | planned | C16 |
| O19 | 1180-activity-evidence-ladder Verification | When one call has evidence for two rules, the rule earlier in the order wins, for each pair of neighboring rules in the order | unit | planned | C1, C29 |
| O20 | design.md rule 10; spec FR-006 | Before any review starts, a coordinator call takes `planning` or `implementation` from its position as `inferred`, and with no step event before it, `unattributed` `no-step-event` | unit | planned | C5, C20 |
| O21 | design.md level 1 state 3; spec US4 scenario 5 | Records collected before this change, with no `corrects` on commits and no `seconds` on verify events, are classified without a crash, and the calls the missing fields would have decided read `unattributed` | unit | planned | C18 |
| O22 | spec Edge Cases | A review run with no start time opens no window while its reviewers stay `review` by report link; a call in both a correction window and a new run's window takes the run window; a commit matched by two sessions in one second goes to neither; a subagent whose coordinator has no earlier call is `unattributed` `no-step-event` | unit | planned | C21 |
| O23 | spec FR-017 | Classification changes no record: the records passed in are equal before and after | unit | planned | C13 |
| O24 | spec FR-004a, Clarifications Q2 and Q3 | A correction window ends at the next `review-start`, a sign-off, or a `start` or `resume` for `pre-open` or `complete`, and a run with no report records opens a correction window only when a `Corrects` commit falls in it | unit | planned | C22 |
| O25 | spec FR-004, Clarifications Q1; plan.md § Where each rule's evidence comes from, the concurrency bullet | Two sessions are concurrent in a window only when each session's span starts before the other's ends; spans that follow one another or touch at one second aren't | unit | planned | C7, C8 |
| O26 | spec US7, FR-019 | Only the call that runs a measurement is measuring overhead; the earlier calls in its turn are delivery | unit | planned | C23 |
| O27 | contracts/measurement-summary.md Invariants and `outcome.verify` | Each stage row's `basis` or `reasons` add up to the row, `attribution` adds up to the totals and its shares equal the stage rows', `attribution.usage` copies the calls' availability, and each verify outcome carries `seconds` or null | unit | planned | C9, C10 |
| O28 | plan.md § Record identity and migration 1; spec FR-013, US4 scenario 1 | Collecting an event log before and after this change gives the same event IDs and the same number of event records, for a log holding a verify event with `seconds` and an `end` event with status text | integration | planned | C24 |
| O29 | plan.md § Record identity and migration 2 and 3; spec SC-005 | A re-read event replaces the stored record's values, and a stored `end` record's step is trimmed on merge even with no event log | unit | planned | C25 |
| O30 | spec FR-007 | A `start` logged by one session sets the position of every session's later calls | unit | planned | C26 |
| O31 | spec FR-006; plan.md § Where each rule's evidence comes from, the rule 10 and non-built-in step bullets; data-model.md position mapping; contracts/measurement-summary.md `breakdowns.position` | Before any review run, a coordinator call at position `review`, `pre-open`, or `complete` is `unattributed` `no-activity-evidence`, and one after a step that isn't built in is at position `implementation` with activity `implementation` `inferred` | unit | planned | C27 |
| O32 | plan.md § Measuring time; spec US7 scenario 2 | `agent_time` and `measuring_time` split each turn by the calls' own `measurement` value | unit | planned | C23 |
| O33 | plan.md § Record identity and migration 4 | A stored commit without `corrects` takes the re-read's `corrects`, and a stored call takes the re-read's `measurement` | unit | planned | C28 |
| O34 | spec US1 scenario 4; design.md rule 6 | A coordinator call between a run's start and completion, with no other coordinator session active, is `review` `inferred` | unit | planned | C30 |
| O35 | issue #1180, #1039's criterion 1; spec US8 scenario 1, FR-004b | After a plan review pass at a planning step whose counts sum to more than zero, coordinator calls are `correction` `inferred` until the next finished pass, a `review-start`, a sign-off, or a step other than the pass's, and a pass with no finding opens no correction window | unit | planned | C31 |
| O36 | spec US8 scenario 2, FR-004b | After a testing review pass at a planning step, coordinator calls are `unattributed` `pass-findings-not-recorded` until the same closers | unit | planned | C32 |
| O37 | spec US8 scenario 3, FR-004b | A testing review pass at `implement` opens no window, so the build after it takes position `implementation` | unit | planned | C33 |
| O38 | issue #1180, #1039's criterion 2; spec US8 scenario 4, FR-020 | A subagent's time inside a coordinator's turn adds to `agent_effort` and not to `agent_time`, and a measuring call adds to neither | unit | planned | C34 |
| O39 | spec US8 scenario 5, FR-020 | The idle time between a continued subagent's two legs adds to neither `agent_effort` nor `agent_time` | unit | planned | C35 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a subagent with a report slot that also runs `pytest` is `review` `recorded`, and one found by description alone is `review` `inferred` | O5, O19 | yes |
| C2 | new: a plan review pass writer before any code review is `review` `recorded`, and its coordinator's calls stay `planning` | O5 | yes |
| C3 | new: after a completed run reporting a finding, coordinator calls up to the next `review-start` are `correction` `inferred`, and after a completed run with no finding and no `Corrects` commit they are `unattributed` `no-evidence-after-review` | O2, O4 | yes |
| C4 | new: a coordinator call that commits, matched to the one commit carrying `Corrects` in its span, is `correction`, also after the last review run | O2 | yes |
| C5 | new: before the first `review-start`, coordinator calls take `planning` from `plan` and `implementation` from `implement`, and a call before any step event is `unattributed` `no-step-event` | O4, O20 | yes |
| C6 | new: an explore subagent inside a correction window is `correction` `inferred`; one outside any window after review is `unattributed` with its coordinator's reason; and a subagent whose first call is inside a correction window and whose later calls fall after the window ends keeps `correction` on every call | O6 | yes |
| C7 | new: two coordinator sessions whose spans overlap inside one review window are both `unattributed` `concurrent-sessions`; two whose spans follow one another, and two whose spans touch at one second, aren't; a run with no `review-complete` gives `run-never-completed`, and its window ends at the next run start in the same group, at each of `review-sign-off`, `review-first-sign-off`, and `review-agent-sign-off`, or at the next `start` or `resume`, while a run start in another group doesn't end it | O7, O25 | yes |
| C8 | new: a new coordinator session that logs `start` for `implement` in a correction window, after the old session's last call, keeps `correction` | O8, O25 | yes |
| C9 | new: the stage rows of a mixed records file carry `basis`, the unattributed row carries `reasons`, each `basis` and `reasons` entry adds up to its row, the rows add up to the delivery totals, `attribution.calls` and `attribution.output` add up to the same totals, `attribution`'s recorded and inferred shares equal the sums of the stage rows' `basis` entries and its unattributed share equals the unattributed row, `attribution.usage` equals `values.calls`' availability for a measured input and for a partial-usage input, and `rules` is `classify 3` | O3, O11, O15, O27 | yes |
| C10 | new: calls running `wfctl verify`, `wfctl pre-open`, and `wfctl arch check` are `verification` `inferred`, the report's verify line counts a failed run as not passed, and `outcome.verify` carries `seconds` for a verify event that has it and null for one that doesn't | O9, O27 | yes |
| C11 | new: each call's position follows the last `start` or `resume` before it, a call before any step event has position `unknown`, a call after a step that isn't built in has position `implementation`, no position key outside the contract's six appears, the position rows add up to the totals, and position and activity differ for a correction call at position `implementation` | O10, O11 | yes |
| C12 | new: `render` and `compact` print the basis columns, the coverage line, the reasons, the usage line, the position table, and the attributed share for a measured input; `attribution: no calls` for an input with no calls; and the usage line naming partial usage apart from the attribution line for a partial-usage input | O12 | yes |
| C13 | tests/test_measure_summary.py::test_the_summary_rebuilds_from_the_records_file_alone, changed for O13 and O23: the records it rebuilds from include review runs, a `Corrects` commit, enrollment, and calls in each window; it asserts the labels from two summaries are equal, that `intervals` match the stored enrollment, and that a deep copy of the records taken before classifying equals the records after | O13, O23 | yes |
| C14 | new: `event_records` keeps a verify event's `seconds`, and drops a `seconds` that is a string | O16 | yes |
| C15 | new: an `end` event whose `step` is "implement 27/27 done  light pass needed at 2cdae44 — run `wfctl verify --light`" is stored with step `implement`, one whose `step` is "pre-open 0/3 checks — run `wfctl pre-open`" is stored with step `pre-open`, and a `step` with no step name is dropped | O17 | yes |
| C16 | new: in a temporary repository, a commit with a `Corrects` trailer is `corrects` true, and a commit quoting `Corrects: x` in its body without a trailer is false | O18 | yes |
| C17 | walkthrough: rerun `wfctl measure` on each of the three branches' records under both rules versions, check that each branch's activity rows and position rows add up to its totals, give the activity split of the 1167 branch's coordinator calls after the first review with no write, commit, or verification under both rules versions, and write the comparison | O14 | |
| C18 | new: a records file with commits lacking `corrects` and verify events lacking `seconds` classifies, the window rules give `concurrent-sessions` when two sessions overlap, and `outcome.verify` carries null `seconds` | O21 | yes |
| C19 | tests/test_measure_summary.py::test_after_a_review_starts_a_write_is_correction_and_a_read_is_review, withdrawn by the change: it pins the rule this change removes, and C3 and C7 take its place | O4 | |
| C20 | tests/test_measure_summary.py::test_a_call_in_the_same_second_as_what_it_follows_takes_its_stage, changed for O20: the same half-second ordering, asserted through `attribute` instead of `_stage` | O20 | yes |
| C21 | new: the four edge cases in the spec, one parametrized test each: an untimed run, overlapping windows, a shared-second commit, and an orphan subagent | O22 | yes |
| C22 | new: a correction window closed by each of a `review-start`, a `review-sign-off`, a `review-first-sign-off`, a `review-agent-sign-off`, and a `start` and a `resume` for each of `pre-open` and `complete`, parametrized, and a run with no reports that opens a window only with a `Corrects` commit in it | O24 | yes |
| C23 | tests/test_measure_claude.py::test_only_a_turn_that_runs_a_measurement_is_overhead, changed for O26: the call before the measuring one is expected `False`; plus new: a three-call turn whose last call measures gives delivery for the first two, a `measuring_time` of the last call's share, and an `agent_time` of the first two calls' share | O26, O32 | yes |
| C24 | new: an event log holding a `verify` event with `seconds` and an `end` event whose step is status text gives, through `event_records`, the IDs pinned from the code before the change, and collecting the same log twice across the change leaves one record per event | O28 | yes |
| C25 | new: merge of a stored event and a re-read with a new `seconds` keeps the re-read's values, and merge of stored `end` records holding "implement 27/27 done  … run `wfctl verify --light`" and "pre-open 0/3 checks — run `wfctl pre-open`" with no new events stores steps `implement` and `pre-open` | O29 | yes |
| C26 | new: session B logs `start` for `implement` while session A is at `plan`, and session A's later calls take position `implementation` | O10, O30 | yes |
| C27 | new: with no review run, coordinator calls after a `resume` for `review`, `pre-open`, `complete` are `unattributed` `no-activity-evidence`, and after a step `ui-design`, which isn't built in, are `implementation` `inferred` | O31 | yes |
| C28 | new: merge of a stored commit without `corrects` and a re-read with `corrects` true keeps true, and merge of a stored call with `measurement` true on a non-measuring call and a re-read with false keeps false | O33 | yes |
| C29 | new: parametrized over each pair of neighboring rules that one call can carry, a call with evidence for both takes the earlier rule's label and basis. For a subagent: report link over description, pass writer over description, description over verification, and verification over its coordinator's label. For a coordinator: verification over fix commit, fix commit over run window, run window over correction window, and correction window over position. The pairs with rule 8 wait on E1 | O19 | yes |
| C30 | new: one coordinator session's call between a run's start and completion, with no other coordinator session's calls in the window, is `review` `inferred` | O34 | yes |
| C31 | new: `test_coordinator_edits_after_a_plan_review_that_found_something_are_correction`, `test_a_clean_plan_review_or_an_interrupted_one_opens_no_correction_window`, and `test_the_next_plan_review_ends_the_last_ones_correction_window` in `tests/test_measure_activity.py` | O35 | yes |
| C32 | new: `test_work_after_a_testing_review_is_unattributed_since_its_findings_are_not_recorded` in `tests/test_measure_activity.py` | O36 | yes |
| C33 | new: `test_a_testing_review_on_the_no_spec_route_leaves_the_build_as_implementation` in `tests/test_measure_activity.py` | O37 | yes |
| C34 | new: `test_a_subagent_inside_a_coordinator_turn_adds_to_effort_and_not_to_agent_time` and `test_measuring_calls_count_toward_neither_effort_nor_agent_time` in `tests/test_measure_summary.py` | O38 | yes |
| C35 | new: `test_a_continued_subagent_counts_neither_leg_s_idle_gap_as_effort` in `tests/test_measure_summary.py` | O39 | yes |
| C36 | new: `test_implement_reopened_after_a_review_needs_an_incomplete_task`, `test_an_incomplete_task_loses_to_evidence_of_correction`, and `test_counts_from_before_a_review_or_left_stale_by_a_later_one_decide_nothing` in `tests/test_measure_activity.py` | O1 | yes |
| C37 | new: `test_a_step_event_keeps_its_task_counts` in `tests/test_measure_collect.py` | O1 | yes |
| C38 | new: `test_start_and_resume_record_the_task_counts` and `test_a_box_the_completion_record_covers_is_not_an_incomplete_task` in `tests/test_cli_status.py` | O1 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C15, C16: the step name is taken from a free-text line, hyphenated names included, and the trailer from git's parsed trailers rather than a text match |
| P2 silence reads as success | C3, C18, C27, C32: missing evidence reads `unattributed`, never a stage |
| P3 a count stands in for the condition | C3: a run's reported finding count opens a correction window, and a run with no finding doesn't |
| P4 two components compute the same fact and disagree | C9, C11: activity and position rows both add up to the totals `values` reports, and `attribution` agrees with the stage rows |
| P5 a gate trusts an input the gated actor can change | no: measure gates nothing |
| P6 a fallback inherits state that belongs to something else | C6, C7: a subagent's or a second session's calls don't inherit a window that isn't theirs |
| P7 a shipped step can't be invoked | no: no skill or command changes |
| P8 a second host behaves like the first | no: the change edits the Claude Code reader for FR-019, and that reader is the only agent reader `wfctl measure` has, so there is no second host to compare |
| P9 an install leaves state behind | C24, C25, C28: records collected by the previous version stay in the records file, and the change keeps their IDs and replaces their stale values |
| P10 a hand-edited or wrongly typed value crashes | C18, plus the case inside C14 where `seconds` is a string and is dropped |
| P11 a skill's instructions contradict the code | no: no skill changes |

## Escalations

- E1  Closed 2026-12-14: the maintainer accepted `step-events-carry-task-counts`, so O1 is planned and C36 - C38 cover it.

## Assumptions

- The three branches' records files in the spec store stay readable for C17. If one is gone, the comparison says so.
- A commit's time to the second falls between the committing call and the first sign its session moved on: its next call, the next step event, or for its last call the next coordinator call of any session.

## Completion criteria

Every `planned` case passes, the comparison in C17 is written and summarized in the PR body, and E1 is answered by the maintainer or named as open in the PR.

## Assessment

Verdict: gaps

- TR-033 (MAJOR) C31 and C32 show only the next pass closing a pass window, not a `review-start`, a sign-off, or a step change, and not a `start` for the pass's own step staying open.
- TR-034 (MAJOR) A plan pass with counts of zero and one with no counts recorded aren't told apart, so a missing `Open:` line can read as a clean review.
- TR-035 (MINOR) C33 shows a testing pass at `implement` only, not a plan pass there, a built-in non-planning step, or no step event.
- TR-036 (MAJOR) O38 and C34 leave out `waiting_time` staying its own figure and a subagent's first call taking no share.
- TR-037 (MINOR) No case shows overlapping coordinator sessions inside a pass window, which FR-004 reaches through Key Entities.

Reviewed: test-plan.md (planned part) e25096cb74c1ca1b6592cbec05b208032973febc on 2026-12-14T17:46Z

## Open clarifications

None.

## Implementation

| Case | Evidence |
| --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8, C21, C22, C27, C29, C30 | `tests/test_measure_activity.py`, failed on assertions at 99ab0f1f (stub `attribute`), passes at 748ec97e |
| C10 | the activity half in `tests/test_measure_activity.py`, failed at 99ab0f1f, passes at 748ec97e; `test_a_verify_outcome_carries_its_seconds_or_null`, failed on its assertion at dae70b11 and 31a35e98 (the summary read `seconds` before the collector kept it), passes at f7d4cbb5 |
| C9 | `test_each_stage_row_says_how_its_calls_were_attributed` and `test_the_attribution_block_agrees_with_the_stage_rows_and_copies_usage` in `tests/test_measure_summary.py`, failed at dae70b11, pass at 31a35e98 |
| C11, C26 | position mapping and branch-wide position in `tests/test_measure_activity.py`, failed at 99ab0f1f, passes at 748ec97e; `test_position_rows_add_up_to_the_totals_and_differ_from_the_activity` was written after the summary wiring and passes at d7501c82. Replayed at 748ec97e, the parent of 31a35e98, the first commit of that code: escalated: no failure about the behavior before 31a35e98: KeyError 'position', since the breakdown didn't exist. Decides: maintainer |
| C12 | the two report tests in `tests/test_measure_summary.py`, failed on assertions at d7501c82, pass at 2236a78d |
| C13 | the no-mutation half in `tests/test_measure_activity.py` passes at 99ab0f1f and 748ec97e, since the stub changed nothing either. `test_the_summary_rebuilds_from_the_records_file_alone` also passes at dae70b11, before the rules were wired, since `classify 2` was reproducible too. escalated: the case shows no failure before the change, because reproducibility held under the old rules as well. Decides: maintainer |
| C14, C15, C16 | `tests/test_measure_collect.py`, failed on assertions at 37919d1e, pass at f7d4cbb5 |
| C18 | `test_records_from_before_this_change_classify_without_the_new_fields`, failed at dae70b11, passes at 31a35e98 |
| C19 | withdrawn at dae70b11 |
| C24 | `test_an_event_keeps_the_id_the_collector_gave_it_before_this_change` passes at 37919d1e and f7d4cbb5: it pins the IDs the code gave before the change, so it guards the change rather than failing before it. escalated: no failure before the change, by design. Decides: maintainer |
| C25 | the stored-step trim in `tests/test_measure_records.py` failed on assertions at 37919d1e, passes at f7d4cbb5; the re-read half passes at 37919d1e too, since events carry no session and the old rule already replaced them. escalated: that half shows no failure before the change. Decides: maintainer |
| C28 | `test_a_reread_commit_and_call_take_the_new_corrects_and_measurement` passes at 37919d1e, since commits and calls carry no session or share one. escalated: no failure before the change. Decides: maintainer |
| C36, C37, C38 | failed on assertions at 85be25c4, pass at c5ec1ca9 |
| C23 | `tests/test_measure_claude.py::test_only_a_turn_that_runs_a_measurement_is_overhead` and `tests/test_measure_summary.py::test_a_checkpoint_at_the_end_of_a_turn_counts_only_its_own_share_as_measuring`, failed on assertions at 980e53eb, pass at e65f799c |
| C20 | the same-second ordering through `attribute` in `tests/test_measure_activity.py`, failed at 99ab0f1f, passes at 748ec97e; the old `_stage` test was replaced by `test_a_call_half_a_second_after_a_step_event_takes_that_steps_stage` at dae70b11, which passes there too, since the old rule had the same fix |

### Gap analysis

Branch coverage over the measure tests, compared against the diff from `main`, left two changed branches with no test. Both now have one:

1. The concurrent-sessions result inside a correction window (`_activity._correction_window`). `test_two_sessions_overlapping_in_a_correction_window_are_concurrent` (C7) was written after the code. Replayed at 99ab0f1f, the parent of 748ec97e, it fails on its assertion, and it passes at 518a1b1a.
2. A stored `end` step that names no step (`_records.merge`). `test_a_stored_end_step_with_no_step_name_is_dropped` (C25) was written after the code. Replayed at 37919d1e, the parent of f7d4cbb5, it fails on its assertion, and it passes at 518a1b1a.

The remaining uncovered lines in `_render.py`, `_sources.py`, and `_claude.py` are outside the lines this branch changed.
