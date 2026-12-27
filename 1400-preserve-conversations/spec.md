# Feature Specification: Preserve agent conversations

**Feature Branch**: `1400-preserve-conversations`  
**Created**: 2026-12-26  
**Status**: Draft  
**Input**: `design.md`, and `scope-reassessment.md`, whose smaller first delivery the maintainer approved on 2026-12-26

The goal is to improve how we deliver: finish work sooner, repeat less of it, need the maintainer less often, and keep the quality. To find what to improve, a maintainer goes back to the conversations behind recent work and sees why it repeated, when its scope changed, and whether a decision was clear. To make that possible, wfctl keeps private copies of a repository's conversations on the same machine for a limited time.

This spec covers finding conversations, saving them, and reading them back on one machine. Copying them off the machine is a later delivery with its own approval. Until it ships, losing the machine loses the copies.

Three parts do the work, and none of them depends on another's result: saving, expiry, and the check before a worktree is removed.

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
7. **Given** a fork's shared messages were within the retention period when wfctl first saved it, **When** the original's copy is deleted, **Then** the fork's copy keeps them until the fork expires. Shared messages that were already older aren't in the fork's copy.

---

### User Story 2 - Remove a worktree without losing evidence (Priority: P1)

A maintainer removes a finished worktree. wfctl saves what it can first, and it stops the removal when a conversation is kept inside the worktree, since the removal would delete it.

**Why this priority**: A destroyed conversation can't be recreated. A stop that protects nothing would slow down every cleanup.

**Independent Test**: Remove synthetic worktrees with conversations inside and outside them, while the save works and while it fails.

**Acceptance Scenarios**:

1. **Given** a Claude Code conversation outside the worktree, **When** its save fails or is incomplete, **Then** the removal continues, and the warning names the session, the reason, and the command that saves the rest.
2. **Given** a conversation inside the worktree, **When** the worktree is removed, **Then** the removal stops, names the session, and says whether wfctl has a complete copy. It goes ahead once the user moves the conversation out or accepts the loss.
3. **Given** the user accepted the loss of a conversation, **When** that conversation changes before the removal, **Then** the removal stops again.
4. **Given** a removal left part of a conversation unsaved and no session ever starts again, **When** the user runs the save command from any checkout of the clone, **Then** the rest is saved with no duplicates.
5. **Given** a Bob Shell session was recorded on the branch, **When** its worktree is removed, **Then** one line says wfctl can't save Bob Shell conversations yet, and the removal continues.
6. **Given** a branch has a Claude Code session outside the worktree and a recorded Bob Shell session, **When** the worktree is removed, **Then** each one gets its own result.
7. **Given** the machine is about to be retired, **When** a worktree is removed, **Then** the output says the copies are on this machine only.
8. **Given** a Codex or Copilot session was recorded on the branch, **When** the worktree is removed, **Then** one line says wfctl doesn't save that CLI's conversations, and the removal continues.
9. **Given** a conversation inside the worktree belongs to another branch, **When** the worktree is removed, **Then** the removal stops for it like any other.
10. **Given** copying was turned off, **When** a worktree with a conversation inside it is removed, **Then** the removal still stops.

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

### Edge Cases

