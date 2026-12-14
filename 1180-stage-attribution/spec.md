# Feature Specification: stage attribution in wfctl measure

**Feature Branch**: `1180-stage-attribution`
**Created**: 2026-12-14
**Status**: Draft
**Input**: Issue #1180, "wfctl measure labels all work after the first review as review or correction", and the design in `design.md`.

## Clarifications

### Session 2026-12-14

- Q: Two coordinator sessions in one window are "concurrent" when? → A: When their call spans overlap in time inside the window, each span running from the session's first call in the window to its last. Sessions that follow one another, such as a restart, aren't concurrent. Basis: US1 scenario 8 requires a restart in a fix loop to keep its label, and the `session-restart` events on 1078 and 1167 show restarts replacing a session rather than running beside it.
- Q: What ends a correction window? → A: The next `review-start`, a sign-off event (`review-sign-off`, `review-first-sign-off`, `review-agent-sign-off`), or a `start` or `resume` for `pre-open` or `complete`, whichever comes first. Basis: a sign-off closes the review loop by `review-round-window`, and pre-open runs only once every group has reviewed, so no finding is still being fixed.
- Q: Does a turn that runs `wfctl measure` stay overhead as a whole? → A: No. Only the call that runs it is overhead (FR-019). Basis: this branch's own checkpoint at 13:34 counted all 81 calls as measuring and reported 0 output tokens, after 38,175 at the previous checkpoint. The batch rules ask for checkpoints, so the turn rule erases deliveries.
- Q: When has a completed run "reported a finding"? → A: When its review reports' severity counts sum to more than zero. A run with no report records gives no finding evidence, so its window is correction only if a `Corrects` commit falls in it. Basis: `_sources.run_records` counts severities per report, and the spec's FR-006 makes missing evidence unattributed rather than a guess.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Stage figures follow the work, not the first review (Priority: P1)

The maintainer runs `wfctl measure` on a branch that was reviewed early and then kept working. Each call after the first review is labelled by what the records show about it, such as a reviewer's report, a review run's window, a run that reported findings, or a fix commit. A call that no record supports reads as unattributed, with the reason. So the review and correction figures no longer take every call after the first review.

**Why this priority**: The maintainer uses these figures to decide which practices to keep, simplify, or remove, and today they overstate review on every branch reviewed early.

**Independent Test**: Build a records file with a review run that reported a finding, coordinator work after it, and a second run. Summarize it, and check each call's activity against the evidence placed around it.

**Acceptance Scenarios**:

1. **Given** a completed review run that reported a finding, **When** the coordinator works until the next run starts, **Then** those calls are correction, inferred.
2. **Given** a completed review run that reported no finding and no fix commit follows, **When** the coordinator keeps working, **Then** those calls are unattributed, with the reason `no-evidence-after-review`.
3. **Given** a coordinator call that makes a commit carrying a `Corrects` trailer, **When** the summary is built, **Then** the call is correction, even after the last review run.
4. **Given** a coordinator call between a run's start and its completion, with no other coordinator session active, **When** the summary is built, **Then** the call is review, inferred.
5. **Given** a subagent linked to a review run's report, **When** it also runs a verification command, **Then** it is review, recorded.
6. **Given** two coordinator sessions with calls inside one review run's window, **When** the summary is built, **Then** both sessions' calls in it are unattributed, with the reason `concurrent-sessions`.
7. **Given** a review run that never completed, **When** a coordinator call falls after its start, **Then** the call is unattributed, with the reason `run-never-completed`.
8. **Given** a session restart in the middle of a fix loop, so a new coordinator session logs `start` for `implement`, **When** the summary is built, **Then** its calls keep the correction window's label.
9. **Given** an explore subagent started inside a correction window, **When** the summary is built, **Then** it takes its coordinator's label as inferred, and outside any window after a review it takes its coordinator's unattributed reason.

---

### User Story 2 - Each stage figure says how it was attributed (Priority: P1)

The maintainer reads `measurement.json` or `measurement.md` and sees, for each stage, how much of it was recorded and how much was inferred, and how much of the branch's usage nobody can attribute, with the reasons.

**Why this priority**: The issue's third acceptance criterion, and the maintainer's direction that unsupported attribution is shown as such.

**Independent Test**: Summarize a mixed records file and check each stage row's basis split, the unattributed reasons, and that the rows add up to the delivery totals.

**Acceptance Scenarios**:

