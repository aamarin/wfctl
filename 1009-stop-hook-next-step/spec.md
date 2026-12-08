# Feature Specification: A Stop hook keeps an autonomous run moving

**Feature Branch**: `1009-stop-hook-next-step`  
**Created**: 2026-12-08  
**Status**: Draft  
**Input**: `design.md` from brainstorm, and issue #1009: "Block an unattended run's stop unless a review, planning, or human blocker holds it"

## Clarifications

### Session 2026-12-08

- Q: Under auto-approve, does an open question or a proposed record the agent can't accept stop the run? → A: Both stop the run, as issue #1009 says. An open question is one the agent can't answer from the repository, such as a clarify question left `Outstanding`. A question the agent answers from the repository doesn't stop it. A record the agent can't accept stops the run while the record is still proposed, so the run never reaches pre-open with it. `pre-open-is-pipeline-step.md` is unchanged, and its rule that moves a result needing a person into the PR body still covers results such as an import approval.
- Q: Does a first review group (`"when": "first"`) that can't run stop the run and report a person's approval? → A: No, it's out of scope for this change. A first group that can't run is a special case, usually caused by the group's own rate limit, and it's tracked in #1049.
- Q: Does a plain "continue" typed by the user hand the turn back to the pipeline? → A: No. Only a slash command does, and `/speckit.orchestrate` counts as one, since it picks a run up where it stopped. A plain word is a text match that can misread messages such as "don't continue yet". The skill's rename to `/wfctl-continue` is left to #597.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An unattended run keeps going between steps (Priority: P1)

A user turns auto-approve on and leaves the agent to work through the pipeline. When a step finishes and nothing needs a person, the agent starts the next step. If the agent tries to end its turn anyway, wfctl sends it back with the command to run next. The user comes back to finished work, or to a stop that names what they need to do.

**Why this priority**: This is the defect in #1009. Today the run sits idle until the user asks "did you pause?", so an unattended run depends on the agent remembering to continue.

**Independent Test**: With auto-approve on and a branch whose next step is automatic, end the agent's turn without running that step. The stop is blocked, and the agent receives the next command.

**Acceptance Scenarios**:

1. **Given** auto-approve is on, the pipeline names a next command, and nothing needs a person, **When** the agent tries to end its turn, **Then** the stop is blocked and the agent is told to run that command.
2. **Given** auto-approve is off, **When** the agent ends its turn, **Then** the stop goes through, and wfctl does no pipeline read for it.
3. **Given** the story is complete, **When** the agent ends its turn, **Then** the stop goes through.
4. **Given** wfctl can't read the pipeline state, **When** the agent ends its turn, **Then** the stop goes through, so a failure in the check never traps the agent in a loop.

---

### User Story 2 - The run stops where a person is needed, and says why (Priority: P1)

When a step is held until a person approves something, such as a review sign-off past the round cap, the agent stops and the stop names what the person has to do. The pipeline status carries the same answer, so the supervisory screen and the Stop hook agree.

**Why this priority**: Without it, blocking every stop would trap the agent at a sign-off it can't give, wasting turns until a cap lets it go, and the final message would name the wrong reason.

**Independent Test**: Put a branch's review past its round cap with the agent's own sign-off refused. Status reports that a person's approval is needed and names the sign-off command, and the agent's stop goes through.

**Acceptance Scenarios**:

1. **Given** a review group is past its round cap and the agent's own sign-off is refused, **When** status is read, **Then** it reports that a person's approval is needed and names the command that gives it.
2. **Given** a hold the agent can clear by itself, such as brainstorm waiting on a record, **When** status is read, **Then** it doesn't report that a person's approval is needed.
3. **Given** a step is both blocked by the host and waiting on a person's approval, **When** status is read, **Then** it reports the block first, and it reports the approval again once the block clears.
4. **Given** status reports any reason a person is needed, **When** the agent ends its turn, **Then** the stop goes through and the reason is named.
5. **Given** auto-approve is on and the branch adds or edits a proposed record the agent can't accept, such as one with a threat model or one that was on the trunk, **When** status is read, **Then** it reports that a person's approval is needed and names the accept command at whatever step is current, so the run stops before pre-open.
6. **Given** auto-approve is on and clarify left a question `Outstanding` because the repository can't answer it, **When** status is read, **Then** it reports that a person is needed and names the question's step.

---

### User Story 3 - The user can talk to the agent mid-run (Priority: P2)

While a run is going, the user can type a question or an ordinary message. The agent answers and stops, and the hook doesn't drag it back into the next step. A turn the user starts with a pipeline command, such as `/speckit.plan`, `/start-session`, or `/speckit.orchestrate` to pick a run back up, belongs to the pipeline and keeps moving.