- **A deletion fails.** The session shows as pending deletion, and the next run retries it.
- **The time runs out at a session start.** The last good copy stays, the session shows as local only or saved in part, and the next run continues.
- **A conversation is too large to save in 2 seconds.** Each session start counts it as waiting, and the list names it, until the save command or a removal saves it with no limit.
- **A save is interrupted.** The last good copy stays, and the next save finishes with no duplicates.
- **Two sessions start at once.** The second one leaves the work to the first, and one complete copy results.
- **wfctl can't read some lines.** They're counted, and the session shows as saved in part.
- **A session is resumed just before its copy expires.** wfctl keeps the copy until it has saved the new messages, and they restart the clock.
- **A message waits unsaved for longer than the retention period.** It's never copied.
- **The user raises the number of days.** Messages that were already too old under the earlier number stay out.
- **An open session inside the worktree.** The removal stops, whatever the session is doing. An accepted loss covers the conversation as it was at that moment, so a session that keeps writing stops the next try.
- **The user accepts a loss from inside the session it names.** The command's own output is a new message, so the next try stops. The message says to end the session first and run the command from another terminal.
- **A session with no CLI recorded.** It warns and shows as Unknown, since wfctl can't name it as a supported CLI.
- **A worktree removed without the hook.** Nothing runs at that moment. A Claude Code conversation outside the worktree can still be saved later. A Bob Shell session shows as Unknown.
- **wfctl can't read its permission or its number of days.** It copies nothing and deletes nothing until the user restores the file (FR-048).
- **Another repository inside a worktree, or at a removed worktree's path.** Git says its folder belongs to a different repository, so its sessions show as Unknown and aren't saved. If its conversation is kept inside the worktree, the removal still stops.
- **The clone was renamed, moved, or deleted.** Any run on the machine with copying on still deletes its expired copies. A clone that's still in place deletes its own.
- **An export inside the worktree.** It never counts as a copy. wfctl doesn't recognize it as a conversation either, so it doesn't stop the removal. Today's removal hook copies untracked files into the state folder, which can be pushed. #1404 owns keeping conversations out of that copy, and it ships before anyone can turn copying on.
- **A folder set by `CLAUDE_CONFIG_DIR` that no session start recorded.** wfctl doesn't know to look there, so a removal can delete a conversation inside it with no warning.
- **No activity in the clone.** An overdue copy stays until the next run, and the list shows when the last run was.

## Requirements _(mandatory)_

Numbers aren't reused. "Deferred" below lists the requirements that moved to a later delivery.

### Functional Requirements

**Permission**

- **FR-001**: wfctl MUST copy nothing until the user turns copying on. Turning it on, changing the number of days, and accepting a loss MUST each need the user's approval.
- **FR-002**: One approval MUST cover every worktree of the clone, including ones created later, and MUST survive a restart.
- **FR-003**: The permission MUST apply only to the clone, machine, and user account it was given on. A copied permission MUST grant nothing, and so must a second clone with the same folder name.
- **FR-004**: A file in the repository, on any branch, MUST NOT turn copying on.
- **FR-005**: wfctl MUST refuse the two approved commands when they're wrapped, run through the branch's own copy of wfctl, or run where the host can't ask the user.
- **FR-006**: If wfctl can't read the machine's ID, it MUST refuse to turn copying on and say why.
- **FR-007**: Turning copying on MUST show where the copies go, when they expire, that they can hold secrets, that a backup of the folder doesn't expire, and that earlier sessions aren't imported.
- **FR-008**: The number of days MUST be configurable and stored apart from the permission. The default is 90. Turning copying on again without giving a number MUST keep the saved one. #1038 revisits it once its observation window is set.

**Saving**

- **FR-009**: wfctl MUST save every main conversation in the clone that has a message it may copy, whether the work merged, failed, was interrupted, or belongs to no delivery.
- **FR-010**: A copy MUST keep each message's original wording, speaker, time, and order, and the separate tool results its messages name. wfctl MUST NOT change the CLI's own files.
- **FR-011**: wfctl MUST copy a message only if it was written while copying was on, and is no older than the number of days when wfctl saves it.
- **FR-012**: wfctl MUST save when a session starts, before a worktree is removed, and on request from any checkout of the clone. A removal saves the conversations of its own worktree.
- **FR-013**: Saving again MUST add no duplicates. An interrupted or incomplete save MUST NOT replace the last good copy, and MUST NOT read as saved.
- **FR-014**: A failed save MUST NOT stop a session from starting, and MUST print one line.
- **FR-015**: wfctl MUST match sessions to the repository itself, not to a folder name, and MUST still find the sessions of removed worktrees and of subfolders. Git decides which clone a session's folder belongs to. If the folder is gone, a session belongs to the clone only if wfctl already matched it or a session start in this clone recorded it. An uncertain match MUST show as Unknown and MUST NOT be saved. If Git fails to answer, wfctl MUST ask again on the next run.
- **FR-016**: wfctl's copies and their details MUST stay in a private folder that other accounts can't read, and MUST NOT reach the state repository, the spec store, or a log. wfctl MUST refuse to save if the folder is inside a repository that could commit it.
- **FR-017**: wfctl MUST NOT save subagent conversations. The list MUST count them as left out. #1407 covers them.
- **FR-042**: Everything wfctl does for conversations at a session start, including finding, saving, checking, and expiring them, MUST add at most 2 seconds of elapsed time, even when a read or a write never returns. The 2 seconds are an upper bound, not a target. wfctl MUST do as little work as it can, and when nothing changed since the last run it MUST NOT read a conversation again.
- **FR-043**: When the time runs out, wfctl MUST leave the rest for later. The list MUST show each waiting conversation as local only or saved in part, with the reason, and an overdue copy as pending deletion. The session start MUST print one line with the number waiting and the command that saves them. The next session start and the save command MUST each continue the work.
- **FR-044**: wfctl MUST save the conversation with the oldest last message first, since the CLI deletes that one soonest. A conversation too large to finish in the time MUST NOT keep the others from being saved.
- **FR-045**: The limit MUST apply only to a session start. A removal and the save command MUST finish their work without it.

