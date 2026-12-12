# Feature Specification: Skip an unchanged plan review

**Feature Branch**: `1065-skip-unchanged-review`  
**Created**: 2026-12-09  
**Status**: Draft  
**Input**: User description: "#1065 item 1 plus item 2. /plan-review on a done pass with unchanged inputs starts no review round, whatever its arguments say; the input check runs on the N-BLOCKER rows and the done row, never the scan row. Decision table rows 1-7 in design.md are the requirements."

## Clarifications

### Session 2026-12-09

- Q: What counts as a request in the arguments to review again? → A: Arguments that ask for the plan to be reviewed again, read for their intent. An argument that asks for something else, such as a focus for the review, isn't one. This answer no longer applies, since the next answer removes the request.
- Q: Who may ask for a review again when nothing changed? → A: Nobody, for now. The user decided to leave a forced review out of this change, since they don't need one now. On a `done` pass with nothing changed, the command doesn't review, whatever its arguments say.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A replayed plan review with nothing changed costs nothing (Priority: P1)

A session restarts after its context fills, reads its handoff, and runs `/plan-review` again on a plan whose review already passed. Nothing the review read has changed since. Currently, the run starts a full review round, including a fresh testing reviewer, and under auto-approve it uses one of the plan review cap's three rounds. With this change, the run sees that nothing changed, says so in one line, writes nothing, and hands back to the pipeline.

**Why this priority**: This is #1065 item 1, the finding that wastes a round. The command can't tell a replay from a person typing it, so the fix has to hold for both.

**Independent Test**: Replay `/plan-review` on a feature whose plan review reads `done` with nothing changed, and check that the review report and the scan file are byte for byte the same afterwards.

**Acceptance Scenarios**:

1. **Given** a plan review pass that reads `done` and every input the last review read is unchanged, **When** `/plan-review` runs with no arguments, **Then** no reviewer starts, the report, the plan copy, the scan file and the test plan's `Assessment` section are unchanged, and the run says nothing changed since the last review and hands back.
2. **Given** a pass that reads `done` because a person signed off a plan edited after the review, and every other input is unchanged, **When** `/plan-review` runs with no arguments, **Then** the outcome is the same as scenario 1.
3. **Given** a plan review pass that reads `done` and every input the last review read is unchanged, **When** `/plan-review` runs with arguments, including arguments that ask for a review again, **Then** the outcome is the same as scenario 1.

---

### User Story 2 - Recording a missing scan section never starts a review (Priority: P1)

A review ran and left its report, but the scan file is missing its section. The command writes the section from the report. Currently, the command's text says to run the input check on "the first two rows" of the mode table, and read literally that includes the scan row, where a changed input turns a scan file write into a review round. With this change, the input check names the rows it means, and the scan row is not one of them.

**Why this priority**: This is #1065 item 2. #1065 asks to show that recording a scan starts no review, and the same sentence has to change for story 1.

**Independent Test**: On a feature whose last scan section is missing and whose `spec.md` changed after the review, run `/plan-review` and check that it writes the scan section and starts no reviewer.

**Acceptance Scenarios**:

1. **Given** a pass whose annotation is `no scan file`, `scan file has no verdict`, or `scan file has no coverage rows`, and an input that changed since the review, **When** `/plan-review` runs, **Then** it writes the scan section from the last report and starts no reviewer.

---

### User Story 3 - A real reason to review still reviews (Priority: P2)

The change only removes the review when there is nothing new to review. If an input changed or the testing review is still owed, the run reviews as it does today.

**Why this priority**: Without this, the fix would let a changed spec through unreviewed, which `plan-edit-requires-new-review.md` forbids.

**Independent Test**: On a `done` pass, edit `spec.md` and run `/plan-review`, and check that it reviews.

**Acceptance Scenarios**:

1. **Given** a `done` pass and an input whose identity differs from the last review's record, **When** `/plan-review` runs, **Then** it reviews.
2. **Given** a `done` pass whose test plan changed above its `Assessment` section since the testing review read it, **When** `/plan-review` runs, **Then** it reviews.
3. **Given** a `done` pass with no `testing-review.md`, or whose last `Testing adequacy` row is deferred because no reviewer could start, **When** `/plan-review` runs, **Then** it reviews.
4. **Given** a pass with BLOCKER findings open, **When** `/plan-review` runs, **Then** it revises or reviews exactly as it does today.

