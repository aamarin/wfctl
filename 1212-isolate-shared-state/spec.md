# Feature Specification: Isolate shared state

**Feature Branch**: `1212-isolate-shared-state`
**Created**: 2026-12-15
**Status**: Draft
**Input**: `design.md`, since no description was typed, and issue #1212

wfctl keeps each branch's approvals, reviews, and handoff in a state folder. By
default, every branch has its own. If `WFCTL_STATE_DIR` is set, every branch uses
the same one, so an approval for one branch applies to all of them. A similar
problem happens in the default setup: a new branch that reuses a deleted branch's
name gets that branch's approvals. With this change, an approval counts only for
the branch it was given to.

## Clarifications

### Session 2026-12-15

- Q: When a new branch reuses a deleted branch's name, does it also lose the old branch's handoff, events, and review history? → A: No. Only auto-approve and a sign-off's extra rounds are tied to the branch ID.
- Q: Does a sign-off at the top of a shared folder still cover its commits after the upgrade? → A: No. It counts for no branch. Only a sign-off in the branch's own folder covers its commits without a branch ID.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Branches sharing a folder stay apart (Priority: P1)

A user sets `WFCTL_STATE_DIR` so that wfctl keeps its state in one place, then
works on two branches. Each branch has its own approvals, reviews, verify result,
and handoff.

**Why this priority**: Currently, auto-approve for one branch removes the checks
on every other branch in the folder.

**Independent Test**: Share one folder between two worktrees, give one branch an
approval, and check that the other has none.

**Acceptance Scenarios**:

1. **Given** `11-aaa` and `22-bbb` share a folder, **When** the user turns on auto-approve for `11-aaa`, **Then** it stays off for `22-bbb`.
2. **Given** `11-aaa` and `22-bbb` share a folder, **When** the user signs off on `11-aaa`, **Then** every commit on `22-bbb` still needs a review.
3. **Given** both branches are at the same commit, **When** verify passes on `11-aaa`, **Then** `22-bbb` still needs its own pass.
4. **Given** `11-aaa` has run a code review, **When** `22-bbb` starts its first one, **Then** it's round 1 of 4, and its reviewers see only its own history.
5. **Given** `11-aaa` is waiting for its own session to stop, **When** a session stops on `22-bbb`, **Then** the pane for `11-aaa` isn't cleared.
6. **Given** a session on `11-aaa` left a handoff, **When** a session starts on `22-bbb`, **Then** it doesn't get that handoff.

---

### User Story 2 - A reused branch name starts with no approvals (Priority: P1)

A user deletes a branch that had auto-approve on, and someone later creates
another branch with the same name. The new branch starts with no approvals, with
or without a shared folder.

**Why this priority**: This happens in the default setup. In this repository, 85
deleted branches still have auto-approve saved as on.

**Independent Test**: Turn on auto-approve, delete the branch, create it again,
and check that auto-approve is off.

**Acceptance Scenarios**:

1. **Given** `11-aaa` had auto-approve on and was deleted, **When** a new `11-aaa` is created, **Then** auto-approve is off for it.
2. **Given** `11-aaa` had auto-approve on and was deleted, **When** `22-bbb` is renamed to `11-aaa`, **Then** auto-approve is off for it.
3. **Given** `11-aaa` used 4 of 4 rounds, got a sign-off, and was deleted, **When** a new `11-aaa` starts a review, **Then** wfctl refuses it at the cap.
4. **Given** a branch has auto-approve on and extra rounds from a sign-off, **When** the user restarts the session, rebases, or removes and adds the worktree again, **Then** the branch keeps both.

---

### User Story 3 - Used review rounds stay used (Priority: P1)

A branch that has used its review rounds can't get them back by changing its name
or upgrading wfctl.

**Why this priority**: The cap stops an agent's review loop. Separating the
folders without this would reset the count on a rename.

**Independent Test**: Use 4 of 4 rounds in a shared folder, rename the branch, and
check that wfctl refuses round 5.

**Acceptance Scenarios**:

1. **Given** `11-aaa` used 4 of 4 rounds, **When** it's renamed to `11-bbb`, **Then** wfctl refuses round 5, with `WFCTL_STATE_DIR` set or unset.
2. **Given** `11-aaa` used 4 of 4 rounds in a shared folder, **When** the user restarts the session or rebases, **Then** wfctl still refuses round 5.
3. **Given** `11-aaa` used 1 round, **When** `11-bbb` starts a review on the same issue, **Then** it's round 2 of 4.
4. **Given** a worktree branch in a shared folder, **When** it's renamed to `scratch`, **Then** wfctl refuses a review, since the name has no issue.

