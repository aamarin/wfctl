# Feature Specification: Review rounds per delivery

**Feature Branch**: `1207-review-rounds-per-delivery`
**Created**: 2026-12-15
**Status**: Draft
**Input**: The approved `design.md` for issue #1207

A delivery is a piece of work on an issue that the maintainer authorized. Each
delivery has its own budget of review rounds. For example, #1079 used 8 rounds on
its first delivery, and its second one starts at 0 of 4.

The cap is the number of rounds each review group gets, 4 by default. A review
group is a set of reviewers with one focus, such as security or code.

## Clarifications

### Session 2026-12-15

- No critical ambiguities detected. The scan added two edge cases that the accepted records already settle: rounds added while two branches share a delivery, and a delivery opened while rounds are left.
- Q: Does a sign-off of only the first review group end the added rounds? → A: No, they stay. That sign-off covers only that group (maintainer, 2026-12-15, from the plan review).
- Q: May the new review note lines name the issue? → A: Yes (maintainer, 2026-12-15, from the plan review).
- Q: Does a branch renamed to another issue's number keep its used rounds? → A: Yes. A new branch made under another issue's number on the same commits stays an accepted gap (maintainer, 2026-12-15).

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Open the next delivery (Priority: P1)

The maintainer opens another delivery for an issue whose first one used its
rounds. Every review group can then review the new work from round 1.

**Why this priority**: This is the problem #1079 hit. Its second branch was at the
cap before its first review.

**Independent Test**: Use 8 rounds on one issue, open delivery 2, and start a
review on a new branch.

**Acceptance Scenarios**:

1. **Given** an issue whose first delivery used 8 rounds, **When** the maintainer opens delivery 2 and a review starts, **Then** it's round 1 of 4.
2. **Given** an issue that was reviewed before this change, **When** the maintainer opens delivery 2, **Then** the earlier rounds stay with delivery 1.
3. **Given** delivery 2 is open, **When** someone asks to open delivery 2 or delivery 4, **Then** wfctl refuses and names delivery 3 as the next one.
4. **Given** a new delivery and unreviewed commits, **When** the agent tries to open a PR, **Then** the guard still refuses.

---

### User Story 2 - Keep the count within a delivery (Priority: P1)

An agent that restarts, rebases, renames its branch, or creates another branch for
the issue keeps the delivery's count.

**Why this priority**: The cap stops an unattended review loop. If a new branch
reset the count, the cap would stop nothing.

**Independent Test**: Reach the cap, then do each of the four and start a review.

**Acceptance Scenarios**:

1. **Given** a group at 4 of 4, **When** the session restarts, or the branch is rebased or renamed, **Then** the next review is refused.
2. **Given** a group at 4 of 4, **When** a second branch for the same issue starts a review, **Then** it's refused.
3. **Given** delivery 1's PR merged, **When** a new branch for the issue starts a review, **Then** it uses delivery 1's count.
4. **Given** a delivery record that's missing or unreadable, or a round count that dropped, **When** a review starts, **Then** wfctl refuses and names the file.
5. **Given** a group at 4 of 4, **When** the branch is renamed or copied to another issue's number, **Then** the next review there is refused at 4 of 4.
6. **Given** that renamed branch, **When** the maintainer signs off or opens a delivery from it, **Then** the group is at 0 of 4.

---

### User Story 3 - Add rounds to the current delivery (Priority: P1)

The maintainer allows a chosen number of extra rounds without approving any
commit.

**Why this priority**: Today, the only way to get another review also lets the
unreviewed commits merge.

**Independent Test**: Reach 4 of 4, add 2 rounds, run both, and check the next
one is refused.

**Acceptance Scenarios**:

1. **Given** a group at 4 of 4, **When** the maintainer adds 2 rounds, **Then** it's at 4 of 6, and every earlier run is unchanged.
2. **Given** 2 added rounds, **When** both are used, **Then** the next review is refused.
3. **Given** added rounds, **When** the maintainer signs off, **Then** each group has the cap's number of rounds and the added ones no longer apply.
4. **Given** added rounds and unreviewed commits, **When** the agent tries to open a PR, **Then** the guard still refuses.
5. **Given** delivery 2 is open, **When** someone adds rounds to delivery 1, **Then** wfctl refuses.

---

### User Story 4 - Only a person authorizes (Priority: P1)

The maintainer approves each authorization. An agent can ask for one and can't
grant it, with auto-approve on or off.

**Why this priority**: An agent that can grant itself rounds has no cap.

**Independent Test**: Run each form in the threat model through the guard.

**Acceptance Scenarios**:

1. **Given** Claude Code's default mode, **When** the agent runs the plain command with a quoted reason, **Then** Claude Code asks the user first.
2. **Given** auto mode, a wrapper, or the branch's own copy of wfctl, **When** the agent runs the command, **Then** the guard refuses it.
3. **Given** wfctl's auto-approve is on, **When** the agent runs the command, **Then** the user is still asked.

