# Feature Specification: Auto-approve signs off once the round cap ends the review

**Feature Branch**: `905-auto-sign-off-after-round-cap`
**Created**: 2026-12-04
**Status**: Draft
**Input**: `design.md` in this folder, and the accepted record `docs/architecture/agent-signs-off-at-round-cap.md`

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An unattended run reaches the PR after the last round (Priority: P1)

The user turns auto-approve on and leaves the agent to finish a branch. Each review group runs up to the trunk's round cap, 4 by default, and the agent fixes what each round finds. Once every group that still owes commits has used its rounds and the last round found no blocker, the agent files an issue for each verified finding it didn't fix, asks wfctl to sign off, and goes on to open the PR. The user reviews the agent's sign-off and the filed issues at the PR.

**Why this priority**: This is the stop the issue removes. Without it, almost every unattended branch that reaches the cap waits locally for the user, who then signs off without new information.

**Independent Test**: On a scratch branch with auto-approve granted and a trunk cap of 2, run two complete rounds of each group with no blocker, then run `wfctl review agent-sign-off --head <tip>`. It signs off, the worktree guard then lets `gh pr create` through, and `wfctl check reviews` passes.

**Acceptance Scenarios**:

1. **Given** auto-approve is on with a grant, the trunk sets no `review.rounds`, and security and code have each run 4 rounds with no blocker in the last, **When** the agent runs `wfctl review agent-sign-off --head <tip>`, **Then** wfctl signs off on the tip, records it as auto-approve's, and adds `signed off by auto-approve` to the tip's review note.
2. **Given** that sign-off, **When** the worktree guard checks `gh pr create`, **Then** it finds no unreviewed commit.
3. **Given** that sign-off and its note on `origin`, **When** the `review` job runs `wfctl check reviews`, **Then** it passes and says the commits are covered by auto-approve's sign-off, not a person's.

---

### User Story 2 - A failed check says what happens next (Priority: P1)

When any check fails, wfctl refuses the sign-off, writes nothing, and names the check and what comes next, so the agent either keeps working or stops for the user.

**Why this priority**: The user asked that each failed check's outcome be explicit, and the safety of the change rests on these refusals.

**Independent Test**: Run the command once per failing condition and read the refusal.

**Acceptance Scenarios**:

1. **Given** auto-approve is off, **When** the agent runs the command, **Then** it refuses and says the user signs off.
2. **Given** `mode.json` says on and the event log has no grant as its newest mode event, **When** the agent runs the command, **Then** it refuses and says the user grants auto-approve or signs off.
3. **Given** the trunk sets `review.rounds` to 0, **When** the agent runs the command, **Then** it refuses and says every change needs the user's sign-off.
4. **Given** code owes commits and has run 2 of 4 rounds since the latest sign-off, **When** the agent runs the command, **Then** it refuses and says to run code's next round.
5. **Given** the last code round has a report with a `BLOCKER` line, or the last security round has a report with any `Severity:` line, whether or not that group still owes commits, **When** the agent runs the command, **Then** it refuses, says the run stops for the user, and names the group and reviewer, whether or not a later commit fixed it.
6. **Given** the trunk marks a first group that hasn't reviewed the branch, **When** the agent runs the command, **Then** it refuses and says to run that group.
7. **Given** `--head` names a commit other than the tip, **When** the agent runs the command, **Then** it refuses and names the tip.
8. **Given** an agent sign-off already stands since the latest person's sign-off, and a commit was added after it, **When** the agent runs the command again, **Then** it refuses and says the run stops for the user's sign-off.

---

### User Story 3 - The agent's sign-off can't stretch the review (Priority: P1)

An agent sign-off gives no group more rounds, a branch can't raise its own cap, and GitHub's review check recounts the rounds from the review notes, so a forged local count reaches no further than the PR.

**Why this priority**: These are the limits that keep the agent from looping through rounds and sign-offs, and from ending its own review early.

**Independent Test**: After an agent sign-off, run `wfctl review start code` on a new commit, and run `wfctl check reviews` on notes with fewer rounds than the cap.

**Acceptance Scenarios**:

1. **Given** an agent sign-off and a group at its cap, **When** the agent runs `wfctl review start <group>`, **Then** it refuses as it does today.
2. **Given** a person signs off after the agent, **When** the agent runs `wfctl review start <group>`, **Then** the group has the cap's number of rounds again.
3. **Given** the branch's `wfctl.json` sets `review.rounds` to 1 and the trunk sets none, **When** the agent runs the command after one round, **Then** it refuses, since the trunk's cap of 4 applies.
4. **Given** a note `signed off by auto-approve` on the tip, and code noted as reviewed on only 2 branch commits since the latest sign-off note, **When** `wfctl check reviews` runs with a cap of 4, **Then** it fails and lists code's unreviewed commits.
5. **Given** a note `signed off by auto-approve` and a trunk first group with no note on the branch, **When** `wfctl check reviews` runs, **Then** it fails and lists the first group as owing.