1. **Given** a summary, **When** the maintainer reads `breakdowns.stage`, **Then** each row carries its calls and tokens split into recorded and inferred, and the unattributed row carries its reasons.
2. **Given** a summary, **When** the maintainer reads its `attribution` block, **Then** it gives the recorded, inferred, and unattributed shares by calls and by output tokens.
3. **Given** usage that was only partly collected, **When** the report is rendered, **Then** the usage collection line says partial, apart from the attribution line.
4. **Given** any summary, **When** the activity rows are added up, **Then** they equal the delivery's calls and tokens, and so do the position rows.

---

### User Story 3 - Pipeline position and activity are shown apart (Priority: P2)

The maintainer sees where the branch was in its pipeline when each call happened, separately from what the agent was doing. A correction made while the branch sits at `implement` shows position implementation and activity correction.

**Why this priority**: The agreed direction separates the two dimensions, and keeping them apart is what lets a reviewer assessing a plan show as review during planning.

**Independent Test**: Summarize records with step events and a correction window, and check the `position` breakdown against the step events.

**Acceptance Scenarios**:

1. **Given** step events for `plan` and then `implement`, **When** the summary is built, **Then** each call's position follows the last step event before it.
2. **Given** a plan review pass that found nothing, before any code review, **When** the summary is built, **Then** its reviewer is review, recorded, and its coordinator's calls are planning.
3. **Given** a call before any step event, **When** the summary is built, **Then** its position is unknown and its activity is unattributed, with the reason `no-step-event`.

---

### User Story 4 - The records keep the evidence the rules need, and nothing typed (Priority: P2)

The collector keeps the duration of each verify run and whether each commit carries a `Corrects` trailer. It stops storing the free-text status line in the `end` event's step.

**Why this priority**: Without the trailer, the rules can't see a fix commit. The status line can hold a command, which the records must never hold. The windows tell agents apart by the sessions on the calls, which the records already keep, so events don't need a session of their own.

**Independent Test**: Run the event and commit readers on raw events and a temporary repository, and check the kept fields.

**Acceptance Scenarios**:

1. **Given** a re-collection of an event log that was collected before this change, **When** it's merged into the records file, **Then** each event keeps its record ID and no event is counted twice.
2. **Given** a `verify` event with `seconds`, **When** it's read into a record, **Then** the record keeps `seconds`.
3. **Given** an `end` event whose step is "implement 27/27 done  light pass needed at 2cdae44 — run `wfctl verify --light`", **When** it's read into a record, **Then** the record's step is `implement`.
4. **Given** a commit with a `Corrects` trailer and one that quotes `Corrects:` in its body without a trailer, **When** commits are read, **Then** only the first is marked as correcting.
5. **Given** records collected before this change, **When** they're classified, **Then** nothing fails, and the calls the missing fields would have decided are unattributed.

---

### User Story 5 - The change in figures is documented on real branches (Priority: P3)

The maintainer reads a bounded comparison of three delivered branches under the old and the new rules, with the changed figures, the remaining limits, and the evidence gaps.

**Why this priority**: The issue's last acceptance criterion. It tells the maintainer how far to trust the new figures before relying on them.

**Independent Test**: Run the classification over the 1078, 354, and 1167 records files under both rules versions.

**Acceptance Scenarios**:

1. **Given** the three records files, **When** the comparison is written, **Then** it shows each stage's tokens under both versions, the unattributed share and reasons, and a hand-checked sample of calls around review runs.
2. **Given** a lower review figure under the new rules, **When** the comparison describes it, **Then** it says the change is in attribution, not a saving.

---

### User Story 6 - New implementation after a review reads as implementation (Priority: P3, conditional)

If the maintainer accepts `step-events-carry-task-counts`, `start` and `resume` record how many tasks exist and how many are incomplete. Then a coordinator call after `implement` reopened with an incomplete task, following a completed review, is implementation.

**Why this priority**: The issue's first acceptance criterion depends on it, and the issue requires the maintainer's approval for new evidence. Until then the case stays unattributed.

**Independent Test**: A records file where `implement` reopens with an incomplete task after a completed review, and one where every task is done.

**Acceptance Scenarios**:

1. **Given** the record is accepted and `implement` reopens with an incomplete task after a completed review, **When** the summary is built, **Then** the coordinator calls after it are implementation, inferred.
2. **Given** the same reopening with every task done, **When** the summary is built, **Then** the calls take whatever correction evidence covers them, or `no-evidence-after-review`.

### User Story 7 - A measurement checkpoint doesn't erase the turn it ran in (Priority: P1)

