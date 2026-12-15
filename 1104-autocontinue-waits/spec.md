# Feature Specification: An unanswered question stops an unattended run

**Feature Branch**: `1104-autocontinue-waits`  
**Created**: 2026-12-15  
**Status**: Draft  
**Input**: Issue #1104 and `design.md`

An unattended run is an agent working under auto-approve, where wfctl sends it
to the next step whenever it stops. Currently, wfctl also sends it on when it
stopped to ask the user something. This feature makes the run wait for the
user's reply.

A **question** is a message from the agent that contains a question mark
outside code and links. A **reply** is an ordinary message or a pipeline command
the user types. `/start-session`, `/end-session`, and a subagent's report aren't
replies.

## Clarifications

### Session 2026-12-15

- Q: After the user replies with an ordinary message, does wfctl go back to sending the agent on by itself? → A: No. The agent acts on the reply in that turn, and wfctl sends it on again once the user types a pipeline command, as it does today.
- Q: Which stops record a question? → A: Every stop under auto-approve, including in a turn the user started, while subagents are running, and when the context is past the restart threshold.
- Q: When a message has several questions, which one is shown? → A: The last one.
- Q: Does a recorded pending decision hold the run without the question mark check? → A: Yes. The agent records it with `wfctl ask`. The maintainer asked for this before the third review round, and it replaces the earlier rule against a new command.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The run waits for an answer (Priority: P1)

The agent asks the user whether to push a branch and ends its turn. The run
stops there. The user reads the question once and replies when ready, and the
agent acts on the reply. As today, wfctl sends the agent on by itself again once
the user types a pipeline command.

**Why this priority**: In two recorded sessions, wfctl sent the agent past its
own question, and the agent started work the user hadn't agreed to.

**Independent Test**: Under auto-approve, end a turn with a question and check
that wfctl doesn't send the agent on.

**Acceptance Scenarios**:

1. **Given** an unattended run with a next step available, **When** the agent
   ends its turn with "Should I push `7-farewell`?", **Then** the run stops, and
   wfctl shows the question.
2. **Given** an open question, **When** the agent ends another turn with "Still
   waiting on your answer.", **Then** the run stays stopped, and wfctl doesn't
   show the question again.
3. **Given** an open question, **When** the user replies and later types a
   pipeline command, **Then** the question is closed, and wfctl sends the agent
   on at its next stop.
4. **Given** an open question, **When** the user types a pipeline command such as
   `/speckit.plan` without a separate reply, **Then** the question is closed.
5. **Given** a message that asks "How do you want to go on?" above a list of
   options, **When** the agent ends its turn, **Then** the run stops.

---

### User Story 2 - A finished step still continues (Priority: P1)

The agent finishes a step, says so, and ends its turn without asking anything.
wfctl sends it to the next step, as it does today.