---

### User Story 4 - The agent files what it didn't fix, and stops on security (Priority: P2)

At the cap under auto-approve, the review skill tells the agent to file an issue for each verified finding it didn't fix, using the repository's issue template, and to link each one in the disposition table before running the sign-off. A blocker or any security finding in the last round stops the run instead.

**Why this priority**: Without the filing step, unfixed findings would vanish at the sign-off. It ranks below the command, since the skill text depends on it.

**Independent Test**: Install the skills and read the at-cap path in the review skill and `opening-a-change`. Each command and path named exists and agrees with the code.

**Acceptance Scenarios**:

1. **Given** auto-approve is on and `review start` refuses at the cap, **When** the agent follows the review skill, **Then** it files the unfixed non-security findings, links them, and runs `wfctl review agent-sign-off --head <sha>`.
2. **Given** a blocker or a security finding in the last round, **When** the agent follows the review skill, **Then** it stops and tells the user, and files nothing for the security finding.
3. **Given** auto-approve is off, **When** `review start` refuses at the cap, **Then** the skill asks the user for a sign-off, as today.

---

### User Story 5 - The PR names the agent's sign-off (Priority: P2)

A PR from a branch carrying an agent sign-off names it, the commit it covers, and the issues filed, so the user reviews that decision at the PR.

**Why this priority**: The PR is where the user's approval moved to, so a body that leaves the sign-off out hides it.

**Independent Test**: Run `wfctl check-body` on a body with and without the sign-off line on a branch with an agent sign-off.

**Acceptance Scenarios**:

1. **Given** the branch has an agent sign-off at `<sha>`, **When** `wfctl check-body` reads a body that doesn't name the sign-off and its short sha, **Then** it reports the missing line and says what to add.
2. **Given** a branch with no agent sign-off, **When** `wfctl check-body` runs, **Then** it reports nothing about sign-offs.

---

### Edge Cases

- A round that started and never completed counts against the cap locally, but leaves no note, so the recount in CI would be one round short. The local check refuses it first and stops for the user's sign-off.
- A round run twice on the same head leaves one note, which also reads one round short in CI and fails safe.
- Rounds started on another branch of the same issue, and a completed round whose note `review check` withheld, count locally but leave no note on this branch. The local recount (FR-020) refuses these before anything is written, so the local check and CI agree.
- If CI still refuses the agent's sign-off, the user signs off on the same commit with `wfctl review sign-off` (FR-017).
- A group that owes no commits isn't held to the cap. Only groups that still owe commits at the tip must have used their rounds.
- A malformed `reviews/agent-sign-off.json` reads as no agent sign-off, so the guard counts the commits as unreviewed, which fails safe.
- An older wfctl in CI reads the new note line as no sign-off, so the `review` job fails until this change merges.
- A rebase that drops the signed-off commit leaves it off the branch, so it covers nothing, the same as a person's sign-off.

## Clarifications

### Session 2026-12-04