---

### User Story 4 - Upgrading keeps old state and trusts none of it (Priority: P2)

A user who already shares a folder upgrades wfctl. The old files stay where they
are, and wfctl tells the user about them.

**Why this priority**: Old files mostly don't name a branch, so wfctl can't tell
whose approvals they hold. Few people share a folder today.

**Independent Test**: Put approvals and 4 review rounds from an older wfctl at the
top of a shared folder, then check what each command says and that the files don't
change.

**Acceptance Scenarios**:

1. **Given** an old approval, sign-off, or verify result at the top of the folder, **When** wfctl runs on any branch, **Then** it counts for none.
2. **Given** 4 old code rounds at the top of the folder, **When** a branch on any issue starts a code review, **Then** wfctl refuses it, says the rounds name no branch, and gives their path.
3. **Given** only old rounds reached the cap, **When** the agent tries to sign off under auto-approve, **Then** wfctl refuses and leaves it to the user.
4. **Given** old files in the folder, **When** the user runs `wfctl start` or `wfctl doctor`, **Then** a line names them, and `doctor` doesn't fail because of it.
5. **Given** auto-approve was on before the upgrade, **When** the user turns it on again, **Then** it counts for that branch.

---

### User Story 5 - Measurements say what they can't confirm (Priority: P3)

A maintainer measures a branch whose folder was shared. The measurement says when
it holds something that might belong to another branch.

**Why this priority**: A wrong measurement misleads later decisions but grants
nothing.

**Independent Test**: Measure a branch whose folder holds an event that names no
branch, and check that the result is marked as uncertain.

**Acceptance Scenarios**:

1. **Given** a measurement holds an event or a review run that wfctl can't tie to the branch, **When** the user runs `wfctl measure`, **Then** it's marked as uncertain.
2. **Given** old events that name `11-aaa`, **When** the user measures `11-aaa`, **Then** they're included, and they're left out for `22-bbb`.

### Edge Cases

- If the issue's count, the branch's own runs, and the old rounds differ, the
  largest one counts.
- If old rounds are at the cap, an issue opened after the upgrade starts at the
  cap too. The user signs off or moves the old files.
- If wfctl can't save the branch's ID, turning on auto-approve fails with the
  reason. A sign-off still covers its commits but opens no extra rounds.
- If a local branch is deleted and fetched again, its approvals have to be given
  again.
- If two repositories have the same folder name and branch name, they don't share
  auto-approve.
- If an old approval file isn't valid, wfctl treats it as no approval and doesn't
  crash.
- If `WFCTL_STATE_DIR` is set but empty, wfctl uses the default folder.
- If the user points `WFCTL_STATE_DIR` at a different folder or deletes the old
  rounds, the count starts again. The maintainer accepted this, since every commit
  still needs a review or a sign-off.

## Requirements _(mandatory)_

### Functional Requirements

**Keeping branches apart**

- **FR-001**: When `WFCTL_STATE_DIR` is set, wfctl MUST store each branch's state in `<folder>/<project>/<branch>`.
- **FR-002**: An approval, sign-off, review run, verify result, event, or handoff saved for one branch MUST have no effect on a branch with a different name.
- **FR-003**: A branch's first review, with no earlier rounds on its issue and no old rounds, MUST be round 1, and its reviewers MUST get only that branch's history.
- **FR-004**: A session stop on one branch MUST NOT clear another branch's pane.
- **FR-005**: `wfctl state-dir --branch` and the PR guard MUST use the named branch's folder when the variable is set.

**Approvals belong to one branch**

