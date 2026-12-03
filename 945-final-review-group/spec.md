# Feature Specification: A first review group runs once, before the others

**Feature Branch**: `945-final-review-group`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: Issue #945 and the brainstorm's `design.md`. A repository marks one review group as first. The agent runs it once, fixes what it finds, and then runs every other group over the whole branch. Later commits don't need the first group's review.

## Clarifications

### Session 2026-12-03

- Q: If the first group can't run, such as when the CodeRabbit CLI isn't installed or its hourly limit is used up, what lets the other groups start? → A: A person's sign-off on a branch commit. It releases the refusal in `review start` and stands in for the first group's one review, so the first group owes no commits after it. Removing the `when` key would take a merge to the trunk, and letting `review start` skip the wait whenever the first group can't run would hand the agent a way around the order.

### Session 2026-12-03 (plan walkthrough)

- Q: An ordinary sign-off covers every group. When the user signs off at B to unblock a branch CodeRabbit can't review, should security and code still review A and B? → A: Yes. Only CodeRabbit is skipped. The release is a sign-off for the first group alone, `wfctl review sign-off --group <name>`, which accepts only the trunk's first group. It counts as the first group's one review and covers no other group. This supersedes the first answer above, and `first-review-group-sign-off.md` supersedes `first-review-group-runs-once.md`.
- Q: Where does the first group sit in the run order, given that `security` and `code` always run first today? → A: At the front, ahead of `security` and `code`. The review skill and `review start`'s listing follow that order, so the agent never meets the refusal by following the list. `security` and `code` then repeat as they do today until a round comes back clean, and the first group doesn't run again.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The first group reviews once, and the panel reviews its fixes (Priority: P1)

The trunk's `wfctl.json` marks the `rabbit` group with `"when": "first"`. The agent runs `rabbit`, commits fixes for its findings, and then runs `security` and `code`, which review every commit on the branch, the fixes included. When the agent commits again after that, the new commit is unreviewed for `security` and `code` only. The worktree guard, `wfctl status`, and the `review` job on GitHub all say the same.

**Why this priority**: This is the whole point of the change. A reviewer with an hourly limit, such as the CodeRabbit CLI at 5 reviews an hour, runs once per branch instead of once per round.

**Independent Test**: In a temporary repository whose trunk marks `rabbit` first, complete a `rabbit` run at commit A, add commit B, and ask the unreviewed-commit check which commits each group still owes.

**Acceptance Scenarios**:

1. **Given** `rabbit` reviewed commit A and the agent added fix commit B, **When** wfctl checks the branch at B, **Then** `security` and `code` owe A and B, and `rabbit` owes nothing.
2. **Given** `rabbit`, `security`, and `code` all reviewed B, **When** the agent runs `gh pr create`, **Then** the worktree guard lets it through.
3. **Given** the same coverage read from the review notes instead of the state directory, **When** the `review` job runs, **Then** it reports the same groups as the guard.
4. **Given** a repository with no first group, **When** wfctl checks the branch, **Then** every group owes every commit, as it does today.

---

### User Story 2 - The other groups wait for the first (Priority: P1)

Before `rabbit` has a complete run on the branch, `wfctl review start security` refuses and names `rabbit`:

```
$ wfctl review start security
✗ rabbit runs first, and it hasn't reviewed this branch yet
  Run wfctl review start rabbit, commit fixes for what it finds, then start security.
  If rabbit can't run, ask the user to sign off on rabbit alone: wfctl review sign-off --group rabbit --head <sha>
```

**Why this priority**: If the agent runs `rabbit` after the panel, its fixes cost the panel another round, which is the work running it first saves.

**Independent Test**: Start `security` on a branch where `rabbit` has no complete run, then again after it has one.

**Acceptance Scenarios**:

1. **Given** `rabbit` has no complete run on the branch, **When** the agent runs `wfctl review start security`, **Then** it refuses with the message above, exits 1, and writes no run record.
2. **Given** `rabbit` has a complete run on the branch, **When** the agent runs `wfctl review start security`, **Then** it starts the run as it does today.
3. **Given** `rabbit` has a run that isn't complete yet, **When** the agent runs `wfctl review start security`, **Then** it refuses.
4. **Given** `rabbit` has already reviewed, **When** the agent runs `wfctl review start rabbit` again, **Then** it starts a new run, which counts as a round against `review.rounds`.
5. **Given** `rabbit` can't run and the user signed off on `rabbit` alone at a branch commit, **When** the agent runs `wfctl review start security`, **Then** it starts the run, `rabbit` owes no commits after the sign-off, and `security` and `code` still owe every branch commit.
6. **Given** a first group `rabbit`, **When** the user runs `wfctl review sign-off --group security`, **Then** it refuses, names `rabbit`, and writes nothing.

---

### User Story 3 - Only the trunk decides which group is first (Priority: P1)

The `when` key counts only in the trunk's `wfctl.json`. If a branch marks a trunk group such as `money-rules` first, or adds a first group of its own, what each group owes doesn't change until the change merges. `security` and `code` can't be first in any copy (FR-002).

**Why this priority**: This is the control the threat model in `first-review-group-sign-off.md` defends. Without it, a branch could mark `money-rules` first and skip it on every later commit.

**Independent Test**: On a branch whose own `wfctl.json` marks `money-rules` first, while the trunk's doesn't, check that `money-rules` owes every commit and that `review start code` isn't refused.

**Acceptance Scenarios**:

1. **Given** the branch's `wfctl.json` marks `money-rules` first and the trunk's doesn't, **When** wfctl checks the branch, **Then** `money-rules` owes every commit.
2. **Given** the branch adds a group `extra` with `"when": "first"`, **When** wfctl checks the branch, **Then** `extra` owes every commit, and `review start` refuses no group on its account.
3. **Given** the trunk marks `rabbit` first and the branch removes the `when` key from `rabbit`, **When** wfctl checks the branch, **Then** `rabbit` is still first.

---

### User Story 4 - `wfctl check config` reports a bad `when` (Priority: P2)

A repository that writes `when` wrong finds out from `wfctl check config`, the same way it finds out about any other mistake in the `review` key.

**Why this priority**: A trunk with two first groups, or a typo in the value, would otherwise fail every PR with no clear reason.

**Independent Test**: Run `wfctl check config` on a `wfctl.json` with two first groups, then on one with `"when": "last"`.

**Acceptance Scenarios**:

1. **Given** two groups with `"when": "first"`, **When** the user runs `wfctl check config`, **Then** it reports a finding naming both groups.
2. **Given** a group with `"when": "last"`, **When** the user runs `wfctl check config`, **Then** it reports that `first` is the only allowed value.
3. **Given** one group with `"when": "first"`, **When** the user runs `wfctl check config`, **Then** it reports nothing about `when`.
4. **Given** `security` or `code` with `"when": "first"`, **When** the user runs `wfctl check config`, **Then** it reports that neither group can be first.

---

### Edge Cases