**Expiry**

- **FR-018**: A copy MUST expire the set number of days after the session's last message. A new message restarts the count. Copying or reading it doesn't. If the original changed within the number of days and wfctl hasn't saved the change, the copy MUST stay until it has.
- **FR-019**: Expiry MUST delete the copy and its tool results. If a deletion fails, the session MUST show as pending, and the next run MUST retry it.
- **FR-020**: After expiry, wfctl MUST keep only what tells an expired session from a missing one, with no message text. A session that's resumed or forked MUST NOT bring expired messages back, even after the number of days is raised.
- **FR-022**: Turning copying off MUST stop new copies and leave existing ones to expire. Turning it on again MUST NOT import what was written in between. If wfctl can't save the change, turning copying off MUST fail and say so.
- **FR-023**: Expiry MUST NOT change approved findings, measurements, or decision records.

**Removing a worktree**

- **FR-024**: Before a removal, with copying on, wfctl MUST save each conversation of the worktree from a supported CLI, wherever it's kept, and check the copy.
- **FR-025**: Whether a removal stops MUST depend only on where a conversation is kept and on any accepted loss. It MUST NOT depend on whether a copy exists, whether copying is on now, which branch or repository the conversation belongs to, or whether its session is open.
- **FR-026**: If a conversation is kept outside the worktree, a failed or incomplete save MUST only warn. The warning MUST name the session, why it isn't saved, and the command that saves it.
- **FR-027**: If a main conversation is kept inside the worktree, the removal MUST stop until the user moves it out or accepts the loss. If wfctl can't read the list of folders to check, or can't look inside one that's in the worktree, the removal MUST stop and say how to fix it. The stop MUST name each session and its folder, and say whether wfctl has a complete copy and until when.
- **FR-028**: An accepted loss MUST cover only the sessions the user named, each as it was at that moment. If the conversation changes afterward, the removal MUST stop again.
- **FR-029**: A removal that saves a conversation or leaves one unsaved MUST say that the copies are on this machine only.
- **FR-031**: If copying was never turned on, a removal MUST behave as it does today. Turning copying off MUST NOT change when a removal stops.
- **FR-040**: A session from an unsupported CLI, from Bob Shell until FR-036's live check, or with no CLI recorded, MUST print one warning line for each CLI and MUST NOT stop a removal. wfctl MUST NOT save it.
- **FR-041**: A session start MUST record which CLI ran in the event log. If `CLAUDE_CONFIG_DIR` names a folder, it MUST also remember that folder in the clone's Git folder, which Git never pushes. It MUST do both whether or not copying is on, and the folder's path MUST NOT reach the event log.
- **FR-048**: If wfctl can't read its permission or its number of days, it MUST copy nothing and delete nothing in that clone. Each session start MUST say what failed and how to restore it. Session starts, listing, and removals MUST go on. Restoring either file MUST NOT delete a copy early or bring back an expired message.

**Listing and reading**

