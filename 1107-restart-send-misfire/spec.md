# Feature Specification: The session restart runs the command it sends, or says why it can't

**Feature Branch**: `1107-restart-send-misfire`
**Created**: 2026-12-09
**Status**: Draft
**Input**: `design.md` in this folder, written by brainstorm. No description was typed, since the step was entered from the pipeline.

## Clarifications

### Session 2026-12-09

- Q: If this conversation has no session open and also has subagents out, which hold shows first? → A: The no-session hold, and the subagent hold applies once the conversation holds the branch. Basis: the subagent notice tells the user to run `/end-session restart`, which `wfctl end` refuses in this state (`end_cmd` in `cli.py`). Answered under auto-approve with no person asked.
- Q: If no delivery inside `workmux send` keeps the slash-command menu out, what does the PR do? → A: It ships User Stories 1 and 3, references #1107 instead of closing it, and files the menu gap as a follow-up issue, upstream to workmux if the gap is workmux's. Basis: the session handoff for #1107 says to use `Closes #1107` only if all three of the issue's questions are answered. Answered under auto-approve with no person asked.

## User Scenarios & Testing _(mandatory)_

The session restart clears a pane whose context window is full. It types
`/end-session restart`, waits for that turn to record a stop, and then types
`/clear` and `/start-session`. The user is usually away from the pane while this
happens, so a restart that stalls without saying why costs the rest of an
unattended run.

### User Story 1 - A restart that can't finish never starts, and says why (Priority: P1)

If the conversation that fills its context has no wfctl session open on the
branch, `wfctl end` refuses to record a stop. Previously, the restart typed
`/end-session restart` anyway, the end was refused, and the pane stayed full.
Now the restart checks first. If `wfctl end` would refuse this conversation, the
restart types nothing and shows one notice saying why and what to type.

**Why this priority**: A stall nobody hears about is the worse of the two
failures in #1107. On `881-testing-replay`, the pane stayed full until a person
noticed it.

**Independent Test**: Start a branch's session in one conversation, cross the
threshold in another, and confirm the second gets the notice and no typed
command.

**Acceptance Scenarios**:

1. **Given** another conversation holds the branch, **When** this conversation
   crosses the threshold with no restart under way, **Then** nothing is typed
   into the pane, and the pane shows "session restart held: this conversation
   has no wfctl session open on this branch — context not cleared; run
   /start-session, and the restart continues on its own".
2. **Given** nobody has run `wfctl start` on the branch, **When** a
   conversation crosses the threshold, **Then** the same notice shows and
   nothing is typed.
3. **Given** this conversation ended its own session, **When** it crosses the
   threshold, **Then** the same notice shows, and it's true in that state.
4. **Given** the notice has shown once, **When** the next reply ends over the
   threshold, **Then** nothing is typed and no second notice shows.
5. **Given** this conversation holds the branch, or presents no identity,
   **When** it crosses the threshold, **Then** the restart types `/end-session
   restart` as it did before.

---

### User Story 2 - The pane runs exactly the command the restart typed (Priority: P2)

On `881-testing-replay`, the restart typed `/end-session restart`, and the pane
ran `/start-session restart` before it in the same turn. The likeliest cause is
Claude Code's slash-command menu completing the first keystrokes. A
`/start-session` at that point takes the branch over and can start new work in
a context about to be cleared. Now each command the restart sends reaches the
pane in a form the menu can't change.

**Why this priority**: The extra command did no harm in the one run observed,
and the hold in User Story 3 catches a misfire that skips the end. The fix
needs a real pane to confirm, so it can't land before that test runs.

**Independent Test**: In a scratch tmux pane running Claude Code with
`/start-session` installed, send the restart 5 times and record what the pane
ran each time.

**Acceptance Scenarios**:

1. **Given** a Claude Code pane with `/start-session` and `/end-session`
   installed, **When** the restart sends `/end-session restart`, **Then** the
   pane runs `/end-session restart` and no other command.
2. **Given** the same pane after a recorded stop, **When** the restart sends
   `/clear` and then `/start-session`, **Then** the pane runs those two, in
   that order, and nothing else.

---

### User Story 3 - A restart that stalls for another reason says what to type (Priority: P3)

If `/end-session restart` was sent and no stop followed it, the restart holds.
Previously, its notice read "session restart held: /end-session recorded no
stop — context not cleared", which names no next step. Now the notice names
`/end-session restart` as the command the user types. The hook already sent
that command once, so a stop the user types by hand lands after the planned
end, and the hook sends `/clear` and `/start-session` itself.

