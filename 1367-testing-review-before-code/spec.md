# Feature Specification: Implementation waits for a testing review

**Feature Branch**: `1367-testing-review-before-code`  
**Created**: 2026-12-28  
**Status**: Draft  
**Input**: `design.md` in this folder, and issue #1367

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An unattended run can't skip the testing review (Priority: P1)

A maintainer skips the plan review for a change and leaves an agent to finish it. The agent reaches the implement step with a test plan nobody reviewed. wfctl holds the step, says why, and gives the testing review as the next command. The agent never gets `/speckit.implement` as its next command until the review is recorded.

**Why this priority**: The agent follows the next command wfctl gives it. Today that command starts the code, so the review is skipped with nobody asked.

**Independent Test**: On a branch with the exception and an incomplete task, read the status payload with a missing, an outdated, and a current testing review.

**Acceptance Scenarios**:

1. **Given** an exception for the plan review and no testing review, **When** the implement step is current, **Then** wfctl holds it with a reason and gives `/testing-review` as the next command.
2. **Given** the exception and a test plan that changed after its testing review, **When** the implement step is current, **Then** wfctl holds it, says the plan changed, and gives `/testing-review`.
3. **Given** the exception and a testing review of the current test plan with no BLOCKER open, **When** the implement step is current, **Then** wfctl gives `/speckit.implement`.
4. **Given** the exception and no test plan, **When** the implement step is current, **Then** wfctl holds it and gives `/test-planning`.
5. **Given** auto-approve is on and wfctl holds the step for a reason in scenario 1, 2, or 4, **When** the agent ends its turn, **Then** the auto-continue hook sends it to the command that clears the hold.
6. **Given** the exception and a current testing review that left a BLOCKER open, **When** the implement step is current, **Then** wfctl holds it for a person, names the BLOCKER, and doesn't give `/speckit.implement`.

---

### User Story 2 - The testing review runs on its own (Priority: P1)

An agent runs `/testing-review` on a branch where the plan review doesn't apply. A reviewer in a fresh context reads the test plan and records its review. Implementation can then start, and nobody has to run the plan review.

**Why this priority**: Without it, the first story refuses the agent with no way forward.

**Independent Test**: On a branch with the exception, run `/testing-review`, then read the readiness list and the next command.

**Acceptance Scenarios**:

1. **Given** the exception and an unreviewed test plan, **When** the agent runs `/testing-review`, **Then** the reviewer writes the same report and `Assessment` section that `/plan-review` has it write.
2. **Given** that review is recorded, **When** the user runs `wfctl status --json`, **Then** the `testing review` entry reads `current`.
3. **Given** the exception and a review that left a BLOCKER open, **When** the review ends, **Then** the agent stops before code and asks the person who decides it right away, without fixing the plan first.
4. **Given** the person has answered and the reviewer has closed every BLOCKER, **When** the agent reads the status, **Then** the hold is gone and implementation starts, whether or not the answer changed the plan.
5. **Given** a reply that decides nothing, **When** the agent reads it, **Then** the BLOCKER stays open and the hold stands.

---

### User Story 3 - The instructions match what wfctl reports (Priority: P2)

An agent that starts `/speckit.implement` directly reads the same rule there. The command stops on an unreviewed test plan whether or not the plan review has an exception, and names the review to run.

**Why this priority**: The hold already covers an agent that follows the next command. This covers one that types the command itself.

**Independent Test**: Read the `Assessment` check in the implement command, and run it on a branch with the exception.

**Acceptance Scenarios**:

1. **Given** the exception and a pending `Assessment`, **When** the agent runs `/speckit.implement`, **Then** it stops before the first task and names `/testing-review`.
2. **Given** no exception and a pending `Assessment`, **When** the agent runs `/speckit.implement`, **Then** it stops and names `/plan-review`, as it does today.

### Edge Cases

- If `Assessment` holds more than one `Reviewed` line, the last one counts, as the readiness list reads it today.
- If a plan has only the older `Reviewed: plan.md` line, it counts as having no testing review.
- If the test plan is refined partway through implementation while a task is incomplete, the hold comes back.
- If every task is already complete, wfctl doesn't hold the step, so finished work isn't reopened.
- If the host blocked an action and `wfctl report-block` holds the step, that hold routes as it does today.
- If an agent runs `/testing-review` with no exception recorded, the review runs and the plan review stays required.
- If a session restarts while a BLOCKER is open, the hold stands. The new session may ask a question the person already answered, which the maintainer accepts.
- If `testing-review.md` is missing or wfctl can't read its findings, wfctl can't tell whether a BLOCKER is open, so it gives `/testing-review` again.
- If only MAJOR or MINOR findings are open, wfctl doesn't hold the step.
- If no reviewer can start, the plan stays unreviewed and the agent asks for a new session. #1065 covers this case.

## Clarifications

### Session 2026-12-28