**Why this priority**: If the fix stops runs that aren't waiting, a person has to
restart them after every step, which is the opposite failure (#939).

**Independent Test**: Under auto-approve, end a turn with a statement and check
that wfctl names the next command.

**Acceptance Scenarios**:

1. **Given** no open question, **When** the agent ends its turn with "The tasks
   are written.", **Then** wfctl sends it to the next command.
2. **Given** no open question, **When** the message has a question mark only
   inside a code block, inline code, or a link, **Then** wfctl sends the agent on.

---

### User Story 3 - The question outlives a restart (Priority: P2)

The pane restarts because its context is full, before the user has answered. The
new session sees the open question and keeps waiting.

**Why this priority**: It happened on `1107-restart-send-misfire`. It's less
common than the first story, but it loses the question entirely.

**Independent Test**: Log a question in one session, start another with
`/start-session`, and check that the question is still open.

**Acceptance Scenarios**:

1. **Given** an open question, **When** the pane restarts and `/start-session`
   runs, **Then** `wfctl status` shows the question, and the run stays stopped.
2. **Given** an open question, **When** a subagent reports back, **Then** the
   question stays open.
3. **Given** an open question, **When** the conversation is compacted, **Then**
   the question stays open.
4. **Given** a turn the user started with an ordinary message, **When** the agent
   ends it with a question and the pane restarts before a reply, **Then** the
   question is still open in the new session.

### Edge Cases

- **A request with no question mark**, such as "Ready for a review slot.": the
  run holds if the agent recorded it with `wfctl ask`. If it didn't, wfctl
  misses the request and sends the agent on.
- **A question the user doesn't need to answer**: the run stops anyway. One reply
  restarts it.
- **Auto-approve is off**: nothing is recorded, and nothing changes.
- **The agent's message is missing or unreadable**: wfctl treats it as asking
  nothing. A question that was already open still holds.
- **Several branches share one state folder**: a question or a reply on one
  branch doesn't affect another.
- **The host also refused an action**: the refusal is shown first, and the
  question is shown once the refusal clears.
- **The agent asks a second question before the first is answered**: the newest
  one is shown, and one reply closes both.
- **Another agent types into the pane**: wfctl can't tell it from the user, so it
  counts as a reply.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: Under auto-approve, wfctl MUST let the agent stop when its last
  message asks a question.
- **FR-002**: wfctl MUST treat a message as a question when it contains a
  question mark anywhere outside code blocks, inline code, and links.
- **FR-003**: wfctl MUST keep the question open until the user replies, through
  later stops, a restart, and a compacted conversation.
- **FR-004**: An ordinary message or a pipeline command MUST close the question.
  `/start-session`, `/end-session`, and a subagent's report MUST NOT.
- **FR-005**: Nothing the agent says in a later message may close the question,
  and wfctl MUST NOT offer a command that closes it.
- **FR-006**: The auto-continue hook MUST show a question at most once, on the
  stop that records it, or on the first stop that can print it after `wfctl ask` records it. In a turn the user started, it records the question and
  shows nothing, as it does for every stop in such a turn today.
- **FR-007**: `wfctl status` MUST report an open question as a hold that needs a
  person, in both its plain and its JSON output, using the existing `attention`
  field and its `approval` kind.
- **FR-008**: The question MUST be shown on one line of at most 200 characters,
  with no control characters. If the message has several questions, wfctl MUST
  show the last one.
- **FR-009**: With no open question, a stop whose message asks nothing MUST be
  handled as it is today.
- **FR-010**: Questions and replies MUST apply only to the branch they happened
  on, including when branches share a state folder.
- **FR-011**: With auto-approve off, wfctl MUST NOT record a question or report a
  hold from one.
- **FR-012**: The auto-continue hook MUST exit 0 on every input, including a
  missing or wrongly typed message and a malformed record.
- **FR-013**: A host refusal MUST still rank above an open question.
- **FR-014**: The `speckit-orchestrate` and `start-session` skills MUST tell the
  agent to phrase a request to the user as a question, and to wait while one is
  open.
- **FR-015**: The change MUST add no pipeline step and no model call.
- **FR-016**: Under auto-approve, wfctl MUST record a question on every stop that
  asks one, including in a turn the user started, while subagents are running,
  and when the context is past the restart threshold.

- **FR-017**: `wfctl ask --from <file>` MUST hold an unattended run until the
  user replies, whatever the agent's last message says. It MUST read the question
  only from a file, since the shell runs a command in backticks before wfctl
  starts. It MUST record nothing with auto-approve off, and MUST refuse an empty
  question, one over 200 characters, a file it can't read, and a branch where no
  prompt hook logs replies. A question in a later message MUST NOT replace the one
  it recorded. FR-003 to FR-005, FR-008, and FR-010 apply to that question.
- **FR-018**: The `speckit-orchestrate` and `start-session` skills MUST tell the
  agent to run `wfctl ask` before it asks the user for something.

## Key Entities

- **Question**: what the agent asked, on which branch, in which session, and
  when. It's open until a later reply on the same branch.
- **Prompt**: one message submitted to the agent, on which branch, and whether it
  counts as a reply.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: When the two recorded #434 sessions are repeated, the agent stops
  at its question in both, and neither starts a review.
- **SC-002**: The user sees an unanswered question from the hook once, and the
  hook never asks the agent to go on while it's open.
- **SC-003**: In the same setup, a step that ends without a question continues
  with no one typing anything.
- **SC-004**: Every one of the 54 recorded messages with a question mark is read
  as a question, when checked against the finished rule.
- **SC-005**: After a restart, the open question appears in the first `wfctl
  status` the new session runs.

## Validation Strategy _(mandatory)_

1. The tests in `tests/test_hook_auto_continue.py`, `tests/test_hook_user_prompt.py`,
   and `tests/test_status_attention.py` cover each requirement. Each test for new
   behavior is committed failing first.
2. `uv run wfctl verify` runs once in full before the PR.
3. `uv run wfctl install-skills` installs the edited skills, and a session
   exercises them.
4. A live check repeats the two #434 sessions with Sonnet, under auto-approve,
   in a throwaway repository with an isolated state folder (SC-001, SC-003).
5. A one-off script runs the finished rule over the recorded messages (SC-004).
   It isn't committed, since the messages are private transcripts.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- Claude Code passes the agent's whole last message to the Stop hook, as its
  documentation says. The live check confirms it.
- A subagent's report keeps the opening text it has today.
- PR #1216, which rewrote part of the `start-session` skill, has merged. This
  branch is rebased on it.

## Out of Scope

- Recovering a question that was never recorded, such as after a crash (#682).
- Detecting a request with no question mark that the agent didn't record.
- The run going quiet after a subagent's report, which is part of #939.
