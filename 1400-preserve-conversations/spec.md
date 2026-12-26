# Feature Specification: Preserve agent conversations

**Feature Branch**: `1400-preserve-conversations`  
**Created**: 2026-12-26  
**Status**: Draft  
**Input**: `design.md`, approved by the maintainer on 2026-12-26 for specification and test planning

A maintainer can go back to the conversations behind recent work and see why it repeated, when its scope changed, and whether a decision was clear. To make that possible, wfctl keeps private copies of a repository's conversations on the same machine for a limited time.

This spec covers finding conversations, saving them, and reading them back on one machine. Copying them off the machine is a later delivery with its own approval. Until it ships, losing the machine loses the copies.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Keep conversations without managing them (Priority: P1)

A maintainer turns copying on once for a clone. From then on, wfctl saves each conversation and deletes each copy when it expires.

**Why this priority**: Nobody knows which conversation will matter until later, and the CLI deletes its own history on a schedule. Every other story needs these copies.

**Independent Test**: Turn copying on in a synthetic repository, run synthetic sessions in two worktrees, and move the clock past the expiry.

**Acceptance Scenarios**:

1. **Given** copying is off, **When** sessions start and worktrees are removed, **Then** nothing is copied.
2. **Given** the maintainer approved copying in one worktree, **When** a session runs in a new worktree of the same clone, or after a restart, **Then** it's saved with no new approval.
3. **Given** the permission files were copied to a second clone, another machine, or another account, **When** a session runs there, **Then** nothing is copied until the user of that account approves it there.
4. **Given** a session started before copying was turned on and continued after, **When** wfctl saves it, **Then** the copy starts at the moment of permission, and the list says so.
5. **Given** a retention period of 90 or 180 days, **When** that many days pass after a session's last message, **Then** the next run deletes the copy, and the list shows the session as expired.
6. **Given** an expired session is resumed or forked, **When** wfctl saves it, **Then** only the new messages are in the copy.

---

### User Story 2 - Remove a worktree without losing evidence (Priority: P1)

A maintainer removes a finished worktree. wfctl saves what it can first, and it stops the removal only when the removal could destroy the last copy.

**Why this priority**: A destroyed conversation can't be recreated. A stop that protects nothing would slow down every cleanup.

**Independent Test**: Remove synthetic worktrees with conversations inside and outside them, while the save works, fails, and races with a session that is still writing.

**Acceptance Scenarios**:

1. **Given** a Claude Code conversation outside the worktree, **When** its save fails or is incomplete, **Then** the removal continues, and the warning names the session, the reason, and the command that saves the rest.
2. **Given** a conversation inside the worktree, **When** no checked copy exists, **Then** the removal stops until a retry succeeds or the user accepts the loss.
3. **Given** a session is still being written, **When** its worktree is removed, **Then** its copy counts as incomplete. The removal warns if the conversation is outside the worktree and stops if it's inside.
4. **Given** a removal left part of a conversation unsaved and no session ever starts again, **When** the user runs the save command from any checkout of the clone, **Then** the rest is saved with no duplicates.
5. **Given** a Bob Shell session was recorded on the branch, **When** its worktree is removed, **Then** the removal stops until the user accepts the loss, since wfctl can't check a Bob Shell copy yet.
6. **Given** a branch has a Claude Code session outside the worktree and a recorded Bob Shell session, **When** the worktree is removed, **Then** each one gets its own result.
7. **Given** the machine is about to be retired, **When** a worktree is removed, **Then** the output says the copies are on this machine only.

---

### User Story 3 - See what exists and read it back (Priority: P2)

A maintainer lists the sessions behind a piece of work and reads one in order.

**Why this priority**: A copy nobody can find or trust isn't evidence. The list also keeps a gap from reading as a session that never happened.

**Independent Test**: Build one synthetic session in each state, list them, and read one that was resumed.

**Acceptance Scenarios**:

1. **Given** sessions in every state, **When** the maintainer lists them, **Then** each one shows one state with its reason, and only a complete checked copy reads as saved.
2. **Given** a session with a large tool result kept in a separate file, **When** the maintainer reads the copy, **Then** the messages appear in their original order with speaker, wording, and that result.
3. **Given** a project with a similar name or folder, **When** the maintainer lists this repository, **Then** the other project's sessions don't appear.
4. **Given** a worktree was removed earlier, **When** the maintainer lists its branch, **Then** its sessions still appear.

---

### User Story 4 - Hold evidence for an investigation (Priority: P2)

A maintainer keeps named sessions past their expiry while an investigation needs them.

**Why this priority**: A hold lets the normal period stay short, since a planned comparison can keep what it needs.

**Independent Test**: Hold a synthetic session, pass its expiry, release it, and run the cleanup.