- **FR-032**: The list MUST show each session's CLI, branch, and one state: saved, saved in part, original gone, local only, pending deletion, expired, left out, or Unknown. Every state except saved MUST give its reason.
- **FR-046**: The list MUST show the session ID and each branch the conversation itself or its start record names. If neither names one, the branch MUST show as Unknown. The list MUST show only what wfctl observed, and MUST NOT link a conversation to a review, a measurement, or a workflow record on a guess.
- **FR-033**: The list MUST show how many sessions expire within 14 days and when wfctl last ran.
- **FR-034**: Reading a copy MUST print its messages in order and mark known gaps.
- **FR-035**: The agent instructions wfctl ships MUST say that permission to copy doesn't allow an agent to read, analyze, or publish a conversation.

**IBM Bob Shell**

- **FR-036**: wfctl MUST record that a Bob Shell session ran on a branch and list it as Unknown. It MUST NOT claim to find, save, or read a Bob Shell conversation until a live check confirms how.

### Deferred

The maintainer approved leaving these out of the first delivery on 2026-12-26. #1400 stays open for them.

| Requirement | What it was | Until then |
| --- | --- | --- |
| FR-021 | Holding named sessions past their expiry | Raise the number of days, which keeps every conversation longer. No copy can expire until 90 days after copying starts |
| FR-030 | A check before a branch's saved state is deleted | Copies and originals are both outside that state. #932 adds the check when its cleanup needs one |
| FR-037 to FR-039 | Finding out whether a session is still open | A conversation inside the worktree always stops the removal |
| FR-047 | One shared definition of a protected session | Not needed, since each part has its own short rule |

## Key Entities _(include if feature involves data)_

- **Permission**: the user's approval to copy, tied to one clone, one machine, and one account.
- **Retention period**: the number of days, stored apart from the permission so #1403 can carry it to another machine without the approval.
- **Conversation copy**: the CLI's own lines for one session, its separate tool results, and a checksum.
- **Accepted loss**: the sessions a user agreed to lose, each as it was at that moment.
- **Expired session entry**: the session's ID and expiry date, with no message text.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: One approval covers a clone. Ten new worktrees and a restart ask for no more.
- **SC-002**: Every synthetic message written after the permission, and saved within the retention period, is read back in order with its original wording, at both 90 and 180 days.
- **SC-003**: No synthetic removal deletes a conversation inside the worktree unless the user accepted the loss. The two limits `removal-keeps-last-evidence` accepts are the exceptions: a message written after the last check, and a folder no session start recorded.
- **SC-004**: No removal stops when every conversation it finds is outside the worktree, or comes from Bob Shell or an unsupported CLI.
- **SC-005**: No session with a missing or incomplete copy is listed as saved.
- **SC-006**: A conversation left unsaved by a removal is saved later without starting a session.
- **SC-007**: No synthetic message text appears in the state repository, the spec store, or a log.
- **SC-008**: The removal rule's tests run with no CLI reader, and each reader's tests run without the rule.
- **SC-009**: In measurements before and after the change, no session start takes more than 2 seconds longer, with a typical workload, a large backlog, or failed saves.
- **SC-010**: After repeated session starts or one save command, a large synthetic backlog has no conversation left unsaved and none listed as saved without a checked copy.

## Validation Strategy _(mandatory)_

- `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy` pass.
- `wfctl verify` passes, including the release note and import checks.
- Every test uses synthetic conversations. No test or walkthrough opens a real one.
- `uv run wfctl install-skills` runs, and the changed agent instructions are exercised.
- `uv run wfctl doctor` reports nothing new.
- `test-plan.md` lists the test for each requirement.

## Assumptions

- Pre-specify design context loaded from `design.md`. The evidence and the retention comparison are in `evidence-requirements.md`.
- FR-024 to FR-031 follow `removal-keeps-last-evidence`, and the permission and expiry requirements follow `conversation-copies-need-permission`. Both are amended for this scope and wait for the maintainer to accept them.
- Claude Code normally keeps conversations outside the worktree. `CLAUDE_CONFIG_DIR` can put them inside.
- A forked session keeps each message's original ID and time, and a line names its separate tool result file. Synthetic sessions check both before the code relies on them.
- Shortening the number of days applies to existing copies on the next run.

## Dependencies

