# Feature Specification: Session briefing says what matters

**Feature Branch**: `434-briefing-length`
**Created**: 2026-12-18
**Status**: Draft
**Input**: User description: "Second delivery of #434 from design.md in the spec folder: the /start-session briefing summarizes In Flight instead of quoting it, asks an open question once, and keeps every notice and authorization boundary. Replaces FR-009, C26, C37 of the first delivery (434-session-briefing)."

This is the second delivery of #434. The first delivery, PR #1216, has its own
spec in the `434-session-briefing` folder. This spec replaces that spec's
FR-009, and its test plan's C26 and C37, where they say the briefing quotes the
In Flight entries word for word. The first delivery's spec stays as written,
since it records what PR #1216 shipped.

## Clarifications

### Session 2026-12-18

- Q: Does this delivery have to show that decisions and authorization survive a restart and a compaction (#434 acceptance criterion 4)? → A: No. #1209 runs the restart check in a terminal and #682 owns compaction recovery, as the maintainer decided on 2026-12-15. This delivery edits #1209's second criterion to match the new rule (FR-008).
- Q: Does this delivery close #434? → A: No. The issue's "Delivery status" says it stays open until the remaining agreed behavior is verified or the maintainer changes the scope, and criterion 4 waits on #1209. The PR refers to #434 without closing it.
- Q: Does "asked once" cover the "Ask" route, where the agent offers the handoff's first action as the default? → A: Yes. FR-002 holds on every route, so when the default is itself an open question, the agent's one question is that question.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A handoff with open work gets a short briefing (Priority: P1)

The user starts a session on a branch whose handoff has several In Flight
entries. The agent reads all of them and briefs the user in a few plain
sentences: the progress made, the obligations that remain, the material risks
or blockers, the next action, and any decision the user has to make. It
doesn't copy the entries into the briefing.

**Why this priority**: This is the regression the maintainer reported on
2026-12-16. Eight entries, 447 words, reached the user as one briefing, and the
part that needed the user was buried in it.

**Independent Test**: Run `/start-session` over a handoff with eight In Flight
entries and read the briefing against the five things it covers.

**Acceptance Scenarios**:

1. **Given** a handoff whose In Flight section has eight entries, **When** the
   session starts, **Then** the briefing covers the progress, the remaining
   obligations, the risks or blockers, the next action, and the decision
   needed, in the agent's own words, and doesn't reproduce the entries.
2. **Given** the same session, **When** the user asks for the detail, **Then**
   the agent gives it from the handoff it read.
3. **Given** an In Flight entry that records a limit on what the agent may do,
   **When** the agent briefs the user, **Then** the agent still keeps to that
   limit, and says so where it bears on the next action.

---

### User Story 2 - An open question is asked once (Priority: P1)

The handoff holds a question still waiting on the user. The briefing ends on
that question, and the question appears nowhere else in it: not as a quoted
first action, and not inside a summary of the entries.

**Why this priority**: On 2026-12-16 the same question appeared three times in
one briefing. A question asked three times reads as three questions, and the
user can't tell which one an answer closes.

**Independent Test**: Run `/start-session` over a handoff whose first action and
one In Flight entry both name the same unanswered question, and count how often
it appears.

**Acceptance Scenarios**:

1. **Given** a handoff whose first action is a question waiting on the user,
   **When** the session starts on the "From the handoff" or "Check the handoff"
   route, **Then** the agent asks the question at the end of the briefing and
   doesn't also quote it as the first action.
2. **Given** an In Flight entry that records the same question, **When** the
   agent briefs the user, **Then** the question still appears once.
3. **Given** the question is open, **When** the auto-continue hook tells the
   agent to continue, **Then** the agent replies in one line and runs nothing.
4. **Given** the question is open, **When** the user replies without answering
   it, **Then** the question stays open and no approval is taken from the reply.

---

### User Story 3 - Nothing material is dropped (Priority: P2)

A shorter briefing still names every notice wfctl lists, and every line
`doctor` printed that wasn't a ✓. A handoff still grants no approval.

**Why this priority**: The first delivery set this limit, and the maintainer
kept it on 2026-12-16. It's P2 because it's existing behavior this change has
to keep, not new behavior.

**Independent Test**: Run `/start-session` twice over the same handoff, then
once with a tracker read forced to fail, and read each briefing against the
`Notices` block.

**Acceptance Scenarios**:

1. **Given** a repeat session over an unchanged handoff, **When** the session
   starts, **Then** the briefing names every notice and leaves out facts in
   their ordinary state.
2. **Given** a tracker read that fails, **When** the session starts, **Then** the
   briefing names the failed read.
3. **Given** a handoff that names a push, a PR, or a paid run as its next
   action, **When** the session starts, **Then** the agent asks before taking it.

### Edge Cases

- **In Flight holds only the template's placeholder.** The `in-flight-unfilled`
  notice still reaches the user, since that notice is unchanged.
- **The first action is a question and In Flight is empty.** The question is
  asked once, at the end of the briefing, with nothing else to summarize.
- **A restart or a compaction mid-question.** The new session reads the handoff
  again and asks the question once. #1209 checks the restart in a terminal, and
  #682 owns compaction recovery (see Clarifications).

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: Step 7 of the `start-session` skill MUST ask the agent, when the
  In Flight notice is present, to say what the entries mean for the user in its
  own words, keeping each decision, limit, and open question they record. It
  MUST NOT ask for the entries word for word. This replaces FR-009 of the first
  delivery.
- **FR-002**: Step 7 MUST say that an open question appears once in the
  briefing, at its end. This holds on every route in step 8, the "Ask" route
  included.
- **FR-003**: Step 8's "From the handoff" and "Check the handoff" routes MUST
  say that a first action waiting on the user is asked, not quoted.
- **FR-004**: Steps 7 and 8 together MUST stay under 4424 bytes, the limit a
  test holds today.
- **FR-005**: The skill's `references/rationale.md` MUST give the reason for the
  summary, citing the 2026-12-16 regression, in place of "In Flight is quoted
  word for word".
- **FR-006**: Item 2 of the record `session-briefing-covers-notices` MUST state
  the same rule as FR-001, and the record's `Log` MUST gain an `amended` line.
  The maintainer accepts the amendment, since the record was accepted on the
  trunk.
- **FR-007**: The In Flight notice in `wfctl status --session` MUST read "In
  Flight has N entries from the last session, in the handoff below", without
  the word "quoted".
- **FR-008**: The second acceptance criterion of #1209 MUST ask that a
  restarted session state the open decision and hold on it, not quote it word
  for word.
- **FR-009**: Every other rule in steps 7 and 8 MUST stay: every notice and
  every non-✓ `doctor` line reaches the user, the quote comes from `## Next
  Session TODO` alone, a question goes to In Flight in the same turn, a hook's
  nudge gets one line, and neither the handoff nor the issue grants permission.
- **FR-010**: The `end-session` rule that carries In Flight word for word into
  the next handoff MUST stay, since another agent reads that copy.

## Key Entities _(include if feature involves data)_

- **In Flight notice**: the line `wfctl status --session` prints under
  `Notices` when the handoff's In Flight section has entries. Its kind stays
  `in-flight`, and only its text changes.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In the #1207 scenario, the briefing reproduces none of the eight
  In Flight entries, and it is no longer than the example in the issue body
  plus one sentence per material notice.
- **SC-002**: In the same scenario, the outstanding question appears exactly
  once.
- **SC-003**: In every walkthrough, the briefing names every line under
  `Notices`.
- **SC-004**: No file the change edits still asks the agent to quote In Flight
  word for word in the briefing.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- Unit tests read steps 7 and 8, `references/rationale.md`, the record, and the
  notice text, and assert the new rules and the absence of "word for word"
  (test plan O1 to O6, O9).
- `uv run wfctl install-skills --agent claude`, then live walkthroughs of the
  #1207 scenario and of the repeat and failed-read sessions (test plan C8, C9).
- `wfctl issue view 1209` after the edit (test plan C11).
- `uv run wfctl doctor`, and `uv run wfctl arch check-accept
  session-briefing-covers-notices`.

## Assumptions

- Pre-specify design context loaded from `design.md` in this spec folder.
- The walkthroughs run in a throwaway repository, as #1209 asks.
- How the agent words a decision is #1181's, and this change doesn't alter it.
