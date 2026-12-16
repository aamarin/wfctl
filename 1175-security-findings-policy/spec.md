# Feature Specification: Review reports stay local unless the project allows sync

**Feature Branch**: `1175-security-findings-policy`
**Created**: 2026-12-15
**Status**: Draft
**Input**: Issue #1175 and `design.md`

Review reports and held security findings stay on the machine where they were written. wfctl sends them to the state repository's remote only if the project's main branch allows it, the remote has one push address, and GitHub confirms that address is private.

Three terms are used throughout:

1. A **review report** is the file a reviewer writes with its findings. Files built from a report, such as `findings.json`, count as reports here.
2. A **held finding** is a security finding wfctl refused to file in the tracker, because the project doesn't allow it.
3. The **state store** is `wfctl store state`, which commits and pushes the user's session state. The hook that runs when a worktree is removed runs it too.

## Clarifications

### Session 2026-12-15

- Q: What does the state store do when the user deletes an old report from the state repository? → A: It commits the deletion, and a commit that only deletes reports doesn't count as holding them. Basis: a deletion sends no report, and git refuses to rebase while the deletion is uncommitted, so every later push would fail (checked in a throwaway repository).
- Q: What happens when the state store runs outside any project? → A: No project allows sync, so reports stay local, and a push whose commits hold reports is stopped. Basis: FR-006 treats an unreadable setting as no.
- Q: What does the user do when a push is stopped by another project's report? → A: They decide what to do with the commit, such as pushing it themselves. The message names the project. wfctl never pushes an unpushed commit that holds reports, since only an older wfctl or the user can have made it. Basis: FR-012 stops the push, and the third plan review found that letting each project push its own commit can block both.
- Q: How often does wfctl say that old reports are still in the state repository? → A: On each `wfctl store state` run while the current project doesn't allow sync and the repository still tracks its reports, as one line with a count. Basis: the accepted record says wfctl tells the user, and `session-state-is-re-derived` rules out saving a "told already" mark.
- Q: What happens to reports when the state repository pushes to more than one address? → A: They stay on the machine, and wfctl says why. The rest of the state is pushed only if wfctl can establish that no report would go with it, including one committed earlier. If it can't, it refuses the push. Basis: the maintainer decided this on 2026-12-15, because one address can take the reports while another refuses them.

## User Scenarios & Testing

### User Story 1 - Reports stay on the machine by default (Priority: P1)

A user reviews a change in a project that hasn't said anything about sync. Their session state is backed up as before, and the review reports stay on their machine.

**Why this priority**: Today, a user whose state repository is public publishes every security finding a review raises. This story stops that with no setup.

**Independent Test**: Run a review and the state store against a throwaway state repository with an upstream. The upstream receives the handoff and no report.

**Acceptance Scenarios**:

1. **Given** the project's main branch doesn't set `sync_security_findings`, **When** the state store runs, **Then** it pushes the rest of the state, no commit contains a report, and it exits 0.
2. **Given** the same project, **When** a worktree is removed and the hook runs the store, **Then** the result is the same, and the removal goes ahead.
3. **Given** a branch that turns the setting on in its own `wfctl.json`, **When** the state store runs, **Then** the reports stay local.
4. **Given** a finished review, **When** the user runs any command that reads reports, **Then** the command finds them in the private folder.

---

### User Story 2 - A project allows sync to a private remote (Priority: P2)

A maintainer turns sync on in the project's main branch. Contributors whose state repository is private on GitHub get their reports on their other machines. Everyone else's reports stay local, and wfctl says why.

**Why this priority**: Sync is useful, but it's safe only once Story 1 is in place.

**Independent Test**: Turn the setting on in a throwaway project, and run the state store once for each answer GitHub can give.

**Acceptance Scenarios**:

1. **Given** sync is on, the remote has one push address, and GitHub confirms it's private, **When** the state store runs, **Then** it pushes this project's reports with the rest of the state and exits 0.
2. **Given** sync is on, and the remote has more than one push address or GitHub doesn't confirm the one it has, **When** the state store runs, **Then** it pushes the rest of the state, keeps the reports local, says why, and exits 1.
3. **Given** the machine holds reports from a second project, **When** the store runs from the first one, **Then** it doesn't send the second project's reports.
4. **Given** the remote becomes public after the reports are copied, **When** the store is about to push, **Then** it pushes nothing and says why.

---

### User Story 3 - Reports from before this change (Priority: P2)

A user upgrades wfctl. Their state repository already holds old reports, and one commit hasn't been pushed yet.

**Why this priority**: Without this story, the first store after an upgrade could publish the reports the change is meant to protect.

**Independent Test**: Create a commit that holds a report, as an older wfctl would, and run the state store.

**Acceptance Scenarios**:

1. **Given** an unpushed commit holds a report that isn't allowed to leave, **When** the store runs, **Then** it pushes nothing, names the reports, says the user decides what to do with the commit, and exits 1.
2. **Given** reports from an older run are in the state dir, **When** the user runs a command that reads reports, **Then** the command finds them.
3. **Given** a report in the state repository that isn't committed, **When** the store runs, **Then** the report isn't added to the commit.

---

### User Story 4 - A held finding has a safe place (Priority: P3)

wfctl refuses to file a security finding. The agent gives the details to wfctl, which saves them in the private folder. Currently, the details are only in the conversation, and they're lost when it ends.

**Why this priority**: It closes the last case where the agent has to choose a destination.

**Independent Test**: Save a held finding, then check where it is and who can read it.

**Acceptance Scenarios**:

1. **Given** a refused security finding, **When** the agent hands it to wfctl, **Then** wfctl saves it in the private folder and prints where it is.
2. **Given** sync is off, **When** the state store runs, **Then** the held finding stays local.

### Edge Cases

- The setting is neither `true` nor `false`, or wfctl can't read the main branch's file. The reports stay local, and `wfctl check config` reports an invalid value.
- The remote has several push addresses. The reports stay local even if every address is private, and wfctl doesn't contact GitHub.
- A push address doesn't have commits the fetch address has, and those commits hold old reports. Pushing the rest of the state would send them, so wfctl pushes nothing.
- The history holds old reports, and wfctl can't read what a push address has. wfctl pushes nothing and says why.
- The remote is on another host, uses an SSH alias, is internal to an organization, or GitHub doesn't answer in time. wfctl treats it as not confirmed.
- There are no reports to send. wfctl doesn't contact GitHub, and the store exits 0.
- An unpushed commit added a report, and a later one deleted it. The report still counts, because a push sends both commits.
- The store runs outside any project. No project allows sync, so the reports stay local.
- The private folder would be inside the state repository, because of a pinned state dir or a link. wfctl refuses to write the report there and says why.
- `$HOME` is itself a Git repository. The private folder ignores everything in it, so the reports aren't committed.
- A reviewer can't write to the private folder. The agent saves its report with `wfctl relay`, as it does today.
- The store runs from the main branch's own checkout. The reports stay local, since wfctl can't tell that checkout from one where the agent moved the default branch.

## Requirements

### Functional Requirements

**Where reports are kept**

- **FR-001**: wfctl MUST keep every review report, every file built from one, and every held finding in a private folder outside the state repository. `run.json` stays in the state dir.
- **FR-002**: wfctl MUST choose the private folder and tell each reviewer where to write. The agent doesn't choose it.
- **FR-003**: Only the user MUST be able to read the private folder, and a Git repository above it MUST ignore its contents.
- **FR-004**: wfctl MUST refuse to write a report if the private folder is inside the state repository, and say why.
- **FR-005**: Every command that reads reports MUST check the private folder first and then the state dir. This covers `wfctl review check`, `wfctl review findings`, `wfctl relay`, the brief for the next round, and `wfctl measure`.

**What can leave the machine**