### Edge Cases

- An input that was recorded as `absent` and now exists counts as changed, as it does today.
- An input recorded with an identity and now gone counts as changed.
- A malformed identity cell counts as changed, so a misread report errs toward a review.
- On the `done` row, a report with no `## Reviewed inputs` table, or a table with no row left to check, counts as changed, so the run reviews. A sign-off can leave a `done` pass over a report like that, and with nothing compared there's no evidence the inputs are unchanged.
- The `stale`, `no review recorded`, `pending`, and other `in_progress` readings always review, and this change leaves them alone.
- A handoff, a session summary, or `next-step.md` that quotes `/plan-review` with arguments leads to no run on a `done` pass with nothing changed, the same as a bare replay.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The command MUST run the input check on the `N BLOCKER findings open` rows and on the `done` row, and MUST NOT run it on the scan row.
- **FR-002**: On the scan row, the command MUST write the scan section from the last report and start no reviewer, whatever the input check would find.
- **FR-003**: On a `done` pass where every checked input matches, the test plan's planned part matches the testing review's record, and no testing review is owed, the command MUST NOT start a reviewer, whatever the invocation's arguments say. It MUST NOT write the report, the plan copy, the scan file, or the test plan's `Assessment` section. It MUST say in one line that nothing changed since the last review, and hand back to the pipeline.
- **FR-004**: On a `done` pass where any checked input doesn't match or the test plan's planned part changed, the command MUST review.
- **FR-005**: On a `done` pass where `testing-review.md` is missing, or the last `Testing adequacy` row is deferred because no reviewer could start, the command MUST review.
- **FR-006**: The command's text MUST say that the invocation's arguments don't start a review on a `done` pass with nothing changed, including arguments that ask for one.
- **FR-007**: The input check MUST skip `plan.md` on the `done` row for the reason that applies there: the pass reads `done` only when `plan.md` matches the review or a sign-off.
- **FR-008**: The text under the mode table MUST NOT say that a `done` pass always reviews, and MUST give the reason for FR-003.
- **FR-009**: The revise and review outcomes for a pass with BLOCKER findings open MUST stay as they are today.
- **FR-010**: On the `done` row, the input check MUST count a report with no `## Reviewed inputs` table, or with no row left to check, as changed. The command's text MUST NOT say that a misfiring check only ever chooses review, since on the `done` row a false match skips one.

## Key Entities _(include if feature involves data)_

- **Mode table**: the table in section 1 of the `/plan-review` command that chooses scan, revise, or review from the plan review pass's state and annotation.
- **Input check**: the comparison in section 1 between each input the last review recorded and the file now, plus the test plan's planned part against the testing review's record.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Replaying `/plan-review` on a `done` pass with nothing changed, with or without arguments, starts 0 reviewers and changes 0 of the review's files.
- **SC-002**: Running `/plan-review` on a pass whose scan section is missing starts 0 reviewers, with or without a changed input.
- **SC-003**: Each of the two reasons to review a `done` pass (a changed input, an owed testing review) starts a review in 2 of 2 runs.
- **SC-004**: Every outcome for a pass with BLOCKER findings open is unchanged, shown by the existing tests passing unmodified.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, with new tests in `tests/test_plan_review_skill.py` that read the mode table, the input check, and the text under the table, each committed failing before the command changes.
- `uv run wfctl install-skills`, then four walkthroughs on a copy of a spec folder: a replay with nothing changed, a replay after `spec.md` or the test plan changed, a replay with the scan section missing, and a replay with the testing review owed or deferred for another reason (test plan C7 to C9 and C17).
- `uv run wfctl doctor` and `wfctl verify`.

## Assumptions

- Pre-specify design context loaded from specs/1065-skip-unchanged-review/design.md.
- A restart may replay `/plan-review` with or without arguments, and the outcome is the same either way.
- The user decided on 2026-12-09 to leave out a way to force a review when nothing changed. Allowing one means deciding who may ask for it, and nothing in #1065 needs one now. The test plan records the answer to E1.
- The plan review cap is three rounds under auto-approve (`REVIEW_CAP` in `wfctl/_plan_review.py`). #1065 item 1 says four, which is the code review cap.

## Out of Scope

- #1065 items 3, 4, and 5, which follow in their own branches as #1065 sets out.
- Any change to wfctl's code, including an annotation on `done` saying the inputs are unchanged.