---

### User Story 5 - Every check agrees (Priority: P2)

The local review, the status screen, the agent's sign-off, and the `review` check
on GitHub use the same delivery and the same limit.

**Why this priority**: A disagreement sends the agent back to a step that refuses
it, or fails a PR the local check passed.

**Independent Test**: Compare all four on an issue with two deliveries.

**Acceptance Scenarios**:

1. **Given** a delivery allowed 6 rounds with 4 used, **When** the agent asks to sign off, **Then** both the local command and GitHub refuse it.
2. **Given** the same delivery with 6 used and no blocker, **When** the agent signs off under auto-approve, **Then** GitHub counts it.
3. **Given** review notes whose lines were sorted by a merge, **When** GitHub reads them, **Then** it finds the same delivery and limit.

---

### User Story 6 - See how often more review was needed (Priority: P3)

The maintainer reads each authorization in the branch's measurement.

**Why this priority**: The maintainer asked for this to decide later whether the
cap is right. Reviews work without it.

**Independent Test**: Open a delivery, add rounds, and read the measurement.

**Acceptance Scenarios**:

1. **Given** a new delivery and added rounds, **When** the maintainer measures the branch, **Then** each one shows its delivery, rounds, reason, and time.

### Edge Cases

- If two branches start a review at the same moment, each one uses its own round.
- If a delivery opens while a review starts, the round belongs to exactly one
  delivery.
- If two branches share a delivery, both can use the added rounds. A sign-off on
  one branch ends them for that branch only.
- If the open delivery has rounds left, the maintainer can still open the next one.
  The unused rounds don't carry over.
- If the cap is 0, both authorize commands refuse, since review is turned off.
- If the branch names no issue, both authorize commands refuse. A release branch's
  sign-off works as it does today.
- If `WFCTL_STATE_DIR` is set, both authorize commands refuse, and rounds are
  counted as they are today.
- If the maintainer adds 2 rounds twice on one commit, the group gets 4.
- If a branch is rebased after rounds were added, GitHub still requires them.
- If the note can't be sent, wfctl says so and names the command that sends it. If
  it can't be written, wfctl says that the next completed round or the agent's
  sign-off writes it. The authorization still applies locally.
- If the maintainer signs off on only the first review group, the added rounds stay.
- If a branch is stacked on another issue's branch, GitHub uses only its own
  issue's delivery and added rounds.
- If a delivery opens while a review is running, that round stays in the delivery
  it started in.
- If the delivery changes while the maintainer is confirming an authorization,
  wfctl checks it again and refuses one that no longer fits.
- If a branch is renamed before any review ran, nothing changes.
- If a branch is renamed and later renamed back, no round is counted twice or lost.
- If a renamed branch's new issue already has rounds, both count on that branch. The
  issue's other branches aren't charged for the earlier ones.
- If a branch is renamed to a name with no issue, its earlier rounds still count. The same
  is true of rounds it ran under a name with no issue.
- If a renamed branch opens a delivery and another branch opens the next one, the earlier
  rounds stay ended.
- If one branch is copied twice, opening a delivery from one copy ends the earlier rounds
  only there.
- If git can't read a branch's earlier names, a person's sign-off still covers the commits.
- If a new branch is made under another issue's number on the same commits, it uses
  that issue's count. The same is true when the reflog was deleted, turned off, or
  expired. The record accepts these.

## Requirements _(mandatory)_

### Functional Requirements

**Deliveries**

- **FR-001**: wfctl MUST number an issue's deliveries from 1 and keep exactly one open.
- **FR-002**: wfctl MUST open delivery 1 when the issue's first review round starts, with no command.
- **FR-003**: wfctl MUST treat the rounds an issue used before this change as delivery 1, including when the maintainer opens delivery 2 before any new round.
- **FR-004**: `wfctl review authorize delivery <number> --reason <text>` MUST open the next delivery and refuse any other number.
- **FR-005**: A restart, a rebase, a rename, a second branch, a merge, or a wfctl upgrade MUST NOT open a delivery or lower a count.
- **FR-028**: When a branch is renamed or copied to a name with another issue, or none, wfctl MUST count the rounds it ran under its earlier names on that branch, until a person signs off there for every group or opens a delivery from it.
- **FR-029**: The agent's sign-off MUST refuse while the branch has a run under an earlier name that no person's sign-off followed.

**Added rounds**

- **FR-006**: `wfctl review authorize rounds <count> --delivery <number> --reason <text>` MUST add that many rounds for every group in the open delivery, and refuse any other delivery.
- **FR-007**: The count MUST be a whole number of 1 or more, with no default.
- **FR-008**: Adding rounds MUST raise the limit and leave the rounds used, past runs, and their reports unchanged.
- **FR-009**: Added rounds MUST last until the next delivery, or the branch's next sign-off by a person that covers every group. A sign-off of only the first review group MUST NOT end them.

