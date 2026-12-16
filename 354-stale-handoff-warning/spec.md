# Feature Specification: The next session says when the handoff wasn't refreshed

**Feature Branch**: `354-stale-handoff-warning`  
**Created**: 2026-12-13  
**Status**: Draft  
**Input**: `design.md` in this spec folder, written by brainstorm. Nothing was typed after the command.

## Clarifications

### Session 2026-12-13

- Q: Besides `wfctl start`, does `wfctl status --session` also print the stale-handoff warning? → A: No. Only `wfctl start` prints it (FR-003). Basis: start-session already reports every `⚠` line `wfctl start` prints, the In Flight check sits in `start` for the same reason, and a second copy in `status --session` would add a line to the startup report that #434 is shortening.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The next session warns about a handoff nobody refreshed (Priority: P1)

A session stops, and the handoff from the session before it is still in place,
unchanged. When the next session starts, it prints a warning that the handoff
hasn't changed since the last stop, so the user and the agent know it may
describe older work before they act on it.

**Why this priority**: This is the whole of #354. Without it, the next session
quotes the old handoff's first action and starts on it, with nothing saying
the prose is from an earlier session.

**Independent Test**: Run `wfctl end` over an existing handoff, leave the file
alone, and run `wfctl start`. The warning prints with the stop's time.

**Acceptance Scenarios**:

1. **Given** a handoff that `wfctl end` kept and nobody changed since, **When**
   `wfctl start` runs, **Then** it prints the stale-handoff warning naming the
   time of the last stop.
2. **Given** a handoff that `wfctl end` kept and the agent rewrote afterward,
   **When** `wfctl start` runs, **Then** no stale-handoff warning prints.
3. **Given** a handoff that `wfctl end` kept, where the only change since is
   the section a session restart appends, **When** `wfctl start` runs,
   **Then** the stale-handoff warning prints.
4. **Given** a stale handoff, **When** `wfctl start` runs a second time in the
   same session, **Then** the warning prints again.

---

### User Story 2 - The warning stays quiet when it has nothing true to say (Priority: P2)

The warning prints only when the stop recorded the handoff and the handoff
still matches. It says nothing for a fresh worktree, a scaffold nobody filled,
a stop recorded by an older wfctl, or a handoff it can't read.

**Why this priority**: A warning that fires on normal sessions gets ignored,
and that's the failure #354's own proposal would have had.

**Independent Test**: Run each of the quiet cases below and check that
`wfctl start` prints no stale-handoff warning and exits 0.

**Acceptance Scenarios**:

1. **Given** a handoff and no recorded stop on the branch, **When**
   `wfctl start` runs, **Then** no stale-handoff warning prints.
2. **Given** a stop that wrote the blank scaffold and nobody filled it in,
   **When** `wfctl start` runs, **Then** no stale-handoff warning prints, and
   the existing In Flight warning still prints.
3. **Given** a stop recorded by a wfctl without this change, **When**
   `wfctl start` runs, **Then** no stale-handoff warning prints.
4. **Given** a handoff that's missing or holds bytes that aren't valid UTF-8,
   **When** `wfctl start` runs, **Then** no stale-handoff warning prints and
   `start` exits 0.
5. **Given** a kept handoff that's empty, **When** `wfctl start` runs,
   **Then** no stale-handoff warning prints.
6. **Given** a scaffold nobody filled, kept by a second `wfctl end`, **When**
   `wfctl start` runs, **Then** no stale-handoff warning prints, and the In
   Flight warning still prints.

---

### User Story 3 - Stopping never fails because of the check (Priority: P3)

`wfctl end` records what the handoff held at the stop. If it can't read the
handoff, it still records the stop and exits as it does today.

**Why this priority**: An operator may be stopping because they can't write
the handoff, so the stop has to be recorded whatever the file holds.

**Independent Test**: Run `wfctl end` over a handoff with invalid UTF-8 and
check that it exits 0 and the stop is recorded.

**Acceptance Scenarios**:

1. **Given** a handoff `wfctl end` can't read, **When** `wfctl end` runs,
   **Then** it exits 0, records the stop, and records no hash.
2. **Given** any handoff, **When** `wfctl end` runs, **Then** its printed
   output is the same as before this change.

---

### Edge Cases

- If the session rewrote the handoff before running `wfctl end`, the next
  session warns although the handoff is current. The warning says "may" for
  this reason.
- If another branch's stop is the last line in a shared event log, it doesn't
  count as this branch's stop.
- If the handoff is replaced after a stop, for example by copying in a new
  handoff, the bytes differ and no warning prints.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `wfctl end` MUST record, on its `end` event, a hash of the
  handoff's content as `end` leaves it, and whether `end` created the file.
- **FR-002**: The hash MUST leave out the sections a session restart appends
  after the stop: the `## Recorded After This Summary Was Written` headings at
  the end of the file, with the blank and `- <timestamp> — <action>` lines
  below them. A note an earlier session left above other text stays in the
  hash, so a refresh written below it counts as a change.
- **FR-003**: `wfctl start` MUST print the stale-handoff warning when the
  branch's last recorded stop kept an existing handoff and the handoff's
  current hash, computed the same way, matches the recorded one.
- **FR-004**: The warning MUST name the time of the last stop in UTC and say
  the handoff may be from before that session. It MUST NOT say who wrote the
  handoff.
- **FR-005**: `wfctl start` MUST print no stale-handoff warning when there's no
  recorded stop on the branch, when the last stop created the file, when the
  last stop carries no hash, when the handoff is missing or unreadable, when
  the handoff is empty or only whitespace, or when the handoff's
  `Next Session TODO` is still the scaffold's placeholder. In the last two,
  the next session has no first action to quote, so there's no old prose to
  act on.
- **FR-006**: `wfctl start` MUST run the check on every run, including runs on
  a branch that already has a session.
- **FR-007**: `wfctl end` MUST still record the stop and exit as before when
  the handoff can't be read, with no hash recorded.
- **FR-008**: `wfctl end`'s printed output, start-session's routing, the
  session restart's behavior, and the end-session skill's steps MUST NOT
  change.
- **FR-009**: Only the last stop for the current branch counts. A stop for
  another branch in the same event log MUST be skipped.

## Key Entities _(include if feature involves data)_

- **Stop**: the `end` event `wfctl end` appends. It now also holds the
  handoff's hash and whether `end` created the handoff.
- **Handoff**: `session-summary.md` in the branch's state folder, the file the
  next session reads first.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In all three ways a handoff goes stale (a bare `wfctl end`, a
  skipped refresh, and a run cut off before the refresh), the next
  `wfctl start` prints the warning.
- **SC-002**: In a session that refreshes its handoff through `/end-session`,
  the next `wfctl start` prints no warning.
- **SC-003**: None of the quiet cases in User Story 2 prints the warning.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- New tests for each acceptance scenario, written to fail before the code.
- A run of `wfctl end` on this branch, once refreshing the handoff afterward
  and once not, each followed by `wfctl start`.
- A release note under `changes/`, and `uv run wfctl doctor`.

## Assumptions

- Pre-specify design context loaded from `specs/354-stale-handoff-warning/design.md`.
- Start-session reports every `⚠` line `wfctl start` prints, so no
  start-session change is needed for the warning to reach the user.
- Only the session restart appends to the handoff after a stop.