**Acceptance Scenarios**:

1. **Given** an approved hold with a question and a review date, **When** the session's normal expiry passes, **Then** its copy stays, and the list shows the question and the date.
2. **Given** a held session is past its normal expiry, **When** its only hold is released, **Then** the next run deletes the copy.
3. **Given** two holds on one session, **When** one is released, **Then** the copy stays.

---

### Edge Cases

- **A deletion fails.** The session shows as pending deletion, and the next run retries it.
- **A save is interrupted.** The last good copy stays, and the next save finishes with no duplicates.
- **Two sessions start at once.** Both may save the same conversation, and one complete copy results.
- **wfctl can't read some lines.** They're counted, and the session shows as saved in part.
- **A failed read, with a known location.** If wfctl knows the conversation is outside the worktree, the removal only warns.
- **A worktree removed without the hook.** Nothing runs at that moment. A Claude Code conversation outside the worktree can still be saved later. A Bob Shell session shows as Unknown.
- **An export inside the worktree.** It never counts as a checked copy, since the removal deletes it. #1404 covers what happens to that file.
- **A new session after an accepted loss.** The acceptance covers only the sessions wfctl knew about when the user gave it, so the new session can stop the removal again.
- **No activity in the clone.** An overdue copy stays until the next run, and the list shows when the last run was.

## Requirements _(mandatory)_

### Functional Requirements

**Permission**

- **FR-001**: wfctl MUST copy nothing until the user turns copying on. Turning it on, changing the number of days, holding a session, and accepting a loss MUST each need the user's approval.
- **FR-002**: One approval MUST cover every worktree of the clone, including ones created later, and MUST survive a restart.
- **FR-003**: The permission MUST apply only to the clone, machine, and user account it was given on. A copied permission MUST grant nothing, and so must a second clone with the same folder name.
- **FR-004**: A file in the repository, on any branch, MUST NOT turn copying on.
- **FR-005**: wfctl MUST refuse the three approved commands when they're wrapped, run through the branch's own copy of wfctl, or run where the host can't ask the user.
- **FR-006**: If wfctl can't read the machine's ID, it MUST refuse to turn copying on and say why.
- **FR-007**: Turning copying on MUST show where the copies go, when they expire, that they can hold secrets, that a backup of the folder doesn't expire, and that earlier sessions aren't imported.
- **FR-008**: The number of days MUST be configurable and stored apart from the permission. The default is 90 and stays provisional until the maintainer decides.

**Saving**

- **FR-009**: wfctl MUST save every eligible main conversation in the clone, whether the work merged, failed, was interrupted, or belongs to no delivery.
- **FR-010**: A copy MUST keep each message's original wording, speaker, time, and order, and the separate tool results its messages name. wfctl MUST NOT change the CLI's own files.
- **FR-011**: A copy MUST hold only messages written after the permission.
- **FR-012**: wfctl MUST save when a session starts, before a worktree is removed, and on request from any checkout of the clone.
- **FR-013**: Saving again MUST add no duplicates. An interrupted or incomplete save MUST NOT replace the last good copy, and MUST NOT read as saved.
- **FR-014**: A failed save MUST NOT stop a session from starting, and MUST print one line.
- **FR-015**: wfctl MUST match sessions to the repository itself, not to a folder name, and MUST still find the sessions of removed worktrees.
- **FR-016**: Copies and their details MUST stay in a private folder that other accounts can't read, and MUST NOT reach the state repository, the spec store, or a log. wfctl MUST refuse to save if the folder is inside a repository that could commit it.
- **FR-017**: wfctl MUST NOT save subagent conversations. The list MUST count them.

**Expiry and holds**

- **FR-018**: A copy MUST expire the set number of days after the session's last message. A new message restarts the count. Copying or reading it doesn't.
- **FR-019**: Expiry MUST delete the copy and its tool results. If a deletion fails, the session MUST show as pending, and the next run MUST retry it.
- **FR-020**: After expiry, wfctl MUST keep only what tells an expired session from a missing one, with no message text. A resumed or forked session MUST NOT bring expired messages back, even after the number of days is raised.
- **FR-021**: A hold MUST record the sessions, the question, who approved it, and a review date. A session stays while at least one hold covers it. Releasing the last one applies the original expiry.
- **FR-022**: Turning copying off MUST stop new copies and leave existing ones to expire. Turning it on again MUST NOT import what was written in between.
- **FR-023**: Expiry MUST NOT change approved findings, measurements, or decision records.

**Removing a worktree**