**Who can authorize**

- **FR-010**: Each authorize command MUST need a person's approval, at Claude Code's prompt or at a terminal. Auto-approve MUST NOT replace it.
- **FR-011**: The worktree guard MUST refuse every authorize form that `delivery-rounds-follow-branch.md` lists under "Must keep catching", and let through every one under "Must let through".
- **FR-012**: Each authorize command MUST refuse with no reason or a placeholder reason, with a cap of 0, on a branch that names no issue, and while `WFCTL_STATE_DIR` is set.
- **FR-013**: An authorization MUST NOT mark a commit as reviewed or signed off, locally or on GitHub.

**Counting**

- **FR-014**: A group's rounds MUST count from the later of the open delivery's start and the branch's latest sign-off by a person that covers every group.
- **FR-015**: `wfctl review start` MUST refuse when the delivery record is missing after a round named a delivery, when it's unreadable, or when the count is below the delivery's start. The refusal MUST name the file and say how to restore it.
- **FR-016**: `wfctl review start`, `wfctl status`, and `wfctl review agent-sign-off` MUST give the same rounds and limit for every group.
- **FR-017**: The refusal at the cap MUST name the delivery, its rounds used and limit, and how many of them ran on this branch, including under an earlier name. It MUST offer adding rounds and signing off as separate choices. For a group marked to run first, it MUST offer only that group's sign-off, as it does today.

**GitHub**

- **FR-018**: Each completed round MUST add a review note line naming its issue, group, and the delivery the round started in, beside the line wfctl writes today.
- **FR-019**: Each authorization MUST have its own number in the review notes. wfctl MUST write the ones that still apply again with each completed round and before the agent's sign-off.
- **FR-020**: The `review` check MUST count the agent's sign-off only when every owing group has at least the cap plus the added rounds in the current delivery since the person's latest sign-off. It MUST use only the lines that name the issue the sign-off names.
- **FR-027**: An authorization MUST NOT let the agent sign off a second time, or hide a blocker that its sign-off would otherwise refuse.
- **FR-021**: The order of the lines in a note MUST NOT change the delivery or the added rounds the check finds.
- **FR-022**: The `review` check MUST read a round with no delivery line as delivery 1.

**Sign-off and records**

- **FR-023**: `wfctl review sign-off` MUST cover commits and give rounds as it does today, including on a release branch.
- **FR-024**: wfctl MUST log each authorization with its delivery, added rounds, reason, how a person approved it, and each group's count at the time.
- **FR-025**: `wfctl measure` MUST report each authorization with its delivery, added rounds, reason, time, and how a person approved it.
- **FR-026**: `THREAT_MODEL.md`, the command reference, and the review skill MUST describe deliveries and the two authorize commands.

## Key Entities _(include if feature involves data)_

- **Delivery**: A numbered piece of work on one issue. It holds when it opened and
  each group's round count at that time.
- **Authorization**: The maintainer's decision to open a delivery or add rounds. It
  has a number that's unique in the issue, the delivery, the rounds, a reason, and
  a time.
- **Round**: One run of one review group. It belongs to one delivery and one
  branch.
- **Sign-off**: The maintainer's approval of commits that no review covered. It
  also starts each group's count again on that branch.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: After 8 rounds on one delivery, the first review of the next one is round 1 of 4.
- **SC-002**: A restart, rebase, rename, copy, second branch for the issue, or wfctl upgrade adds 0 rounds.
- **SC-003**: Every refused form in the accepted threat model is refused, and every allowed form is let through.
- **SC-004**: The four checks agree at every count from 0 to the limit on an issue with two deliveries.
- **SC-005**: No authorization lets a PR open with an unreviewed commit.
- **SC-006**: Each authorization appears once in the branch's measurement, with its reason.

## Validation Strategy _(mandatory)_

- Write each failing test before its code, as `testing-policy.md` requires.
- Run `uv run wfctl verify` once on committed code before the PR.
- Run `uv run wfctl install-skills` and follow the changed review skill, since the
  tests don't show that its instructions work.
- Run `uv run wfctl doctor`.
- In Claude Code's default mode, run the plain authorize command and confirm that
  it asks.
- Run `wfctl measure` and report its figures in the PR.

## Assumptions

- Pre-specify design context loaded from `specs/1207-review-rounds-per-delivery/design.md`.
- At a terminal, the command asks the person to type the delivery number, the way
  a sign-off asks for the commit.
- There's no upper limit on added rounds, since the maintainer chooses the count.
- Nobody runs an older wfctl on an issue after its first authorization.

## Out of Scope

- Isolating a state folder that branches share, and reused branch names (#1212).
- A new branch made under another issue's number on the same commits.
- The size of the cap, the number of reviewers, and review depth (#873).
- Deciding whether a scope change is allowed (#1183).
- Closing #983, which the maintainer decides.
