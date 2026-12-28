# Feature Specification: Measurements stay private by default

**Feature Branch**: `1384-publish-selected-measurements`
**Created**: 2026-12-28
**Status**: Draft
**Input**: #1384 and `design.md`

## Clarifications

### Session 2026-12-28

- Q: When does wfctl send a measurement to the private repository? → A: At each removal, and when the user runs `wfctl store measurements`. Measuring during the work saves only on the machine.
- Q: What does a removal do when the branch has no spec folder? → A: It measures the branch and saves the measurement. There's no spec folder to store, and that isn't a failure.
- Q: What does a removal do when the worktree has no branch checked out? → A: It says there's no branch to measure and goes ahead, since a measurement belongs to a branch.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Nothing wfctl stores publishes a measurement (Priority: P1)

A user removes worktrees and stores specs as they do today. The times of their prompts never reach a public repository.

**Why this priority**: Every removal currently publishes those times, and a push can't be taken back.

**Independent Test**: Remove a worktree and store its specs against a scratch remote, then list the files on the remote.

**Acceptance Scenarios**:

1. **Given** an issue with or without the `measure` label, **When** its worktree is removed through `workmux remove` or `wfctl cleanup`, **Then** the spec store, the state repository, and the code repository receive no measurement file.
2. **Given** a spec folder that holds a measurement from an older wfctl, **When** the user runs `wfctl store specs`, **Then** the rest of the folder is stored, and the output says how many measurement files were left out.
3. **Given** an unpushed commit in the spec store that holds a measurement, **When** any store runs, **Then** nothing is pushed, and the output names the commit.
4. **Given** the tracker can't be reached, **When** a worktree is removed, **Then** the measurement stays private, as in every other case.

---

### User Story 2 - A removal never loses the measurement (Priority: P1)

A user removes a finished worktree, and its measurement is still readable on the machine afterward.

**Why this priority**: The measurement is the evidence the retrospectives depend on, and the logs behind it can be deleted.

**Independent Test**: Remove a worktree, then read its measurement from the private folder.

**Acceptance Scenarios**:

1. **Given** a finished worktree, **When** it is removed through either path, **Then** its measurement is in the private folder, outside the worktree.
2. **Given** the measurement can't be made or saved, **When** a removal starts, **Then** the worktree stays, and the output gives the reason, the command to try again, and the commands that remove it anyway.
3. **Given** a merged worktree whose measurement was saved but not sent anywhere, **When** the user runs `wfctl cleanup --remove`, **Then** the worktree is removed.
4. **Given** a spec folder inside the worktree, **When** it is removed, **Then** its measurement is saved too.

---

### User Story 3 - A private repository keeps a lasting copy (Priority: P2)

A user names a private repository once, and wfctl sends each measurement there.

**Why this priority**: Without it, losing the machine loses the evidence. The first two stories already stop the exposure.

**Independent Test**: Set a scratch repository, remove a worktree, and find the measurement on the scratch remote.

**Acceptance Scenarios**:

1. **Given** a private repository is set, **When** a worktree is removed, **Then** its measurement is pushed there.
2. **Given** none is set, **When** a worktree is removed, **Then** the measurement stays on the machine, and nothing fails.
3. **Given** the push fails, **When** a worktree is removed, **Then** the removal goes ahead, and the output gives the reason and the command that sends it later.
4. **Given** an earlier push failed, **When** a later sync runs, **Then** the measurement arrives once, and running the sync again adds no commit.
5. **Given** a path that leads to the spec store, the state repository, or the code repository, or that shares a remote with one of them, **When** the user sets it or a sync reads it, **Then** wfctl refuses it and says why.

---

### User Story 4 - Commands read private and older measurements (Priority: P2)

A user or an agent reads a branch's measurement for a retrospective, or sees what another review round would cost.

**Why this priority**: Private evidence nobody can read has no value.

**Independent Test**: Measure a branch and compare the review cost estimate with the private file.