The agent runs `wfctl measure` at checkpoints, as the batch rules ask. Currently, every call in a turn that runs a measurement is counted as measuring overhead and left out of the delivery. In a long turn that ends in a checkpoint, the delivery loses all of that turn's work. On this branch, all 81 calls were counted as measuring, and the report showed 0 output tokens after it had shown 38,175. After this change, only the call that runs the measurement is overhead, and the time counted as measuring is that call's share.

**Why this priority**: A delivery figure of zero is a measured fact presented wrongly, which is the failure the maintainer asked to stop, and every branch that measures at checkpoints has it.

**Independent Test**: A log with one turn holding three calls, the last of which runs `wfctl measure`, and a check that only the last is measuring.

**Acceptance Scenarios**:

1. **Given** a turn whose third call runs `wfctl measure`, **When** the logs are read, **Then** the first two calls are delivery and the third is measuring.
2. **Given** that turn, **When** the summary is built, **Then** the measuring time is the third call's share, and the delivery's agent time holds the rest of the turn.
3. **Given** a call that only reads the measurement script, **When** the logs are read, **Then** it is delivery, as today.

---

### User Story 8 - Planning fixes and agent effort read apart (Priority: P2)

#1039 added two criteria to the issue on 2026-12-14. A fix made after a plan review finding is correction, even though no code review has started. And the report gives cumulative agent effort apart from agent time and waiting time, since subagents run inside a coordinator's turn and often side by side.

**Why this priority**: On the 1039 branch, plan fixes counted as planning, and agent time read 59 minutes while coordinator and subagent time together came to about 104.

**Independent Test**: Replay a plan review pass with findings followed by `plan.md` edits, and a turn with a subagent inside it, and check the labels and the three time figures.

**Acceptance Scenarios**:

1. **Given** a plan review pass at a planning step whose counts sum to more than zero, **When** the coordinator edits `plan.md` after it, **Then** those calls are correction, inferred, until the next pass, a `review-start`, a sign-off, or a step other than the pass's.
2. **Given** a testing review pass at a planning step, which records no finding counts, **When** the coordinator works after it, **Then** those calls are unattributed with `pass-findings-not-recorded`, until the same closers.
3. **Given** a testing review pass at `implement`, as the design passes run on the no-spec route, **When** the coordinator builds the change after it, **Then** those calls take the pipeline position, implementation.
4. **Given** a subagent inside a coordinator's turn, **When** the summary is built, **Then** its time adds to `agent_effort` and not to `agent_time`, and `waiting_time` stays its own figure.
5. **Given** a subagent continued in a later turn, **When** the summary is built, **Then** the idle time between its two legs adds to neither figure.

---

### Edge Cases