- **FR-006**: Auto-approve, and the extra rounds a sign-off opens, MUST count only for the branch they were given to, in the default setup and a shared folder. A branch that reuses a deleted branch's name is a different branch for these approvals. It still gets the old branch's handoff, events, and review history, as it does today.
- **FR-007**: An approval with no branch ID MUST NOT count. Turning auto-approve on again MUST replace it.
- **FR-008**: A restart, a rebase, or adding the worktree again MUST NOT end a branch's approvals. Auto-approve turned on when a worktree is created MUST count for its branch.
- **FR-009**: The agent's sign-off MUST refuse if the auto-approve grant belongs to an earlier branch with the same name.
- **FR-010**: A sign-off in the branch's own folder MUST cover its commits, with or without a branch ID. One at the top of a shared folder follows FR-016.
- **FR-011**: If wfctl can't save the branch's ID, `wfctl auto-approve on` MUST fail with the reason and leave the mode off. A sign-off MUST open no extra rounds and say so.
- **FR-012**: `wfctl auto-approve` and `wfctl status` MUST say when a saved approval doesn't count, and why.

**Review rounds**

- **FR-013**: wfctl MUST count review rounds for each issue, so a renamed or second branch on the issue keeps the count. A restart, a rebase, or an upgrade MUST NOT lower it.
- **FR-014**: In a worktree, wfctl MUST refuse a review on a branch that names no issue when the variable is set, as it does by default.
- **FR-015**: `wfctl review start` and `wfctl status` MUST report the same count.

**State from before the upgrade**

- **FR-016**: An approval, sign-off, or verify result at the top of a shared folder MUST count for no branch.
- **FR-017**: A group's round count on any issue MUST NOT be lower than the number of old rounds saved for that group. At the cap, the message MUST say that the old rounds name no branch and give their path.
- **FR-018**: wfctl MUST NOT move, change, or delete state at the top of a shared folder.
- **FR-019**: The agent's sign-off MUST refuse if only old rounds reached the cap.
- **FR-020**: `wfctl start` and `wfctl doctor` MUST name the old state and say that it grants nothing. `doctor` MUST NOT fail because of it.
- **FR-021**: A branch's new run numbers MUST continue after the old ones, so a new run never replaces an old one in a stored measurement.

**Measurement and the default setup**

- **FR-022**: `wfctl measure` MUST mark a measurement as uncertain if it holds an event or a review run that wfctl can't tie to the branch.
- **FR-023**: `wfctl measure` MUST include old events that name the branch and leave out those that name another.
- **FR-024**: Apart from FR-006 to FR-012, the default setup MUST behave as it does today.
- **FR-025**: The release note and the docs MUST tell users to turn auto-approve on again after upgrading, and that an old sign-off no longer opens extra rounds. For a shared folder, they MUST also say to sign off and verify again.

## Key Entities

- **Branch state**: what wfctl keeps for one branch, such as its approvals, review runs, verify result, events, and handoff.
- **Branch ID**: a value that tells a branch apart from an earlier one with the same name. It's deleted with the branch.
- **Approval**: auto-approve, or the extra rounds a sign-off opens. Each one carries the branch's ID.
- **Round count**: how many review rounds each group has used on an issue, shared by the issue's branches.
- **Old state**: files that an older wfctl saved at the top of a shared folder. Most don't name a branch.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In two real worktrees sharing one folder, auto-approve, a sign-off, review history, a verify result, a session restart, and a measurement on one branch change nothing on the other.
- **SC-002**: A new branch that reuses a deleted branch's name starts with 0 approvals, in the default setup and a shared folder.
- **SC-003**: A branch at 4 of 4 rounds is still refused after each of a rename on the same issue, a restart, a rebase, and an upgrade.
- **SC-004**: After the upgrade, every file at the top of a shared folder has the same name and contents as before.
- **SC-005**: A user turns auto-approve on once for each branch after upgrading, and a restart or a rebase never asks for it again.

## Validation Strategy _(mandatory)_

- Commit a failing test first for each behavior that changes, as the testing
  policy requires. `test-plan.md` lists each one.
- Run `uv run wfctl verify` on the committed code. It runs the test suite, ruff,
  mypy, the release note check, and the import check.
- Follow the live check in #1212 in two real worktrees that share an isolated
  folder, and put the output in the PR.
- Sort each test that a rough version of this change broke into a fixture change
  or a regression, and list both counts in the PR.
- Rerun the round tests from #1207 if it merges first.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- Few people share a folder today, so signing off and verifying again after the
  upgrade affects few users.
- #1207 covers how rounds are counted for a delivery, how the maintainer adds
  rounds, and a branch renamed to another issue's number. `wfctl review
  authorize` still refuses while `WFCTL_STATE_DIR` is set.
- The uncertain marking in `wfctl measure` is written after #1199 and #1182, since
  they change the same code.