- Q: If the testing review leaves a BLOCKER open, does wfctl hold the implement step? → A: Yes. wfctl reads the open BLOCKERs from `testing-review.md` and holds the step until none is open (maintainer, in this session). The first answer was no, and it left the stop to the agent.
- Q: What does `/testing-review` do when the plan review has no exception? → A: It runs the review, and the plan review stays required.
- Q: May this branch correct the implement row in the test plan contract, although `986-test-helper-blind-spot` owns the `test-planning` skill? → A: Yes, that one row (maintainer, in this session).
- Q: When the plan review was skipped and a testing review run on its own finds a BLOCKER, does the agent try one fix first? → A: No. It stops and escalates immediately, and implementation can't begin while the BLOCKER is unresolved (maintainer, in this session).
- Q: What happens when the person's answer leaves the plan unchanged, such as deferring the BLOCKER to another issue? → A: The reviewer assesses the plan again and closes the BLOCKER, so the run goes on without letting an unresolved BLOCKER through (maintainer, in this session).
- Q: Does this change add its own steps for answering, deferring, or closing a finding? → A: No. The rule decides only whether implementation may start. The existing workflows settle findings and record decisions, and a repeated question after a session is interrupted is acceptable (maintainer, in this session).

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: If the plan review has an exception, a task is incomplete, and no testing review names the current planned part, wfctl MUST hold the implement step.
- **FR-002**: The hold MUST show a reason that tells a missing review from an outdated one, and MUST say that an exception for the plan review doesn't cover the testing review when the review is missing.
- **FR-003**: While the hold stands, wfctl MUST give `/testing-review` as the next command, or `/test-planning` if there is no test plan.
- **FR-004**: The hold MUST keep the run automatic when a missing plan or a missing, outdated, or unreadable review caused it, since the agent can clear that without a person.
- **FR-005**: `wfctl status`, `wfctl next`, `wfctl resume`, and the auto-continue hook MUST name the same command.
- **FR-006**: The hold MUST stand whenever the `testing review` entry in `wfctl status --json` isn't `current`. While the entry reads `current`, the hold MUST stand only for an open BLOCKER or a report wfctl can't read.
- **FR-007**: Agents MUST be able to run the testing review by name (using `/testing-review`) without running the plan review.
- **FR-008**: `/testing-review` MUST run the skill's existing pre-code mode and write the same two results as `/plan-review` does.
- **FR-009**: If the plan review has an exception, a task is incomplete, and the current testing review left a BLOCKER open, wfctl MUST hold the implement step for a person and name each open BLOCKER. The agent MUST ask the person who decides it right away, without refining the plan first.
- **FR-015**: The hold MUST lift once the testing reviewer has closed every BLOCKER, whether or not an answer changed the plan. This change MUST reuse the existing workflow for answering, recording, and closing a finding, and MUST NOT add another.
- **FR-010**: `speckit.implement.md` MUST stop on an unreviewed test plan with or without the exception. It MUST name `/testing-review` when the exception exists and `/plan-review` when it doesn't. With the exception, it MUST also stop on an open BLOCKER.
- **FR-011**: Routing MUST stay the same for a branch with no exception, a signed-off plan review, a change with no spec, finished tasks, and a step the host blocked.
- **FR-012**: wfctl MUST offer no exception or waiver for the testing review.
- **FR-014**: The implement row in `test-planning/references/plan-contract.md` MUST say the stop applies with or without the exception, and name the same commands as FR-010. No other line of that skill changes.
- **FR-013**: The `pre-code-testing-review` record MUST describe the check and the standalone review, with an `amended` line in its `Log`.

## Key Entities _(include if feature involves data)_

- **Plan review exception**: the file `exceptions/plan.plan-review.md` in the spec folder, which says why the plan review doesn't apply.
- **Planned part**: the text of `test-plan.md` above its `Assessment` section. Its identity changes when the plan is refined.
- **`Reviewed` line**: the last line of `Assessment`, naming the planned part the testing reviewer read.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: With the exception and an incomplete task, wfctl gives the implement command in 0 of the 4 cases where the test plan is missing, unreviewed, changed since its review, or reviewed with a BLOCKER open.
- **SC-002**: One run of `/testing-review` that leaves no BLOCKER open is enough for implementation to start.
- **SC-003**: The hold and the readiness list follow FR-006 in every tested combination of exception and review state.
- **SC-004**: Every routing test that passes today still passes, apart from the ones that state the old rule.

## Validation Strategy _(mandatory)_

1. Tests cross the exception with a missing, outdated, and current testing review, and with an open BLOCKER, and read the reason, the next command, the automatic flag, and whether a person is needed.
2. Tests check that `status`, `next`, `resume`, and the auto-continue hook name the same command.
3. Tests check that each case in FR-011 routes as it did before.
4. A walkthrough on an installed tree records the exception, runs `/testing-review`, and shows implementation starting afterwards.
5. `wfctl arch check` passes on the amended record.
6. `uv run pytest`, `uv run ruff check`, `uv run mypy`, and `uv run wfctl doctor` pass.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- The maintainer accepts the record amendment before the PR opens.
- The test plan contract in the `test-planning` skill says a recorded skip lifts the implement stop. That line becomes wrong with this change. `986-test-helper-blind-spot` owns the file, and the maintainer allowed this branch to correct that one row.