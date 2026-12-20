# Feature Specification: Workspace cleanup

**Feature Branch**: `1287-workspace-cleanup`  
**Created**: 2026-12-18  
**Status**: Draft  
**Input**: Issue #1287 and `design.md`, which brainstorm wrote under auto-approve. No description was typed, so `design.md` is the description.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - See which worktrees can go (Priority: P1)

The maintainer runs the cleanup from the `main` checkout after a batch of PRs merged. They get one line per worktree saying whether it can be removed, and if not, why it stays. Nothing changes on disk.

**Why this priority**: Every later step depends on a correct list. A worktree wrongly marked removable loses work, so the list has to be right before anything is removed.

**Independent Test**: In a throwaway repository with one merged worktree and one unmerged worktree, the list marks only the merged one, and nothing is measured, stored, or removed.

**Acceptance Scenarios**:

1. **Given** one worktree whose branch merged into `main` and one whose branch didn't, **When** the maintainer lists the worktrees, **Then** the first reads "remove" and the second reads "keep" with "not merged into main".
2. **Given** a merged worktree with 2 commits made after the merge, **When** the list runs, **Then** it reads "keep" with "2 commits after the merge".
3. **Given** a merged worktree with an uncommitted edit, or with an agent working in it, **When** the list runs, **Then** it reads "keep" with that reason.
4. **Given** a new branch with no commits of its own, **When** the list runs, **Then** it reads "keep" with "not merged into main".
5. **Given** the trunk can't be fetched, **When** the list runs, **Then** it stops with the fetch failure and marks nothing removable.

---

### User Story 2 - Remove the merged worktrees after saving them (Priority: P1)

The maintainer confirms the list once, and each removable worktree is measured, its spec folder pushed, and then removed. A worktree whose measurement or spec push fails stays, and the report names the command that failed. After the last removal, the state folder is pushed once more.

**Why this priority**: This is the issue's goal. Without it the maintainer still repeats the steps by hand.

**Independent Test**: In a throwaway repository with a spec store and a state repository, both with remotes, removing a merged worktree leaves its latest measurement on the spec store's remote, and the worktree is gone.

**Acceptance Scenarios**:

1. **Given** a removable worktree, **When** the maintainer runs the removal, **Then** the branch's latest measurement is on the spec store's remote before the worktree is removed.
2. **Given** a spec store whose remote is unreachable, **When** the removal runs, **Then** that worktree stays, the report names `wfctl store specs`, and the next worktree is still processed.
3. **Given** a measurement that fails, **When** the removal runs, **Then** that worktree stays and the report names `wfctl measure`.
4. **Given** another process holds the state repository during a removal, **When** the last removal finishes, **Then** the state push runs once more, and the report says whether it pushed.
5. **Given** the installed wfctl doesn't match `main`, **When** the maintainer runs the removal, **Then** nothing is removed, and the report prints the reinstall command.

---

### User Story 3 - A plain workmux removal keeps the final measurement (Priority: P2)

A maintainer who removes one worktree by hand with `workmux remove` gets the same final measurement pushed with the spec folder, without running the cleanup.

**Why this priority**: The maintainer's 2026-12-18 comment asks for it, but the cleanup works without it, since the cleanup measures first.

**Independent Test**: Remove one worktree with `workmux remove` and check that the spec store's remote holds a new `measurement.json` for that branch.

**Acceptance Scenarios**:

1. **Given** a worktree whose spec folder is in a spec store with a remote, **When** the user runs `workmux remove`, **Then** the pushed spec commit holds the branch's `measurement.json`.
2. **Given** the measurement fails during the removal, **When** the hook runs, **Then** it prints a warning naming the branch, and the removal goes ahead.

---

### User Story 4 - The skill and command ship with wfctl (Priority: P2)

Installing wfctl's skills into a project installs the cleanup skill and its slash command for every agent layer.

**Why this priority**: The maintainer reaches the cleanup through the slash command, and a project without the install has no way to run it.

**Independent Test**: Run `wfctl install-skills` and `wfctl install-skills --agent claude` in a scratch repository and check both layers hold the skill and the command.

**Acceptance Scenarios**:

1. **Given** a fresh project, **When** the user installs the skills, **Then** the cleanup skill and its command are present.
2. **Given** the installed skill, **When** a reader follows it, **Then** each command it names exists.

### Edge Cases

