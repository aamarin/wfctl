# Feature Specification: Only the maintainer signs off on unreviewed commits

**Feature Branch**: `1232-maintainer-signs-unreviewed`  
**Created**: 2026-12-18  
**Status**: Draft  
**Input**: design.md for #1232, since no description was typed. Pre-specify design context loaded from the spec folder's `design.md`.

## Clarifications

### Session 2026-12-18

- Q: What does the agent see when it runs the removed `wfctl review agent-sign-off`? → A: wfctl's ordinary unknown-command error, with no message written for the removed command.
- Q: What happens to a `reviews/agent-sign-off.json` file an older wfctl left in the state folder? → A: wfctl leaves it in place and ignores it. Nothing deletes it or reports it.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An unattended run at the round cap stops for the maintainer (Priority: P1)

Under auto-approve, the agent runs review rounds until every review group that owes commits has used its rounds. Today, if the last reports are clean, the agent signs off on the commits nobody reviewed and opens the PR. After this change, the run stops at that point and asks the maintainer to choose: add rounds, open the next delivery, or sign off.

**Why this priority**: This is the decision the maintainer made on 2026-12-15. The agent wrote the commits, so accepting them without review means it grades its own work, and #1104 showed a clean last round doesn't cover the commits after it.

**Independent Test**: In a repository with auto-approve on, run each group to the cap with one commit after the last round, and check that no command lets the agent sign off, that `wfctl status --json` reports `attention`, and that the auto-continue Stop hook lets the stop through.

**Acceptance Scenarios**:

1. **Given** auto-approve is on, every owing group has used its rounds, the last reports are clean, and one commit is unreviewed, **When** the agent runs `wfctl review agent-sign-off --head H`, **Then** wfctl reports its ordinary unknown-command error and writes nothing to the state folder or the review notes.
2. **Given** the same state, **When** the agent runs `wfctl status --json`, **Then** it reports `attention` on the review step.
3. **Given** the same state, **When** the agent ends its turn, **Then** the auto-continue Stop hook lets the stop through and prints why.
4. **Given** the same state, **When** the agent runs `wfctl review start <group>`, **Then** wfctl refuses with the cap message an attended run sees: the delivery, the rounds used, the unreviewed commits, and the maintainer's three choices, with no line naming `agent-sign-off`.

---

### User Story 2 - An agent sign-off gets no PR past the guard or the review check (Priority: P1)

Older wfctl releases wrote the agent's sign-off in two places: a `reviews/agent-sign-off.json` file in the state folder, and a `signed off by auto-approve` review note. After this change, the worktree guard and the `review` check on GitHub both ignore them, so a commit that only an agent sign-off covers reads as unreviewed.

**Why this priority**: The agent can edit its branch and the state folder, and a stale sign-off left by an older wfctl would otherwise let a PR open with commits nobody approved. Both readers have to change together, or they disagree about the same PR.

**Independent Test**: Plant each form of the agent's sign-off on a branch with an unreviewed head, and check that the guard refuses `gh pr create` and `wfctl check reviews` exits 1 listing the commit.

**Acceptance Scenarios**:

1. **Given** `reviews/agent-sign-off.json` names the head and a group owes the head, **When** the agent runs `gh pr create`, **Then** the guard refuses and lists the commit.
2. **Given** the only note covering the head is `signed off by auto-approve`, **When** the agent runs `gh pr create`, **Then** the guard refuses and lists the commit.
3. **Given** the same note, **When** `wfctl check reviews` runs, **Then** it exits 1, lists the commit as unreviewed, and prints no line about auto-approve's sign-off.
4. **Given** a malformed or unreadable `reviews/agent-sign-off.json`, **When** the guard runs, **Then** it ignores the file rather than reading or failing on it.

---

### User Story 3 - The maintainer's choice lets the run go on (Priority: P2)

Once the maintainer chooses, the run continues with auto-approve still on. Added rounds and a new delivery accept no commit, so the agent runs the next round. A sign-off accepts the commits, so the run goes on to open the PR.

**Why this priority**: The stop is only useful if the run picks up afterward without the maintainer turning auto-approve off and on again.

**Independent Test**: From the capped state in story 1, have the maintainer sign off at the head, and check that the review step is done and the guard lets `gh pr create` through.

**Acceptance Scenarios**:

1. **Given** the capped state under auto-approve, **When** the maintainer runs `wfctl review sign-off --head H`, **Then** the review step is done and the guard lets `gh pr create` through.
2. **Given** the capped state, **When** the maintainer adds rounds or opens the next delivery, **Then** no commit reads as reviewed, and the agent runs the next round without asking.

---

### User Story 4 - Runs that never reach the cap don't change (Priority: P2)

A run where every group reviews every commit opens its PR with no new stop, and everything else auto-approve allows stays with the agent.

**Why this priority**: The change removes one decision from the agent. A new stop anywhere else would cost unattended runs time with no gain.

**Independent Test**: Under auto-approve, note every group at the head and check that review is done with no `attention`, and rerun the existing tests for the agent's other decisions.

**Acceptance Scenarios**:

1. **Given** auto-approve is on and every group has reviewed the head, **When** the agent runs `wfctl status --json`, **Then** review is done and `attention` is null.
2. **Given** auto-approve is on and a group has rounds left, **When** the agent runs `wfctl review start <group>`, **Then** the round starts without asking.
3. **Given** auto-approve is on, **When** the agent accepts its own branch's records or runs a plain `wfctl review authorize`, **Then** both behave as they do today.

---

### User Story 5 - The skills tell the agent to stop, not sign off (Priority: P3)

The shipped skills no longer tell the agent to run `wfctl review agent-sign-off` or to sign off at the cap. They tell it to stop and ask the maintainer, and `wfctl check-body` no longer asks a PR body to name an agent sign-off.