- **FR-006**: The state store MUST send reports only if `sync_security_findings` is `true` on the project's main branch. A missing, invalid, or unreadable setting means no.
- **FR-007**: wfctl MUST read the setting with the same protections as `file_security_findings`, so a branch can't turn it on for itself.
- **FR-008**: The state store MUST send reports only if the remote has exactly one push address and GitHub confirms that address is private. More than one address means no, and so does every other answer from GitHub, including no answer.
- **FR-009**: The state store MUST run both checks before it copies the reports, and again right before it pushes. It MUST push only to the exact address it checked, whatever git's config says by then. If the push addresses changed since the check, it MUST push nothing, keep the reports local, and say why.
- **FR-010**: The state store MUST send only the current project's reports.
- **FR-011**: The state store MUST leave a report out of its commit unless it copied that report itself after both checks passed. Deleting a report is the exception, and the store commits that.
- **FR-012**: If a push would send a commit that holds a report, other than the one the state store just built for reports that passed both checks, the state store MUST push nothing. It MUST check what each push address lacks, and treat an address it can't read as lacking every report in the history. It never rewrites the commit. The message names each project whose reports stopped the push. A commit that only deletes reports doesn't count.
- **FR-013**: If wfctl establishes that no report would go with it, the state store MUST push the rest of the state, whatever the setting or the remote.
- **FR-014**: The state store MUST NOT contact GitHub when there are no reports to send or check.

**What the user sees**

- **FR-015**: When sync is on and reports stay local, the state store MUST say why and exit 1. When sync is off, it exits 0. The worktree removal goes ahead in both cases.
- **FR-016**: wfctl MUST remove any username or token from a remote's address before printing it.
- **FR-017**: When the state repository already holds reports and the current project doesn't allow sync, `wfctl store state` MUST print one line with the count of this project's reports, saying the setting doesn't take them back. wfctl never deletes them.

**Settings and skills**

- **FR-018**: `sync_security_findings` and `file_security_findings` MUST be independent, and both off by default. `"file_security_findings": true` keeps its current meaning.
- **FR-019**: `wfctl check config` MUST report a `sync_security_findings` that isn't `true` or `false`.
- **FR-020**: A wfctl command MUST save a held finding in the private folder and print where it is.
- **FR-021**: The review and finding skills MUST hand findings to wfctl, and name no destination of their own.

## Key Entities

- **Private folder**: holds one project branch's reports and held findings. It uses the same layout as the state dir, so a copied report is found at the same path on another machine.
- **Sync setting**: one true or false value on the project's main branch.
- **Remote answer**: what GitHub says about one push address. Only "private" allows sync.

## Success Criteria

### Measurable Outcomes

- **SC-001**: With no setup, 0 reports reach the remote, whether the user runs the store or a worktree removal does.
- **SC-002**: All 12 forms the threat model lists under `Must keep catching` keep the reports off the remote, and all 3 under `Must let through` work.
- **SC-003**: A user who never turns sync on sees no new prompt, no new failure, and no call to GitHub. The one exception is a new failure when a push would send reports already in the history, or wfctl can't tell whether it would.
- **SC-004**: Every report written before the upgrade can still be read after it.
- **SC-005**: Whenever reports stay local because a check failed, the message names the reason.

## Validation Strategy

- `uv run wfctl verify` runs the test suite, ruff, mypy, the release note check, and the import check.
- Every test of the state store uses a throwaway repository with its own upstream, and a supplied answer in place of GitHub's. No test touches a real state repository.
- `uv run wfctl install-skills`, and then one review run with a Claude reviewer and a Codex reviewer, shows that both can write to the private folder or fall back to `wfctl relay`.
- `uv run wfctl check config` passes on this repository.

## Assumptions

- Pre-specify design context loaded from `design.md`, which the maintainer accepted on 2026-12-15.
- GitHub answers within the store's network timeout. If it doesn't, the reports stay local.
- Removing a worktree leaves its private folder in place, as it does its state dir.
- The command that saves a held finding is `wfctl review hold --title <title>`, and it reads the details from standard input. That way, the agent doesn't write the details to a file of its own first.
- Plan review and testing review reports stay in the spec folder, and `wfctl store specs` pushes them as it does today.
- The maintainer decides separately whether to turn sync on for wfctl or PFMS.