- A rebase rewrites the branch's commits, so the commit `rabbit` reviewed is no longer on the branch. `rabbit` owes the branch again, and `review start` refuses the other groups until it runs. Every group already reviews the branch again after a rebase.
- A person's ordinary sign-off covers every group, the first one included, as it does today. It also counts as the first group's one review, so the first group owes nothing after it.
- A sign-off for the first group alone counts as the first group's one review and covers no other group. Security and code still owe every commit it doesn't cover by their own reviews.
- A merge from the trunk brings in no commits the first group owes, since the trunk's commits are never the branch's own.
- The `review` job runs the trunk's wfctl, so on GitHub the rule applies only after this change merges. Until then, a trunk that marks a group first fails `check config` on the older wfctl, since `when` is an unknown key there.
- If the first group can't run, such as when the CodeRabbit CLI isn't installed or its hourly limit is used up, `review start` refuses every other group until it runs or the user signs off on it. The refusal and the review skills tell the agent to ask the user for that sign-off.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: A review group in `wfctl.json` MUST accept a `when` key whose only allowed value is `first`.
- **FR-002**: `wfctl check config` MUST report more than one first group, naming each, any `when` value other than `first`, and `when` on `security` or `code`. A first group's sign-off skips that group alone, so a first `security` would let a person skip security alone.
- **FR-003**: wfctl MUST read which group is first from the trunk's `wfctl.json` only. A group that only the branch's `wfctl.json` lists MUST NOT be first, and a group both list MUST take the trunk's `when`.
- **FR-004**: The unreviewed-commit check MUST leave out the first group once that group's last reviewed commit, an ordinary signed-off commit, or a commit signed off for the first group alone, is a branch commit that is the head or an ancestor of it. Every other group MUST still owe every commit its last review doesn't cover.
- **FR-005**: The worktree guard, `wfctl status`, `wfctl review sign-off`, and the `review` job MUST get the first-group rule from the same unreviewed-commit check, with no copy of the rule of their own.
- **FR-006**: `wfctl review start <group>` MUST refuse every group other than the first until the first group has a complete run whose head is on the branch, or a person has signed off on a branch commit, either ordinarily or for the first group alone. The refusal MUST name the first group and the `--group` sign-off that releases it, exit 1, and write no run record. It lifts exactly when the unreviewed-commit check stops listing the first group, so `review start` and the guard apply one rule.
- **FR-006a**: `wfctl review sign-off --group <name>` MUST accept only the trunk's first group, refusing any other name with a message that names the first group. It MUST record a sign-off that covers the first group only, in the state directory and as a review note CI reads, and MUST NOT change any other group's coverage or round window. It MUST take `--head` and refuse a head other than the branch's, as the ordinary form does. When the first group owes nothing, it MUST say so and write nothing, unless its own state sign-off is at the head and the note is missing, in which case it MUST write the note again.
- **FR-007**: `wfctl review start` MUST read the first group from the trunk's `wfctl.json`, the same copy `review.rounds` comes from.
- **FR-008**: The first group MUST count its own rounds against `review.rounds`, like every group.
- **FR-009**: The first group MUST stay required at merge. One review anywhere on the branch meets that.
- **FR-010**: A repository with no first group MUST behave exactly as it does today.
- **FR-011**: `AGENTS.md`'s section on declaring reviewers and the `fanning-out-code-review` skill MUST say what `"when": "first"` does and that the agent runs the first group before the others.
- **FR-012**: The run order MUST put the trunk's first group ahead of `security` and `code`, followed by the order that applies today. Every place that lists the groups in run order, such as `review start`'s listing of the groups and the review skill, MUST follow it.

## Key Entities _(include if feature involves data)_

- **First group**: the one review group the trunk's `wfctl.json` marks with `"when": "first"`. It reviews once per branch, and the other groups wait for it.
- **Review coverage**: the existing record of each group's last reviewed commit and of any sign-off, read from the state directory or the review notes. This change adds one thing to it, the commits signed off for the first group alone, and leaves the format of the existing parts unchanged.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: On a branch with one first-group finding, CodeRabbit runs once, where today it would run at least twice.
- **SC-002**: Each of the 9 forms in the record's "Must keep catching" list has a test that fails if wfctl lets it through.
- **SC-003**: Each of the 5 forms in the record's "Must let through" list has a test that fails if wfctl refuses it.
- **SC-004**: For the same branch and coverage, the guard, `wfctl status`, and the `review` job report the same unreviewed groups in every test above.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, all green.
- A test per item in the record's "Must keep catching" and "Must let through" lists, run in temporary git repositories with a trunk, reading coverage from both the state directory and the notes.
- `uv run wfctl check config` on this repository's `wfctl.json`, unchanged and green.
- `uv run wfctl install-skills --agent claude`, then `uv run wfctl doctor` green, since a skill changes.
- An exercise in a scratch repository: mark a group first on the trunk, run it, commit a fix, and check that `review start` and `wfctl status` behave as User Stories 1 and 2 say.
- A release note under `changes/` for #945.

## Assumptions

- Pre-specify design context loaded from the branch's `design.md`.
- The trunk is the default branch as `review-commands-from-trunk.md` reads it, or the `trunk` the default branch's `wfctl.json` declares.
- Adding `rabbit` to this repository's or pfms's `wfctl.json`, and the CodeRabbit wrapper, are separate changes after this one merges.
- Whether CodeRabbit's CLI and PR quotas are separate doesn't change this design.
