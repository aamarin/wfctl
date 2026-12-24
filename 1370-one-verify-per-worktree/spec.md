# Feature Specification: One verify at a time in a worktree

**Feature Branch**: `1370-one-verify-per-worktree`
**Created**: 2026-12-23
**Status**: Draft
**Input**: `design.md`, issue #1370, and the accepted record `docs/architecture/one-verify-per-worktree.md`

## User Scenarios & Testing _(mandatory)_

A "verify" below is a run of the repository's full list or its light list. A "stopped" run is one whose `wfctl` process was killed before it recorded a result.

### User Story 1 - A second verify is refused while the first one runs (Priority: P1)

A verify is running in a worktree, and an agent or a person starts another one there. The second one doesn't run. It says which run is in the way and where that run's result goes if it finishes.

**Why this priority**: This is the reported problem. Two full runs of the same commit compete for the same machine.

**Independent Test**: Start a verify that waits, start a second one, and check that the second one exits 1 and runs no command.

**Acceptance Scenarios**:

1. **Given** a full or light verify is running, **When** a full or light verify starts in the same worktree, **Then** it's refused, in all four combinations.
2. **Given** a refused run, **When** it exits, **Then** the exit code is 1, neither verify record changed, and no event was logged.
3. **Given** a verify is running in one worktree, **When** a verify starts in another worktree of the same repository, **Then** it runs.
4. **Given** a verify is running, **When** the worktree switches to another branch and a second verify starts, **Then** it's refused, and the message still gives the path where the first run records its result.
5. **Given** a verify finished, **When** the next one starts, **Then** it runs, even if a command left a background process behind.

---

### User Story 2 - Recovery after a verify is stopped (Priority: P1)

A verify's `wfctl` process dies while its tests keep running. A second verify is refused until those tests end. Then verify runs again as usual, since the stopped run recorded nothing.

**Why this priority**: The maintainer asked for this case. Without it, killing `wfctl` frees the lock while the tests are still using the machine.

**Independent Test**: Kill `wfctl` during a verify, check that a second one is refused, let the tests end, and check that the next one runs and records a result.

**Acceptance Scenarios**:

1. **Given** `wfctl` was killed and its tests are still running, **When** a verify starts, **Then** it's refused, and the message says that run was stopped and won't record a result.
2. **Given** the same tests have since ended, **When** a verify starts, **Then** it runs and records its own result. Until it finishes, the previous record is unchanged.
3. **Given** `wfctl` was killed and nothing it started is still running, **When** a verify starts, **Then** it runs.

---

### User Story 3 - A restarted session looks for the result before running again (Priority: P2)

A session restarts while a verify runs in the background. The handoff says the verify may still be running and may not record a result. The next session checks `wfctl status`, and runs verify again only if the current commit has no valid result.

**Why this priority**: The lock already prevents the duplicate run. The wording keeps the next session from starting with a false statement.

**Independent Test**: Restart a real session while a full verify runs, and check what the new session does.

**Acceptance Scenarios**:

1. **Given** a background verify is running, **When** `/end-session restart` writes the handoff, **Then** it says the run may still be going and may not record a result, and never calls it lost.
2. **Given** that handoff, **When** the next session starts, **Then** it checks `wfctl status` before it runs verify.

### Edge Cases

- **The lock is held, but its details are empty, damaged, or unreadable.** The run is still refused. The message leaves out the commit and the start time.
- **The lock can't be used at all.** Examples are a git folder that isn't writable, a folder that isn't a git repository, and a system without file locks. Verify prints a warning and runs.
- **The first run finishes while the second one is checking it.** The second one doesn't report a stopped run that isn't there. It checks the lock once more, and runs if the lock is free.
- **Ctrl-C ends `wfctl`, but a command it started survives.** The lock stays held until that command ends.
- **A killed run's tests left a background service running.** The lock stays held until the service stops.
- **A command in the `verify` list runs `wfctl verify` in the same worktree.** The inner run is refused, so the outer run fails.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: A verify MUST be refused before it runs any command while another verify is running in the same worktree. Full and light runs block each other.
- **FR-002**: A refused run MUST exit 1, leave both verify records unchanged, and log no event.
- **FR-003**: The refusal MUST name the running verify's kind, commit, start time, and the full path where it records its result if it finishes.
- **FR-004**: No refusal and no handoff wording may promise that a result will be recorded.
- **FR-005**: If `wfctl` is killed or interrupted, the worktree MUST stay locked until the commands it started have ended.
- **FR-006**: While a stopped run's commands are still running, the refusal MUST say that the run was stopped, that it won't record a result, and that the reader can wait for the commands or stop them.
- **FR-007**: Once a stopped run's commands have ended, the next verify MUST run without any cleanup. The stopped run MUST leave the previous records unchanged.
- **FR-008**: A run that ends normally MUST free the worktree, even if one of its commands left a background process behind.
- **FR-009**: A held lock MUST always cause a refusal, including when its details are empty, damaged, or unreadable.
- **FR-010**: Verify MUST continue without a lock only when the locking mechanism can't be used, and it MUST print a warning with the reason first.
- **FR-011**: A verify in one worktree MUST NOT block a verify in another, and switching branches in a worktree MUST NOT get past the lock.
- **FR-012**: The refusal MUST NOT report a run as stopped when that run finished normally.
- **FR-013**: The `/end-session restart` instructions MUST tell the agent to write that a background verify may still be running and may not record a result. They MUST tell the next session to check `wfctl status`, and to run verify again only if the current commit has no valid result.

## Key Entities _(include if feature involves data)_

- **Worktree lock**: held by a running verify and the commands it started. The operating system frees it when all of them have ended.
- **Lock details**: describe the run that holds the lock. They only decide which message prints, and never whether the lock is held.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In all four full and light combinations, a second verify in a busy worktree runs none of its commands.
- **SC-002**: After a verify is killed and its tests end, the next verify runs with no manual cleanup.
- **SC-003**: In one real restart during a full verify, the new session starts no second set of tests and finds the first run's result.
- **SC-004**: No refusal, warning, or handoff text states that a result will be recorded without a condition.

This change claims no saved time or cost. The event logs show that runs overlapped, not what caused the overlap.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, through one `uv run wfctl verify` before the PR.
- Integration tests that start and kill real `wfctl verify` processes in a temporary repository.
- `uv run wfctl install-skills` and `uv run wfctl doctor`, since a skill changes.
- One real session restart while a full verify runs. The test suite can't replace it.

## Clarifications

### Session 2026-12-23

- No critical ambiguities detected. Before this spec was written, the maintainer had settled the recovery case, the rule against promising a result, and the rule that only an unusable lock lets a run continue.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- Issue #1370 says the refusal states that the first run's result "will be recorded". The maintainer later ruled out that promise, so FR-003 and FR-004 follow the later wording.
- Out of scope: when a restart fires (#682), the methodology guidance (#1346), a wait mode, a flag that skips the lock, and any change to `full-verify.md` beyond one addition. On 2026-12-24, after the code review raised it, the maintainer approved telling the agent there that a refusal isn't a failed check. After the security review, the maintainer also approved covering both refusals in that sentence, and adding it to step 9c of `speckit.implement.md`.