**Why this priority**: The user loses the ability to pause a run by talking to it if every turn is pushed on. It's P2 because the run works without it, only less politely.

**Independent Test**: With auto-approve on and a next command pending, send the agent a question. After it answers, its stop goes through. Then send a pipeline command, and the agent's stop after it is blocked.

**Acceptance Scenarios**:

1. **Given** the user's latest message in this session isn't a pipeline command, **When** the agent ends its turn, **Then** the stop goes through.
2. **Given** the user's latest message in this session is a pipeline command, **When** the agent ends its turn and nothing else lets it stop, **Then** the stop is blocked.
3. **Given** no message has been recorded for this session, **When** the agent ends its turn, **Then** the stop goes through.
4. **Given** two sessions on one branch, **When** one session's user sends a pipeline command, **Then** the other session's stops aren't affected.

---

### User Story 4 - A stuck agent isn't sent back forever (Priority: P2)

If the agent is sent back 3 times in a row and the pipeline hasn't moved, the next stop goes through, and the message says the pipeline didn't move. Any change in the pipeline starts the count again.

**Why this priority**: An agent that can't make progress would otherwise loop until the host's own limit cuts in, with no message saying why.

**Independent Test**: Block 3 stops with the pipeline unchanged, and check the next stop goes through with the "didn't move" message. Repeat with a pipeline change after the second, and check the count restarts.

**Acceptance Scenarios**:

1. **Given** the agent has been sent back 3 times with no change in the pipeline, **When** it tries to stop again, **Then** the stop goes through and says the pipeline didn't move.
2. **Given** the pipeline changed since the last send, **When** the agent tries to stop, **Then** the count starts again from that send.
3. **Given** the conversation was compacted partway through a run, **When** the agent tries to stop, **Then** the count still holds, since wfctl keeps it outside the conversation. A cleared conversation starts a new session, and its count starts at 0.

---

### User Story 5 - Finished steps start the next one by themselves (Priority: P3)

When a step finishes under auto-approve and the next command is automatic, the orchestrate skill tells the agent to start that command in the same turn, rather than printing it and ending. The Stop hook then fires only when the agent drifts.

**Why this priority**: The hook already keeps the run moving. The skill change makes it rarer for the hook to have to, and it's the only fix the layers without hooks get.

**Independent Test**: On an installed tree with auto-approve on, finish a step and see the agent start the next one without the hook firing.

**Acceptance Scenarios**:

1. **Given** auto-approve is on and the next command is automatic, **When** a step finishes, **Then** the installed orchestrate skill tells the agent to run that command in the same turn.

---

### Edge Cases