**Why this priority**: The notice already shows. This change adds the next
step to it.

**Independent Test**: Record an end decision and its send with no stop after
it, and read the notice the next reply end shows.

**Acceptance Scenarios**:

1. **Given** `/end-session restart` was sent and no stop was recorded, **When**
   the next reply end crosses the threshold, **Then** the pane shows "session
   restart held: /end-session restart recorded no stop — context not cleared;
   run /end-session restart yourself, and the hook sends /clear once the stop
   is recorded".

### Edge Cases

- If the conversation has subagents out and also has no session open, the
  no-session hold shows. The subagent hold applies once the conversation holds
  the branch, since its notice names `/end-session restart`, which `wfctl end`
  would refuse here.
- If the agent's session variable isn't visible to the hook, the conversation
  presents no identity. The restart then runs as it did before, as User Story 1
  scenario 5 says.
- If the user runs `/start-session` after the User Story 1 notice, the
  conversation holds the branch, and the next reply end over the threshold
  starts the restart normally. The hook types `/end-session restart` and
  `/clear` itself, so the notice names only `/start-session`.
- If the user types `/end-session restart` by hand after the subagent hold,
  their own stop makes `wfctl end` refuse this conversation. The hook then
  shows nothing more, since the subagent notice already named the `/clear`
  that's left to type.
- If no delivery inside `workmux send` keeps the menu out, User Story 2 doesn't
  ship on this branch. The PR references #1107 instead of closing it, and a
  follow-up issue tracks the gap, filed upstream to workmux if the gap is
  workmux's.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: Before it starts a restart, the restart hook MUST determine
  whether `wfctl end` would refuse this conversation, using the same rule and
  the same caller identity `wfctl end` uses.
- **FR-002**: If `wfctl end` would refuse, the hook MUST type nothing into the
  pane and MUST show the User Story 1 notice once, as a message to the user.
- **FR-003**: After that notice, the hook MUST decide nothing on later reply
  ends of the same session until the conversation holds the branch.
- **FR-004**: One rule MUST decide which holder states `wfctl end` refuses, and
  both `wfctl end` and the hook MUST use it.
- **FR-005**: If the caller presents no identity, the hook MUST start the
  restart as it did before this change.
- **FR-006**: Each command the restart sends MUST reach a Claude Code pane in a
  form its slash-command menu can't change, and MUST still go through `workmux
  send`.
- **FR-007**: The hold notice for a missing stop MUST name `/end-session
  restart` as the command the user types, and MUST NOT ask the user to type
  `/clear`, since the hook sends it once the stop is recorded.
- **FR-008**: The hook MUST NOT end or take over a branch on the user's behalf.
- **FR-009**: The hook MUST NOT check what the pane ran after a send, since the
  existing stop check already catches a misfire that skips the end.
- **FR-010**: If both the no-session hold and the subagent hold apply, the hook
  MUST show the no-session hold.

## Key Entities

- **Holder relation**: whether this conversation holds the branch's session.
  It's one of four states: none (nobody started), self, other (someone else
  holds it, or this conversation ended its own), and unknown (no identity).
  The event log stores it and wfctl's evidence code computes it.
- **Restart decision**: what one reply end decided, written to the event log.
  This change adds one kind, `hold-session`.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In a conversation without a session open, crossing the threshold
  types 0 commands into the pane and shows 1 notice naming the next step.
- **SC-002**: In 5 out of 5 real-pane trials, the pane runs exactly the
  commands the restart sent, in order.
- **SC-003**: Every hold the restart can reach shows a notice naming at least
  one command the user types.
- **SC-004**: `wfctl end` and the restart hook give the same answer for each of
  the 4 holder states.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- Unit tests over `decide` and `message`, and an integration test over
  `run_hook` with a fake state folder and environment, as `test-plan.md` lists.
- The real-pane walkthroughs C8 and C9 in `test-plan.md`, recorded under its
  `Implementation` section.
- `uv run wfctl doctor` after `uv run wfctl install-skills`, if the change edits
  `end-session`'s restart section.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- The `Stop` hook's environment carries the agent's session variable. If it
  doesn't, the hook reads the identity as unknown and FR-005 applies.
- A forked or resumed conversation gets its own session ID, as the 881 log
  shows.
- `workmux send` offers at least one delivery that keeps the menu out, such as
  `--skill` or `--file`. Until a real pane confirms it, this is unverified.
- Restarting partway through a review round (#682) and restarting on Codex and
  Copilot panes (#386) are out of scope.