**Acceptance Scenarios**:

1. **Given** a private measurement, **When** the review cost estimate is printed, **Then** it uses that measurement.
2. **Given** only an older measurement in the spec folder, **When** the estimate is printed, **Then** it uses the older one.
3. **Given** an older measurement in the spec folder, **When** the branch is measured again, **Then** the new measurement keeps every record the older one held, and the older file is unchanged.

### Edge Cases

- A measurement file the spec store already tracks stays as it is, and a local edit to it isn't stored.
- A leftover measurement file doesn't make a stored spec folder read as not stored.
- If a branch has no spec folder, wfctl still measures it, and `wfctl cleanup` can remove its worktree.
- If a worktree has no branch checked out, there's nothing to measure. The removal says so and goes ahead.
- If another step of the removal hook fails, the hook still saves the measurement.
- An epic's sub-issues each keep their own private measurement.
- Two removals that sync at the same time both finish, since the second waits for the first.
- Unrelated uncommitted files in the private repository stay uncommitted.
- A private repository path in a manifest that Git tracks is ignored, and the output says so.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST write every measurement to the branch's private folder, and never to the spec folder, the state folder, or the worktree.
- **FR-002**: `wfctl store specs`, and every removal that stores specs, MUST leave out measurement files and say how many.
- **FR-003**: wfctl MUST NOT push the spec store while an unpushed commit there adds or changes a measurement file. It MUST name the commit and leave it unchanged.
- **FR-004**: The `measure` label MUST NOT affect where a measurement is written or sent. It MUST still turn on measuring during the work and limit the time measured.
- **FR-005**: Both removal paths MUST confirm that the measurement is in the private folder before the worktree is removed.
- **FR-006**: If the measurement can't be made or saved, both removal paths MUST keep the worktree and print the reason and the recovery commands.
- **FR-007**: `wfctl cleanup` MUST decide on the local copy, and not on whether the measurement was sent.
- **FR-008**: Users MUST be able to set, show, and clear the path of a private repository's checkout. The setting is optional and is kept only in a file Git doesn't track.
- **FR-009**: wfctl MUST refuse a path that leads to the spec store, the state repository, or the code repository, or whose remote is the same as one of theirs.
- **FR-010**: With a path set, a removal MUST send the measurement to the private repository. A failure MUST be reported and MUST NOT stop the removal.
- **FR-011**: `wfctl store measurements` MUST send every measurement of this project that the private repository doesn't have, and add no commit when there is none.
- **FR-012**: A sync MUST commit only measurement files.
- **FR-013**: Commands that read a measurement MUST look in the private folder first, and then in the spec folder.
- **FR-014**: A branch's first private measurement MUST start from the records already in its spec folder, and leave those files unchanged.
- **FR-015**: A leftover measurement file MUST NOT make a spec folder read as not stored.

## Key Entities

- **Measurement**: a branch's records, summary, and report. It holds the times of the user's prompts.
- **Private folder**: wfctl's folder on this machine, outside every repository, that only the user can read.
- **Private repository**: an optional repository the user names, for lasting copies.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: No store or removal in the test suite puts a measurement file on a spec store, state, or code remote.
- **SC-002**: After every completed removal, the measurement can be read on the machine.
- **SC-003**: A measurement whose push failed reaches the private repository exactly once after the next successful sync.
- **SC-004**: A user who sets no private repository runs the same commands as before and sees no new failure from a missing one.

## Validation Strategy _(mandatory)_

- Tests use scratch repositories and remotes. Nobody runs a real `wfctl store specs` with a measurement, or a real removal, to check this change.
- `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy`.
- `wfctl verify --light` after each review fix, and one full `wfctl verify` before the PR.

## Assumptions

- Pre-specify design context loaded from `specs/1384-publish-selected-measurements/design.md`.
- The user checks that the repository they name is private.
- Measurements that are already public stay public. Removing them is a separate decision.