- **#1406** owns copying conversations off the machine and recovering them on a second one. #1400 stays open until its own acceptance criteria are met.
- **#1038** revisits the 90-day default once it sets its observation window.
- **#1407** decides what subagent evidence the existing research needs, and whether to sample it, select it, or save all of it. It works with #1038, #1062, and #1155, and this delivery does none of that research.
- **#932** owns deleting a branch's saved state, and adds any check it needs first.
- **#1403** owns carrying preferences to another machine. This spec only keeps the number of days apart from the permission.
- **#1404** owns keeping any conversation file out of the state repository when a worktree is removed, whether it's an export or the CLI's own file. This delivery adds no filter of its own, and copying can't be turned on until #1404 ships. This spec tells users to export outside the worktree.

## Out of Scope

- Copying off the machine, choosing a destination, and recovering on a second machine, which #1406 covers.
- Everything under "Deferred".
- Importing earlier conversations.
- Saving and reading Bob Shell conversations, which is the next delivery and waits for a paid live check.
- Subagent conversations, which #1407 covers.
- Moving between a conversation and its reviews, measurements, or workflow records automatically. The branch and session ID are what a reader uses for now.
- Analysis tools, removing secrets, resuming a recovered session, and other CLIs.

## Clarifications

### Session 2026-12-26

- Q: Should a Codex or Copilot session stop a worktree removal? → A: No. Any unsupported CLI gets one short warning, and support doesn't extend beyond Claude Code and IBM Bob Shell.
- Q: What default number of days should a copy be kept? → A: 90, and the user can change it. #1038 revisits it once its observation window is set.
- Q: What must be true before a removal deletes a conversation kept inside the worktree? → A: Its session has ended and its final copy passed the check, or the user accepted the loss. A file that stopped changing doesn't show that a session ended.
- Q: Who decides the result of a removal, the CLI integration or wfctl? → A: One shared policy decides. Each integration only reports facts, and Unknown follows the existing uncertainty rule.
- Q: Which work covers a second machine? → A: A separate delivery under #1400, tracked in #1406.
- Q: How does a removal treat a session with no CLI recorded? → A: It warns and continues, since the rule applies only to a session wfctl recorded as a supported CLI. This follows the record, which the maintainer accepted.
- Q: Does this delivery wait for Bob Shell? → A: No. Claude Code ships first, a Bob Shell session only warns, and Bob Shell is the immediate follow-up. If this delivery isn't close to merging once the maintainer is logged in to Bob Shell, they revisit it.
- Q: What does a removal do when wfctl can't read a file it needs? → A: It warns if the conversation is outside the worktree. If it's inside, or its location is Unknown, it stops and asks for a retry.
- Q: Does a removal check a conversation inside the worktree that was recorded on another branch? → A: Yes. It checks every eligible conversation inside the worktree.
- Q: Does a fork keep the messages it shares with an original that expired? → A: Yes, until the fork expires.
- Q: How is a conversation linked to its reviews and measurements? → A: By branch and session ID, where they give a reliable match. Moving between them automatically is deferred.
- Q: Can a hold include subagent conversations? → A: Not in this delivery. #1407 covers them.
- Q: What happens to recorded conversations after copying is turned off? → A: The removal check still protects them. Releasing a hold needs the maintainer's approval.
- Q: How much time may saving add to a session start? → A: At most 2 seconds, as an upper bound and not a target. What's left stays listed and is retried, and the limit doesn't weaken the removal or state deletion checks.
- Q: What happens when wfctl can't read its own settings or permission? → A: It keeps the evidence and refuses destructive cleanup. It says what failed, how to restore it, and which cleanup is blocked, and independent work goes on where it's safe.
- Q: Which part of wfctl keeps a conversation file in a worktree out of the state repository? → A: #1404's, so #1400 doesn't repeat it.

### Session 2026-12-26, scope

These replace the earlier answers they disagree with.

- Q: Does the first delivery include holds, the check before a state deletion, and finding out whether a session is open? → A: No. The maintainer deferred all three.
- Q: What does a removal do with a conversation inside the worktree that has a complete copy? → A: It stops until the user moves the conversation out or accepts the loss. The same goes after copying is turned off.
- Q: Which shared messages does a fork keep? → A: The ones within the retention period when wfctl first saved the fork. Older ones go when the original's copy expires.
- Q: What happens to a message that waits unsaved past the retention period? → A: It's never copied.