- Q: If an owing group's latest round started and never completed, does the local check sign off and leave CI to refuse? → A: No. The local check refuses, says the round never completed, and stops for the user's sign-off, since CI would refuse the same sign-off and the user signs off either way. Basis: the record's Consequences, which says the user signs off in this case, and the failed-check list's rule that a check with no work left for the agent stops the run.
- Q: How does `check-body` know which issues the agent filed? → A: It doesn't. It checks that the body names the agent's sign-off and its short sha, and the review skill tells the agent to list the filed issues beside that line. Basis: wfctl can't tell a filed issue from any other issue number, and a list the agent passes to wfctl is the same self-report the body already carries.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The default `review.rounds` MUST be 4 when the trunk's `wfctl.json` doesn't set it. A repository that sets the key keeps its own value.
- **FR-002**: wfctl MUST read the cap from the trunk's `wfctl.json`, never the branch's, as before.
- **FR-003**: `wfctl review agent-sign-off --head <sha>` MUST sign off on the tip only when all six checks pass: auto-approve is on and the newest mode event is a grant; the trunk's cap is 1 or more; every group that owes commits at the tip has started the cap's number of rounds since the latest person's sign-off, and its latest round completed; no report in the latest completed round since the latest person's sign-off of any required group, owing or not, carries a blocker; no first group still owes its review; and `--head` names the tip.
- **FR-004**: A blocker MUST be a line in a report whose first word, ignoring decoration, is `BLOCKER`, or, in a report from the group named `security` or from any group whose skill is `reviewing-security`, any line that starts, ignoring decoration, with `Severity:`. Prose that mentions "blocker" elsewhere in a line MUST NOT count.
- **FR-005**: Each refusal MUST write nothing, exit 1, name the failed check, and say what happens next: run a group's next round, run the first group, retry with the tip, or stop for the user's sign-off (`wfctl review sign-off`).
- **FR-006**: A second agent sign-off MUST be refused while an earlier one stands since the latest person's sign-off.
- **FR-007**: The agent's sign-off MUST be stored apart from a person's, in `reviews/agent-sign-off.json`, holding the commit, the time, and the person's sign-off commit it followed or null.
- **FR-008**: The agent's sign-off MUST cover the commits under it for the worktree guard, `wfctl status`, and the review step, alongside any person's sign-off.
- **FR-009**: The agent's sign-off MUST NOT give any group more rounds. `wfctl review start` MUST count the window from the latest person's sign-off only.
- **FR-010**: The agent's sign-off MUST add `signed off by auto-approve` to the tip's review note and send the notes to `origin`, the way a person's sign-off does.
- **FR-011**: `wfctl check reviews` MUST count a `signed off by auto-approve` note only when every group that owes commits without it has a `reviewed by <group>` note on at least the trunk cap's number of distinct branch commits after the latest person's sign-off note below it, with no earlier `signed off by auto-approve` note since that person's sign-off, and, when the trunk marks a first group, that group has reviewed on the branch.
- **FR-012**: `wfctl check reviews` MUST say a passing branch's commits are covered by auto-approve's sign-off when that sign-off is what covers them, and MUST NOT describe it as a person's.
- **FR-013**: The worktree guard MUST leave `wfctl review agent-sign-off` alone in every permission mode, and no `ask` rule MUST name it. The guard MUST keep refusing `wfctl review sign-off` where it does today.
- **FR-014**: `wfctl check-body` MUST report a PR body that doesn't name the agent's sign-off and its short sha, when the branch has one.
- **FR-015**: The review skill and `opening-a-change` MUST tell the agent, under auto-approve when `review start` refuses at the cap, to file each verified non-security finding it didn't fix with the repository's issue template, link each issue in the disposition table, then run `wfctl review agent-sign-off --head <sha>`, and to stop for the user on a blocker or any security finding. Without auto-approve, they MUST keep asking the user for a sign-off.
- **FR-016**: The `--help` text and the refusals MUST name `wfctl review sign-off` as the person's way forward.
- **FR-017**: `wfctl review sign-off` MUST compute what it covers without the agent's sign-off, so a person can sign off on the same commit the agent signed off on and get a `signed off by a person` note there.
- **FR-018**: When the agent's sign-off already stands at the tip with the same person's sign-off behind it and its note is missing, running the command again MUST write the missing note and send it, rather than refuse.
- **FR-019**: The command MUST refuse, as `wfctl arch agent-accept` does, in a repository missing the `ask` rule for `wfctl auto-approve on`.
- **FR-020**: Before it writes anything, the command MUST run the same notes recount CI runs, over the local review notes with the tip as the candidate, and refuse, stopping for the user, when CI wouldn't count the sign-off.
- **FR-021**: Under auto-approve with a grant, `wfctl review start`'s refusal at the cap MUST name the agent's path (file the unfixed findings, then `wfctl review agent-sign-off --head <tip>`) instead of asking the user to sign off.

### Key Entities

- **Agent sign-off**: wfctl's sign-off under auto-approve, holding the signed-off commit, the time, and the person's sign-off it followed. It covers commits and opens no round window.
- **Review note line `signed off by auto-approve`**: what CI reads, counted only after its recount.
- **Round cap**: `review.rounds` on the trunk, default 4.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An unattended branch that reaches the cap with no blocker opens its PR with no local stop, in 100% of runs where every check passes.
- **SC-002**: Each of the 16 "must keep catching" rows in the record maps to a refusal or a CI failure covered by a test.
- **SC-003**: After an agent sign-off, a new commit leads to at most one more stop, the user's sign-off, never a second agent sign-off.
- **SC-004**: A PR from a branch with an agent sign-off names it in 100% of bodies `check-body` passes.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, through `wfctl verify`.
- New tests in `tests/test_review_cli.py`, `tests/test_review.py`, `tests/test_review_notes.py`, `tests/test_review_gate.py` or `tests/test_worktree_guard.py`, and the check-body tests, one per case in `test-plan.md`.
- `uv run wfctl install-skills` and a read of the review skill's at-cap path on the installed tree.

## Assumptions

- Pre-specify design context loaded from `specs/905-auto-sign-off-after-round-cap/design.md`.
- Each completed round notes a distinct head commit, since fix commits move the head between rounds.
- The shipped rubrics keep `BLOCKER` and `Severity:` as their blocker markers. A custom group's rubric with other words relies on the agent to stop, as the record accepts.
- The user's grant of auto-approve is their standing approval for filing the unfixed findings, as the issue says.