- The agent's context is past the session restart threshold. The auto-continue check lets the stop through, so only the restart hook acts.
- Subagents the agent launched are still running. The stop goes through, since their results start the next turn.
- The input the host passes to the hook is empty, not valid, or has a field of the wrong type. The hook lets the stop through and exits cleanly.
- A repository's configuration tries to turn off the stop for a person's approval. `wfctl.json` has no setting that turns off either stop, so there is nothing to report until one exists (`autonomous-run-stop-condition.md`).
- The agent host is one other than Claude Code. It gets the skill change and no hook.
- `install-skills` runs twice, or over a tree installed by an older wfctl that has only the restart hook. The tree ends with one entry for each hook.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: When the agent tries to end its turn in a Claude Code session, wfctl MUST decide whether the stop goes through, and MUST block a stop that no allowed reason covers, naming the next command to run.
- **FR-002**: wfctl MUST let the stop through when auto-approve is off, without reading the pipeline state.
- **FR-003**: wfctl MUST let the stop through when the story is complete.
- **FR-004**: wfctl MUST let the stop through when the pipeline status reports a reason a person is needed, and MUST name that reason.
- **FR-005**: wfctl MUST let the stop through when the latest message the user sent in this session isn't a pipeline command, or when none is recorded.
- **FR-006**: wfctl MUST record, for each message the user sends, whether it is a pipeline command and which session sent it. A message is a pipeline command when its first word is a command the pipeline names, for a step or a pass, `/start-session`, or `/speckit.orchestrate`. A plain word such as "continue" is not a pipeline command.
- **FR-007**: wfctl MUST let the stop through when the agent's context is past the session restart threshold.
- **FR-008**: wfctl MUST let the stop through while subagents the agent launched are still running.
- **FR-009**: wfctl MUST let the stop through after 3 sends in a row in one session with no change in the pipeline, and MUST say the pipeline didn't move. A change in the pipeline MUST restart the count. The pipeline changes when the current step, the next command, the state of any step or sub-step, or any step's progress number (FR-023) changes. A change in a step's reason text alone doesn't count. For example, each failed verify names its commit in the reason, so a run that commits a fix and fails again 3 times with no new task done still stops. A run that finishes tasks, review runs, or plan reviews keeps going, even though its step stays in progress.
- **FR-010**: wfctl MUST keep the count of sends in its event log, per session.
- **FR-011**: If wfctl can't read the pipeline state, can't read the host's input, or fails while deciding, it MUST let the stop through and exit without an error. If auto-approve is on, it MUST also print a message saying which of the three happened, so a person can tell that stop from one the stop list allowed. If it can't find the repository to check auto-approve, it prints nothing.
- **FR-012**: The pipeline status MUST report a fourth kind of reason a person is needed, for a step held until a person approves something, and MUST name the command the person runs.
- **FR-013**: A review group past its round cap whose sign-off the agent can't give, including a cap of 0, MUST report that a person's approval is needed.
- **FR-014**: A hold the agent can clear by itself MUST NOT report that a person's approval is needed.
- **FR-021**: Under auto-approve, a proposed record the branch adds or edits that the agent can't accept MUST report that a person's approval is needed, naming the accept command, at every step for as long as the record stays proposed. This includes every record the branch edits, since it was on the trunk and `wfctl arch agent-accept` refuses it. The run stops when the record is written, and the worktree guard's refusal to open a PR while a branch record is proposed stays the backstop.
- **FR-022**: Under auto-approve, a clarify question left `Outstanding` because the repository can't answer it MUST report that a person is needed. A question the agent answers from the repository MUST NOT stop the run.
- **FR-015**: The new kind MUST rank after a host block and before a check done by hand, and the approval MUST come back once the block clears. Meanwhile, a record's MUST stay readable in the `architecture accepted` fact, and a clarify question's in the clarify scan file. A review's sign-off is readable again once the block clears, since a block on the review step replaces that step's reason and remedy.
- **FR-016**: The status output's version MUST go up with the new kind.
- **FR-023**: Each step in the status output MUST carry a progress number as its own field, so FR-009 reads a number instead of the display text. Three steps stay in progress over many turns, and each one sets the number. `implement` counts the done tasks in `tasks.md`. `review` counts the review runs finished on the branch. `plan` counts the plan reviews finished in its scan file. Every other step carries null.
- **FR-017**: A person's approval MUST stop an autonomous run, and a repository MUST NOT be able to change that.
- **FR-018**: The version bump in FR-016 MUST be the signal that a new kind can appear, in `STATUS_PAYLOAD_VERSION` and `wfctl/contracts/status-payload.json` alike, so the supervisory screen, which reads `attention` from outside wfctl, knows to handle it. The contract file lists key paths and types, not values, so it doesn't list the kind.
- **FR-019**: `install-skills --agent claude` MUST install the Stop check as its own managed entry beside the restart hook, and `wfctl doctor` MUST report it when it's missing. Other layers MUST get no hook.
- **FR-020**: The orchestrate skill MUST tell the agent to start an automatic next command in the same turn under auto-approve.

## Key Entities _(include if feature involves data)_

- **Prompt event**: one entry in the branch's event log for each message the user sends, holding the session and whether the message was a pipeline command.
- **Auto-continue event**: one entry for each stop wfctl blocks, holding the session and a digest of the pipeline position at that moment.
- **Approval attention**: the fourth kind of reason a person is needed in the pipeline status, naming the step and the command a person runs.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An unattended run with no step that needs a person goes from brainstorm to story complete with no message from the user.
- **SC-002**: When a step needs a person's approval, the run stops within one turn and names the command the person runs, with no wasted sends.
- **SC-003**: A user's question mid-run gets an answer and a stop, with no send from wfctl.
- **SC-004**: An agent that can't make progress stops after at most 3 sends, with a message saying the pipeline didn't move.
- **SC-005**: With auto-approve off, a session sees no change in how its turns end, and each check takes under 1 second.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass, and `wfctl verify` records the result.
- Unit tests cover each reason the stop goes through, the blocked stop, the cap, and every failure path, with a failing test committed before each behavior's code.
- Tests over `wfctl status --json` cover the new kind, its rank, and the payload snapshot with the new version.
- Install tests cover the Claude layer's new entry, a repeated install, and the other layers getting no hook.
- `uv run wfctl install-skills --agent claude`, then a walkthrough on the installed tree with auto-approve on, shows the skill starting the next step and the hook sending back an agent that stops early.

## Assumptions

- Pre-specify design context loaded from `design.md` in the spec folder.
- The host passes the text of each message the user sends to wfctl's prompt hook. This is checked before implement.
- Reading the pipeline status takes under 1 second on a branch with a full spec folder. This is checked before implement.
- A first review group that can't run and needs the user's sign-off is out of scope for the new kind, as clarify decided. Issue #1009 lists it as a stop, so the case is tracked in #1049.