- A review run with no start time can't be placed in time, so it opens no window, and its reviewers are still review through their report links.
- A commit whose time matches two sessions' committing calls within one second is matched to neither, and the window rules decide.
- A call that falls in both a correction window and a new run's window takes the earlier rule in the order, the run window.
- A records file with no review runs labels every coordinator call from its position: planning or implementation, or unattributed with `no-activity-evidence` at position review, pre-open, or complete.
- A malformed field, such as a numeric `session`, is dropped, and the call or event still counts.
- A subagent whose coordinator has no call before it takes `no-step-event`.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The summary MUST label every delivery call with an activity (planning, implementation, review, correction, verification, or unattributed) and a basis (recorded, inferred, or unattributed with a reason).
- **FR-002**: The activity MUST come from the first rule that matches, in this order: report link, pass writer, reviewer description, verification command, fix commit, run window, correction window, task counts (only if FR-016 applies), subagent's coordinator, pipeline position.
- **FR-003**: A review starting on the branch MUST NOT set the activity of a call that no rule ties to it.
- **FR-004**: A coordinator call MUST be labelled by a run window or a correction window only when no other coordinator session's call span overlaps its session's span inside that window. Otherwise it MUST be unattributed with `concurrent-sessions`.
- **FR-004a**: A correction window MUST end at the next `review-start`, a sign-off event, or a `start` or `resume` for `pre-open` or `complete`, whichever comes first, and MUST open as correction only when the run's reports sum to at least one finding or a `Corrects` commit falls in it.
- **FR-004b**: A finished plan or testing review pass made at a planning step MUST open a window that ends at the next finished pass, a `review-start`, a sign-off, or a `start` or `resume` for a step other than the pass's. The window MUST be correction when the pass's finding counts sum to more than zero, and MUST make its coordinator calls unattributed with `pass-findings-not-recorded` when the pass records no counts. A pass made at any other step MUST open no window.
- **FR-005**: A non-reviewer subagent MUST take its coordinator's label at the subagent's first call, as inferred, or its coordinator's unattributed reason.
- **FR-006**: Before any review run starts, a coordinator call with no earlier rule, including a pass window under FR-004b, MUST take planning from a planning position, and implementation from `implement` or any other step that isn't a planning step, `review`, `pre-open`, or `complete`, as inferred. At position review, pre-open, or complete it MUST be unattributed with `no-activity-evidence`, since no record names what a coordinator does there before any review runs. After a review run has started, it MUST be unattributed with `no-evidence-after-review`.
- **FR-007**: Every call MUST carry its pipeline position, the step of the last `start` or `resume` event before it, or unknown.
- **FR-008**: `breakdowns.stage` MUST keep its name and its six buckets, and each row MUST carry its calls and output tokens by basis. The unattributed row MUST carry its reasons with calls and output tokens.
- **FR-009**: The summary MUST carry a `breakdowns.position` table and an `attribution` block with the recorded, inferred, and unattributed shares by calls and by output tokens.
- **FR-010**: The activity rows and the position rows MUST each add up to the delivery's calls and tokens.
- **FR-011**: The summary's `rules` MUST be `classify 3`.
- **FR-012**: `measurement.md` MUST show the basis columns, the attribution coverage, the unattributed reasons, the position table, and the usage collection line apart from the attribution. The compact lines MUST show the attributed share of output tokens.
- **FR-013**: Event records MUST keep a verify event's `seconds`, and an event's record ID MUST stay the one the collector gave it before this change.
- **FR-014**: An event record's `step` MUST keep only a step name, and MUST drop the field when the raw value starts with no step name.
- **FR-015**: Commit records MUST say whether git parses a `Corrects` trailer on the commit.
- **FR-016**: If `step-events-carry-task-counts` is accepted, `start` and `resume` MUST record the task count and the incomplete-task count, and the task-count rule MUST label coordinator calls after `implement` reopened with an incomplete task, following a completed review, as implementation.
- **FR-017**: Classifying the same records file twice MUST give the same labels and the same summary digest, and classification MUST NOT change any record.
- **FR-018**: The report MUST keep counting failed verify runs as not passed, apart from the verification activity, which counts attempts.
- **FR-019**: Only a call that runs a measurement MUST count as measuring overhead. Other calls in the same turn MUST count as delivery, and `measuring_time` MUST be the sum of the measuring calls' shares.
- **FR-020**: The summary MUST carry `agent_effort`, the delivery's coordinator turn shares plus its subagent call shares, apart from `agent_time` and `waiting_time`. A subagent's first call, and its first call after a prompt in its session, MUST take no share, so effort is a lower bound and never counts the idle time between a continued subagent's legs.

### Key Entities

- **Label**: one call's position, activity, basis, and reason.
- **Review window**: a review run's span from its start to its completion, with the coordinator sessions active in it. A run that never completed ends at the next run start in its group, a sign-off, or a `start` or `resume`.
- **Correction window**: the span after a completed run up to the next `review-start`, a sign-off, or a `start` or `resume` for `pre-open` or `complete` (FR-004a), with whether the run reported a finding and whether a fix commit falls in it. A plan or testing review pass at a planning step opens one too, under FR-004b.
- **Attribution block**: the recorded, inferred, and unattributed shares, and the reasons.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: On the 1167 branch, the 382,442 output tokens of coordinator work with no write, commit, or verification after the first review are no longer all review. Each is review, correction, or unattributed according to its window.
- **SC-002**: Every stage figure in `measurement.json` names its basis, and the unattributed share is shown by calls and by output tokens.
- **SC-003**: The activity rows and the position rows each reconcile exactly with the delivery totals on all three branches.
- **SC-004**: Rebuilding a summary from its records file gives the same digest twice.
- **SC-005**: No measurement record holds a command after collection, including from an `end` event.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with the new cases in `tests/test_measure_summary.py`, a new `tests/test_measure_activity.py`, and the reader cases in `tests/test_measure_records.py` or `tests/test_measure_collect.py`.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `.github/scripts/check_imports.py`, through `wfctl verify`, for the new module.
- `wfctl measure` on this branch, and the comparison over the three branches' records files.

## Assumptions

- Pre-specify design context loaded from specs/1180-stage-attribution/design.md.
- Coordinator sessions on one branch rarely overlap in time.
- A commit's time to the second falls between the committing call and the first sign its session moved on: its next call, the next step event, or for its last call the next coordinator call of any session.
- Fix commits made under `resolving-engineering-findings` carry a `Corrects` trailer.
- #1159 confirms the shared lines named in the contracts comment before implementation edits them.