**Why this priority**: The code enforces the rule, so stale skill text can't get a PR through. It would still send the agent to a command that no longer exists.

**Independent Test**: Search the shipped skills for `agent-sign-off` and for an instruction to sign off at the cap, and run `wfctl check-body` on a branch whose state still holds an agent sign-off file.

**Acceptance Scenarios**:

1. **Given** the shipped skills, **When** they're searched, **Then** no file under `wfctl/agents/` names `agent-sign-off` or tells the agent to sign off at the round cap.
2. **Given** a branch whose state holds an agent sign-off file, **When** `wfctl check-body` reads a PR body that doesn't name it, **Then** it reports no finding about it.
3. **Given** a live run under auto-approve that reaches the cap with a fix commit after the last round, **When** the agent follows the installed skills, **Then** it stops and puts the three choices to the maintainer.

### Edge Cases

- If an older installed wfctl still counts the agent's note on one machine, the local guard may let `gh pr create` through there. The `review` check runs the trunk's wfctl, so the PR still fails until the maintainer signs off.
- If the agent edits the state folder to fake a person's sign-off, the local guard can't tell. The `review` check reads only the review notes on origin, so the PR still fails.
- If a branch already carries an agent sign-off note when this merges, its PR needs the maintainer's sign-off. No PR was open on 2026-12-18.
- `wfctl measure` still reports agent sign-offs that earlier event logs recorded, since it reads the event log rather than the notes.
- Until this change merges to `main`, the `review` check on GitHub still applies the old rule, since CI runs the trunk's wfctl.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST NOT offer the agent any command that accepts unreviewed commits. `wfctl review agent-sign-off` is removed.
- **FR-002**: The worktree guard MUST NOT count `reviews/agent-sign-off.json` or a `signed off by auto-approve` note as covering a commit, whether the file is valid, malformed, or unreadable. wfctl leaves an existing file in place and doesn't report it.
- **FR-003**: `wfctl check reviews` MUST NOT count a `signed off by auto-approve` note as covering a commit, and MUST list such a commit as unreviewed.
- **FR-004**: Under auto-approve, when every group that owes commits has used its rounds, `wfctl status` MUST show the review step `in_progress` and report `attention`, the same as an attended run.
- **FR-005**: The auto-continue Stop hook MUST let the stop through in the FR-004 state.
- **FR-006**: Under auto-approve at the cap, `wfctl review start` MUST print the same cap message an attended run sees, naming the delivery, the rounds used, the unreviewed commits, and the maintainer's three choices, and MUST NOT name `agent-sign-off`.
- **FR-007**: A maintainer's `wfctl review sign-off` MUST end the hold and let the run go on to the PR with auto-approve still on.
- **FR-008**: Adding rounds or opening the next delivery MUST accept no commit, as on `main` today.
- **FR-009**: Auto-approve MUST keep every other decision the agent makes today, including running a group with rounds left, fixing findings, filing issues, and accepting its own branch's records.
- **FR-010**: `wfctl check-body` MUST NOT ask a PR body to name an agent sign-off.
- **FR-011**: No shipped skill MAY tell the agent to run `wfctl review agent-sign-off` or to sign off at the round cap. The skills tell it to stop and ask the maintainer instead.
- **FR-012**: The worktree guard MUST keep refusing `wfctl review sign-off` in Claude Code's auto mode.
- **FR-013**: The branch MUST commit a release note, `changes/1232.change.md`, since an existing user notices the run stopping at the cap.

## Key Entities _(include if feature involves data)_

- **Agent sign-off file**: `reviews/agent-sign-off.json` in the branch's state folder, written by older wfctl releases. After this change, nothing reads, deletes, or reports it.
- **Agent sign-off note**: a review note reading `signed off by auto-approve`, written by older releases under `refs/notes/wfctl-review`. After this change, no reader counts it.
- **Person sign-off note**: a review note reading `signed off by a person`, written by `wfctl review sign-off`. It stays the only way to accept unreviewed commits.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In every tested state where an agent sign-off is the only cover for a commit, 0 of 3 readers (the worktree guard, `wfctl status`, and the `review` check) treat the commit as reviewed.
- **SC-002**: An unattended run that reaches the cap with unreviewed commits stops in 1 turn and names all 3 of the maintainer's choices.
- **SC-003**: An unattended run whose every commit is reviewed reaches the PR with 0 new stops.
- **SC-004**: 0 shipped skill files name `agent-sign-off`.

## Validation Strategy _(mandatory)_

- Every case in the test plan's `Cases` table passes. The cases it marks `Fails before: yes` are committed failing before the code that makes them pass, and the reused cases pass with only the edits their rows name. The test plan's table is the one list of cases.
- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass.
- `uv run wfctl install-skills` followed by the live walkthrough in C16, in a scratch repository with `review.rounds` set to 1.
- `wfctl arch context` shows `maintainer-signs-unreviewed-commits` accepted and `agent-signs-off-at-round-cap` superseded (C20).

## Assumptions

- Pre-specify design context loaded from the spec folder's `design.md`.
- `wfctl status` already sets `attention` from a capped review assessment with an approval, as it does attended. The plan checks this against `wfctl/attention`.
- The auto-continue Stop hook already lets a stop through when `attention` is set, with no special case for the cap.
- Tests that exercise the removed path are deleted or inverted rather than kept.
- No other repository depends on the agent's sign-off to finish unattended runs.

## Out of Scope

- How many rounds a delivery gets, or how the maintainer adds more (#1207).
- Plan reviews and `wfctl step sign-off` (#1224, #100).
- The `review` check staying green after more review is authorized without a new commit (#1250).
- #1059's checks on the agent's sign-off, which have nothing left to check. Closing it is the maintainer's call.