- **FR-024**: Before a removal, wfctl MUST save each of the branch's conversations, check the copy, and read the original again. If the original grew, the copy is incomplete.
- **FR-025**: wfctl MUST decide for each CLI and conversation whether the removal could destroy it. The decision MUST depend on where the conversation is kept, not on whether the save worked.
- **FR-026**: If the removal can't destroy the conversation, a failed or incomplete save MUST only warn. The warning MUST name the session, what isn't saved, and the command that saves it.
- **FR-027**: If the removal could destroy it, or wfctl can't tell where it is, the removal MUST stop until a complete copy passes the check or the user accepts the loss.
- **FR-028**: An accepted loss MUST cover only the sessions known when the user gave it.
- **FR-029**: A removal that saves a conversation or leaves one unsaved MUST say that the copies are on this machine only.
- **FR-030**: wfctl MUST offer a check that a cleanup calls before it deletes a branch's saved state. The check MUST look at the copies again, and MUST refuse while a conversation wfctl may copy has no checked copy and no accepted loss. An expired session MUST NOT cause a refusal. #932 owns the cleanup that calls it.
- **FR-031**: With copying off, a removal MUST behave as it does today.

**Listing and reading**

- **FR-032**: The list MUST show each session's CLI, branch, and one state: saved, saved in part, held, local only, pending deletion, expired, left out, or Unknown. Every state except saved MUST give its reason.
- **FR-033**: The list MUST show how many sessions expire within 14 days and when wfctl last ran.
- **FR-034**: Reading a copy MUST print its messages in order and mark known gaps.
- **FR-035**: The agent instructions wfctl ships MUST say that permission to copy doesn't allow an agent to read, analyze, or publish a conversation.

**IBM Bob Shell**

- **FR-036**: wfctl MUST record that a Bob Shell session ran on a branch and list it as Unknown. It MUST NOT claim to find, save, or read a Bob Shell conversation until a live check confirms how.

## Key Entities _(include if feature involves data)_

- **Permission**: the user's approval to copy, tied to one clone, one machine, and one account.
- **Retention period**: the number of days, stored apart from the permission so #1403 can carry it to another machine without the approval.
- **Conversation copy**: the CLI's own lines for one session since the permission, its separate tool results, and a checksum.
- **Hold**: the named sessions, the question, who approved it, and when to review it.
- **Accepted loss**: the sessions a user agreed to lose on one branch.
- **Expired session entry**: the IDs and dates that identify an expired session, with no message text.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: One approval covers a clone. Ten new worktrees and a restart ask for no more.
- **SC-002**: Every synthetic message written after the permission is read back in order, with its original wording, at both 90 and 180 days.
- **SC-003**: No synthetic removal destroys a last copy without a checked copy or an accepted loss.
- **SC-004**: No removal stops when every conversation on the branch is known to be outside the worktree.
- **SC-005**: No session with a missing or incomplete copy is listed as saved.
- **SC-006**: A conversation left unsaved by a removal is saved later without starting a session.
- **SC-007**: No synthetic message text appears in the state repository, the spec store, or a log.

## Validation Strategy _(mandatory)_

- `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy` pass.
- `wfctl verify` passes, including the release note and import checks.
- Every test uses synthetic conversations. No test or walkthrough opens a real one.
- `uv run wfctl install-skills` runs, and the changed agent instructions are exercised.
- `uv run wfctl doctor` reports nothing new.
- `test-plan.md` lists the test for each requirement.

## Assumptions

- Pre-specify design context loaded from `design.md`. The evidence and the retention comparison are in `evidence-requirements.md`.
- The amendment to `removal-keeps-last-evidence` is drafted and waits for the maintainer's acceptance. FR-024 to FR-030 follow the draft and change if it does.
- Claude Code normally keeps conversations outside the worktree. `CLAUDE_CONFIG_DIR` can put them inside.
- A forked session keeps each message's original ID and time, and a line names its separate tool result file. Synthetic sessions check both before the code relies on them.
- A hold whose review date passed stays in force, and the list shows it as overdue. Only the user ends a hold.
- Shortening the number of days applies to existing copies on the next run.

## Dependencies

- **#932** owns deleting a branch's saved state, and calls the check in FR-030.
- **#1403** owns carrying preferences to another machine. This spec only keeps the number of days apart from the permission.
- **#1404** owns exported files left in a worktree. This spec tells users to export outside it.

## Out of Scope

- Copying off the machine, choosing a destination, and recovering on a second machine. #1400 stays open for these.
- Importing earlier conversations.
- Saving and reading Bob Shell conversations, which wait for a paid live check.
- Subagent conversations, analysis tools, removing secrets, resuming a recovered session, and other CLIs.

## Clarifications Needed

These don't block planning, and the maintainer decides both:

1. The final default number of days, before the first release.
2. How much time saving may add to a session start. The design asks only that it stays fast with 661 conversation files.