- If a worktree's spec folder is inside the worktree, the cleanup keeps it with the reason "spec folder is inside the worktree", because storing it from the main checkout could commit to the wrong branch. The user measures and stores it from that worktree and removes it with `workmux remove`.
- The main checkout is never listed as removable, and neither is a worktree on a branch with no merge into the trunk, such as `specs-trunk`.
- Workmux isn't on `PATH`, or its list is malformed. The command stops with a clear message and removes nothing.
- A repository that squashes its merges keeps every worktree, since its branch tips never reach the trunk. The reason line says "not merged into main".
- Nothing can be removed. The report says so and the removal step does nothing.
- The spec folder isn't its own Git repository, or the state folder isn't. The measurement and the folder are saved the way the removal hook already saves them, and nothing is pushed.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The cleanup MUST list every worktree except the main checkout, each marked "remove" or "keep" with one reason (`merged-worktree-read-from-git.md`).
- **FR-002**: A worktree MUST read "remove" only when its branch tip is reachable from the fetched trunk, is not on the trunk's first-parent line, and workmux reports no uncommitted changes and no agent working.
- **FR-003**: A merged worktree with commits after the merge MUST be kept, and the reason MUST give the number of commits.
- **FR-004**: The cleanup MUST fetch the trunk before deciding, and MUST stop with nothing removed when the fetch fails.
- **FR-005**: Listing MUST change nothing: no measurement, no store, and no removal.
- **FR-006**: For each worktree it removes, the cleanup MUST measure the branch and store its spec folder before starting the removal. If either fails, the worktree MUST stay, the report MUST name the failed command, and the cleanup MUST go on to the next worktree (`design/1287-cleanup-saves-before-removal.md`).
- **FR-007**: The cleanup MUST remove worktrees only with `workmux remove -k <handle>`, never with `git worktree remove` or a `--force` option. It MUST then check that the worktree is gone, since workmux exits 0 when it aborts. Only then does it delete the local branch, and only while the branch still points at the commit the merge check passed. If the branch moved, it stays and the report says so.
- **FR-008**: After its last removal, the cleanup MUST run the state push once for each state repository a removal's hook used and report whether it pushed. For a removal still running at its time limit, it MUST print the command to run once it ends. It MUST NOT wait for another process to release the state repository (#993).
- **FR-009**: Before removing anything, the cleanup MUST check that the installed wfctl is current. In wfctl's own repository that means the installed package matches the trunk. Elsewhere it means the installed version is the latest release. If it isn't current, the cleanup MUST stop and print the reinstall command, and MUST NOT run it. It MUST also remove nothing when the `wfctl` first on `PATH`, which the removal hook runs, isn't the one that was run.
- **FR-010**: The removal hook MUST measure the branch before it stores the spec folder, so the spec push carries the measurement (`removal-hook-measures-branch.md`).
- **FR-011**: A failed measurement in the removal hook MUST print a warning and MUST NOT stop the removal.
- **FR-012**: The skill MUST run the listing, show it, ask once whether to remove the worktrees marked "remove", run the removal for those worktrees by handle, and report what it printed. When the listing marks nothing "remove", the skill MUST report that and ask nothing. It MUST hold no rule for choosing worktrees or handling failures.
- **FR-015**: The removal MUST take the handles the user confirmed, check each one again with the FR-002 rule, and keep any that no longer qualifies, with its reason. It MUST NOT remove a worktree the user wasn't shown.
- **FR-016**: The cleanup MUST remove a worktree only when the spec store reports that its remote holds the spec folder. A plain folder, a folder inside the main checkout, a spec store with no upstream, and a store that leaves the measurement out MUST keep the worktree, with the reason, and the cleanup MUST go on to the next one. A plain `workmux remove` behaves as before.
- **FR-013**: `wfctl install-skills` MUST install the skill and its slash command, and the skill MUST name no agent (`no-hardcoded-agent`).
- **FR-014**: The cleanup MUST keep review reports out of the state push (`review-reports-stay-local`), which it does by calling the existing state push unchanged.

### Key Entities

- **Worktree verdict**: one worktree's handle, its branch, "remove" or "keep", and the reason.
- **Removal outcome**: for each worktree the cleanup tried to remove, which steps passed, the failed command if any, and whether it was removed.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In the issue's walkthrough, the maintainer cleans up one merged and one unmerged worktree with one command, one confirmation, and no manual step.
- **SC-002**: Every removed worktree's latest measurement is on the spec store's remote, checked with `git log` in the walkthrough.
- **SC-003**: 0 worktrees with uncommitted changes, an agent working, or commits after the merge are removed across the walkthroughs.
- **SC-004**: Every kept worktree has exactly one reason in the report, and every failed save names its command.
- **SC-005**: A manual `workmux remove` takes no more than about 10 seconds longer than before the change.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl doctor`, through `wfctl verify`.
- Integration tests in a throwaway repository with an `origin`, a spec store, a state repository, and a fake `workmux` on `PATH`, one for each acceptance scenario of Stories 1 - 3.
- The skill-shipping tests for Story 4.
- `uv run wfctl install-skills --agent claude`, then the issue's walkthroughs in a throwaway repository with real workmux and `uv tool install --force .` from this branch: one merged and one unmerged worktree, an unreachable spec store, a held state lock, and each keep case. Reinstall from `main` afterwards.

## Clarifications

### Session 2026-12-18

- Q: Which worktrees does the removal act on once the user confirms the list? → A: Only the handles the user confirmed, each checked again before removal, so a worktree that changed since the listing stays (FR-015).
- Q: What counts as a stored spec folder when its layout has nowhere to push? → A: The store's own "nothing to push" answer counts as stored (FR-016).
- Superseded 2026-12-20 by the maintainer: the answer above was taken under auto-approve with nobody asked, and it didn't meet the issue's second criterion. Only a remote backup counts (FR-016).

## Assumptions

- Pre-specify design context loaded from `design.md` in the spec folder.
- `workmux remove -k <handle>` removes a clean worktree without a prompt when no terminal is attached. Walkthrough W0 showed this on 2026-12-18. A plain `workmux remove` asks for confirmation instead, because it compares the branch with the local `main`, which is usually behind `origin/main`. With no terminal it aborts and still exits 0.
- Workmux's `agent_statuses` reads `working` while an agent waits on a tool.
- Measuring takes about 5 seconds. The cleanup measures each branch once and tells the hook to skip its own measurement, using `WFCTL_MEASURED`.
