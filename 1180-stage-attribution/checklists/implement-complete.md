Implementation complete: 2026-12-14

## Tasks at completion

~~~~markdown
---
description: 'Task list for #1180: wfctl measure labels each call's activity from evidence'
---

# Tasks: wfctl measure labels each call's activity from evidence

**Input**: design documents in `/home/pfms/wfctl-specs/1180-stage-attribution/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/measurement-summary.md, test-plan.md

**Tests**: the testing policy applies. Each test task is committed failing before the code that makes it pass, and names the obligations it carries from test-plan.md.

**Organization**: tasks are grouped by user story. US6 (rule 8) has no tasks, because its obligation O1 is escalated to the maintainer (E1) and waits on `step-events-carry-task-counts`.

## Format: `[ID] [P?] [Story] [Obligations] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story from spec.md
- **[O…]**: the test-plan obligations a test task carries

## Phase 1: Setup

- [x] T001 Create `tests/test_measure_activity.py` with a records-builder helper for calls, runs, reports, passes, events, and commits, and the `NO_COLOR` pin the other measure tests use; verify with `uv run pytest -q tests/test_measure_activity.py` collecting zero tests without error

## Phase 2: Foundational

**Purpose**: the module the rules live in, so every story phase can add its rules and tests.

- [x] T002 Create `wfctl/evidence/_measure/_activity.py` with `RULES = "classify 3"`, the `Context` built once from the records (windows, spans, commits by call, writers, slots, step events), a `Label` with activity, basis, and reason, and `attribute(records) -> dict[str, tuple[position, Label]]` that returns `unattributed` `no-step-event` for every call; move `_PLANNING_STEPS` here from `wfctl/evidence/_measure/_summary.py` and import it back there; verify with `uv run mypy` and `uv run pytest -q tests/test_measure_summary.py`
- [x] T003 Validate the foundation with `uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

## Phase 3: User Story 1 - Stage figures follow the work, not the first review (P1)

**Goal**: every call gets its activity from the first evidence rule that applies, and `unattributed` with a reason when none does.

**Independent Test**: a records file with a plan review, a code review run, a fix window, and a restart gives each call the label the rule order says.

### Verification

- `uv run pytest -q tests/test_measure_activity.py tests/test_measure_summary.py`

### Tests (committed failing first)

- [x] T004 [P] [US1] [O5, O19] Test report link and reviewer description in `tests/test_measure_activity.py` (C1): a subagent with a report slot that runs `pytest` is `review` `recorded`, and one found by description alone is `review` `inferred`
- [x] T005 [P] [US1] [O5] Test a plan review pass writer before any code review is `review` `recorded` with its coordinator's calls `planning`, in `tests/test_measure_activity.py` (C2)
- [x] T006 [P] [US1] [O2, O4] Test the correction window after a run reporting a finding and the `no-evidence-after-review` case after a run with none, in `tests/test_measure_activity.py` (C3)
- [x] T007 [P] [US1] [O2] Test a committing coordinator call matched to one `Corrects` commit is `correction`, also after the last run, in `tests/test_measure_activity.py` (C4)
- [x] T008 [P] [US1] [O4, O20] Test planning and implementation from position before the first `review-start`, and `no-step-event` before any step event, in `tests/test_measure_activity.py` (C5)
- [x] T009 [P] [US1] [O6] Test subagent inheritance from the coordinator's latest call at or before the subagent's first call, including a subagent whose later calls cross the window's end, in `tests/test_measure_activity.py` (C6)
- [x] T010 [P] [US1] [O7, O25] Test concurrency (overlapping, sequential, and touching spans) and a never-completed run's window closers, same-group run start, sign-off, `start` or `resume`, with another group's run start not closing it, in `tests/test_measure_activity.py` (C7)
- [x] T011 [P] [US1] [O8, O25] Test a restart session logging `start` for `implement` inside a correction window keeps `correction`, in `tests/test_measure_activity.py` (C8)
- [x] T012 [P] [US1] [O9] Test `wfctl verify`, `wfctl pre-open`, and `wfctl arch check` calls are `verification` `inferred`, in `tests/test_measure_activity.py` (C10, first half)
- [x] T013 [P] [US1] [O22] Test the four spec edge cases, parametrized, in `tests/test_measure_activity.py` (C21)
- [x] T014 [P] [US1] [O24] Test every correction window closer, `review-start`, each of `review-sign-off`, `review-first-sign-off`, and `review-agent-sign-off`, and `start` and `resume` for `pre-open` and `complete`, and a run with no reports opening a window only with a `Corrects` commit, in `tests/test_measure_activity.py` (C22)
- [x] T015 [P] [US1] [O19] Test the rule order for each pair of rules that can apply to the same call, built separately for subagent calls (1 over 2, 2 over 3, 3 over 4, 4 over 9) and coordinator calls (4 over 5, 5 over 6, 6 over 7, 7 over 10), in `tests/test_measure_activity.py` (C29)
- [x] T016 [P] [US1] [O34] Test a single coordinator session's call inside a run window is `review` `inferred`, in `tests/test_measure_activity.py` (C30)
- [x] T017 [P] [US1] [O31] Test that before any review run, positions `review`, `pre-open`, and `complete` give `unattributed` `no-activity-evidence`, and a step that isn't built in gives `implementation` `inferred`, in `tests/test_measure_activity.py` (C27)
- [x] T018 [US1] [O4] Withdraw `tests/test_measure_summary.py::test_after_a_review_starts_a_write_is_correction_and_a_read_is_review`, which pins the rule this change removes (C19), in the same commit as T006 and T010

### Implementation

- [x] T019 [US1] Implement rules 1 - 3 (report link, pass writer, reviewer description) in `wfctl/evidence/_measure/_activity.py`; verify with T004, T005
- [x] T020 [US1] Implement rule 4 (verification command, from the call's `verify` flag) in `wfctl/evidence/_measure/_activity.py`; verify with T012
- [x] T021 [US1] Implement rule 5 (fix commit by `Corrects`, one commit per committing call, none when two sessions match) in `wfctl/evidence/_measure/_activity.py`; verify with T007, T013
- [x] T022 [US1] Implement rules 6 and 7 (run window and correction window, with spans, concurrency, and the closers) in `wfctl/evidence/_measure/_activity.py`; verify with T006, T010, T011, T014, T016
- [x] T023 [US1] Implement rules 9 and 10 (subagent's coordinator, pipeline position with `no-activity-evidence`) in `wfctl/evidence/_measure/_activity.py`; verify with T008, T009, T015, T017
- [x] T024 [US1] Validate US1 with `uv run pytest -q tests/test_measure_activity.py tests/test_measure_summary.py` — merge gate

## Phase 4: User Story 7 - A measurement checkpoint doesn't erase the turn it ran in (P1)

**Goal**: only the call that runs a measurement is measuring overhead.

**Independent Test**: a three-call turn whose last call runs `wfctl measure` counts the first two as delivery.

### Verification

- `uv run pytest -q tests/test_measure_claude.py tests/test_measure_summary.py`

### Tests (committed failing first)

- [x] T025 [US7] [O26, O32] Change `tests/test_measure_claude.py::test_only_a_turn_that_runs_a_measurement_is_overhead` to expect `False` for the call before the measuring one, and add a three-call turn test asserting delivery for the first two calls, `measuring_time` of the last call's share, and `agent_time` of the first two calls' share, in `tests/test_measure_claude.py` and `tests/test_measure_summary.py` (C23)

### Implementation

- [x] T026 [US7] Stop spreading `measurement` across the turn in `wfctl/evidence/_measure/_claude.py`, and split each turn's time by the calls' own `measurement` in `_agent_time` in `wfctl/evidence/_measure/_summary.py`, removing `measuring_turns`; verify with T025
- [x] T027 [US7] Validate US7 with `uv run pytest -q tests/test_measure_claude.py tests/test_measure_summary.py` — merge gate

## Phase 5: User Story 2 - Each stage figure says how it was attributed (P1)

**Goal**: `measurement.json` carries each row's basis, the unattributed reasons, and the attribution block, under `classify 3`.

**Independent Test**: a mixed records file's summary passes every invariant in contracts/measurement-summary.md.

### Verification

- `uv run pytest -q tests/test_measure_summary.py`

### Tests (committed failing first)

- [x] T028 [P] [US2] [O3, O11, O15, O27] Test the stage rows' `basis` and `reasons`, that each adds up to its row, that the rows and `attribution` add up to the totals, that `attribution`'s shares equal the stage rows', that `attribution.usage` equals `values.calls`' availability for measured and partial input, and `rules` `classify 3`, in `tests/test_measure_summary.py` (C9)
- [x] T029 [P] [US2] [O9, O27] Test the report's verify line counts a failed run as not passed, and `outcome.verify` carries `seconds` or null, in `tests/test_measure_summary.py` (C10, second half)
- [x] T030 [P] [US2] [O13, O23] Change `tests/test_measure_summary.py::test_the_summary_rebuilds_from_the_records_file_alone` to rebuild from review runs, a `Corrects` commit, enrollment, and calls in each window, asserting equal labels across two summaries, `intervals` matching the stored enrollment, and the records unchanged by classification (C13)
- [x] T031 [P] [US2] [O20] Change `tests/test_measure_summary.py::test_a_call_in_the_same_second_as_what_it_follows_takes_its_stage` to assert the same half-second ordering through `attribute` (C20)
- [x] T032 [P] [US2] [O21] Test a records file from before this change, with no `corrects` on commits and no `seconds` on verify events, classifies with `concurrent-sessions` where two sessions overlap and null `seconds`, in `tests/test_measure_summary.py` (C18)

### Implementation

- [x] T033 [US2] Replace `_stage` with `attribute` in `summarize` in `wfctl/evidence/_measure/_summary.py`, add `basis` and `reasons` to `breakdowns.stage`, add the `attribution` block, `seconds` on each `outcome.verify` entry, and `rules` from `_activity.RULES`; verify with T028 - T032
- [x] T034 [US2] Validate US2 with `uv run pytest -q tests/test_measure_summary.py` — merge gate

## Phase 6: User Story 3 - Pipeline position and activity are shown apart (P2)

**Goal**: each call carries its position, the summary has `breakdowns.position`, and `measurement.md` shows both.

**Independent Test**: a correction call at position `implementation` shows under correction in the stage table and under implementation in the position table.

### Verification

- `uv run pytest -q tests/test_measure_summary.py tests/test_measure_cli.py`

### Tests (committed failing first)

- [x] T035 [P] [US3] [O10, O11] Test position from the last `start` or `resume` from any session, `unknown` before any step event, `implementation` after a step that isn't built in, no key outside the contract's six, the position rows adding up to the totals, and position differing from activity for a correction call at position `implementation`, in `tests/test_measure_summary.py` (C11)
- [x] T036 [P] [US3] [O10, O30] Test session B's `start` for `implement` sets session A's later calls to position `implementation`, in `tests/test_measure_activity.py` (C26)
- [x] T037 [P] [US3] [O12] Test `render` and `compact` print the basis columns, coverage line, reasons, usage line, position table, and attributed share for measured input, `attribution: no calls` for no calls, and the usage line apart from attribution for partial usage, in `tests/test_measure_cli.py` (C12)

### Implementation

- [x] T038 [US3] Add the position mapping to `attribute` in `wfctl/evidence/_measure/_activity.py` and `breakdowns.position` in `wfctl/evidence/_measure/_summary.py`; verify with T035, T036
- [x] T039 [US3] Add the `Recorded` and `Inferred` columns, the coverage, reasons, and usage lines, the position table, and the compact `attributed` line in `wfctl/evidence/_measure/_render.py`; verify with T037
- [x] T040 [US3] Validate US3 with `uv run pytest -q tests/test_measure_summary.py tests/test_measure_cli.py` — merge gate

## Phase 7: User Story 4 - The records keep the evidence the rules need, and nothing typed (P2)

**Goal**: verify events keep `seconds`, commits keep `corrects`, `end` steps keep only the step name, and event IDs don't change.

**Independent Test**: re-collecting an old event log keeps every event ID and trims the stored `end` step.

### Verification

- `uv run pytest -q tests/test_measure_collect.py tests/test_measure_records.py`

### Tests (committed failing first)

- [x] T041 [P] [US4] [O16] Test `event_records` keeps a verify event's `seconds` and drops one that is a string, in `tests/test_measure_collect.py` (C14)
- [x] T042 [P] [US4] [O17] Test an `end` step of status text is stored as `implement`, a `pre-open` status line as `pre-open`, and a step with no step name is dropped, in `tests/test_measure_collect.py` (C15)
- [x] T043 [P] [US4] [O18] Test in a temporary repository that a commit with a `Corrects` trailer is `corrects` true and one quoting it in the body is false, in `tests/test_measure_collect.py` (C16)
- [x] T044 [P] [US4] [O28] Test an event log with a verify event carrying `seconds` and an `end` event of status text gives the event IDs pinned from the code before the change, and two collections leave one record per event, in `tests/test_measure_collect.py` (C24)
- [x] T045 [P] [US4] [O29] Test merge replaces a stored event's values with the re-read's, and trims stored `implement` and `pre-open` status-text steps with no event log, in `tests/test_measure_records.py` (C25)
- [x] T046 [P] [US4] [O33] Test merge gives a stored commit the re-read's `corrects` and a stored call the re-read's `measurement`, in `tests/test_measure_records.py` (C28)

### Implementation

- [x] T047 [US4] Keep verify `seconds`, trim `step` with a shared `step_name`, and keep the digest input unchanged in `event_records` in `wfctl/evidence/_measure/_sources.py`; verify with T041, T042, T044
- [x] T048 [US4] Add `corrects` to `commit_records` from `%(trailers:key=Corrects,valueonly)` in `wfctl/evidence/_measure/_sources.py`; verify with T043
- [x] T049 [US4] Make an `event` record take the re-read's values in `_better_evidence`, and trim stored event steps on merge, in `wfctl/evidence/_measure/_records.py`; verify with T045, T046
- [x] T050 [US4] Validate US4 with `uv run pytest -q tests/test_measure_collect.py tests/test_measure_records.py` — merge gate

## Phase 8: User Story 5 - The change in figures is documented on real branches (P3)

**Goal**: a bounded comparison under `classify 2` and `classify 3` on 1078, 354, and 1167.

**Independent Test**: `comparison.md` names each changed figure, its limits, and its gaps, and claims no savings.

### Verification

- Manual check of `/home/pfms/wfctl-specs/1180-stage-attribution/comparison.md` against the three branches' summaries

- [x] T051 [US5] [O14] Rerun `uv run wfctl measure` on the 1078, 354, and 1167 records under both rules versions, check that each branch's activity and position rows add up to its totals, report how the 1167 branch's 382,442 coordinator output tokens after the first review split under `classify 3` (SC-001), and write `/home/pfms/wfctl-specs/1180-stage-attribution/comparison.md` (C17)
- [x] T052 [US5] Validate US5 by reading `comparison.md` against SC-001 and SC-003 — merge gate

## Phase 9: Polish

- [x] T053 Add the release note with `uv run towncrier create 1180.change.md --content "…"` in `changes/1180.change.md`; verify with `uv run wfctl verify --light`
- [x] T054 Run `uv run wfctl measure` and check this branch's own summary reads no zero where the figure is unknown; verify by reading `measurement.md`
- [x] T055 Validate the whole change with `uv run pytest -q && uv run ruff check wfctl/ tests/ && uv run mypy` — merge gate

## Dependencies

- Phase 2 blocks every story phase.
- US1 (Phase 3) before US2 (Phase 5), since `summarize` calls `attribute`.
- US7 (Phase 4) is independent of US1 and can run beside it.
- US3 (Phase 6) after US2, since it extends the same summary.
- US4 (Phase 7) is independent of US1 - US3, but its edits to `_sources.py` wait on #1159's answer to the contracts comment, as plan.md says.
- US5 (Phase 8) after US1 - US4.

## Parallel examples

- Every test task marked [P] in Phase 3 adds a separate test to one file, so they can be written together and committed as one failing commit.
- T025 (US7) and the Phase 3 tests touch different files and can run together.
- T041 - T046 (US4) can be written together.

## Implementation strategy

US1 with US7 is the first useful slice: the labels change and the checkpoint stops erasing the turn. US2 and US3 then make the summary and report show the basis and position. US4 waits on #1159 for `_sources.py`, then lands the record changes. US5 closes with the comparison.
~~~~
