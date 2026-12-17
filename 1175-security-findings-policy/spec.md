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
- Q: What happens to a file when wfctl can't establish that it's safe to push? → A: It stays on the machine, and the store says which files stayed and why. This includes ordinary files that are in a folder called `reviews` or `held-findings`, such as source code saved from a removed worktree. They're no longer backed up to the state repository. Basis: the maintainer accepted this cost on 2026-12-15, since a pushed report can't be taken back.
- Q: Can the store print a step that releases a file it kept? → A: No. A user who follows anything the store prints can't send a report that failed a check. Basis: the maintainer required this on 2026-12-15.
- Q: What is the exit code when a reviewer left a copy of another folder among the reports? → A: 0, if this checkout is the only one that wrote to the branch's own private folder. The copy stays, the store names it, and the branch's own reports are sent. Basis: the maintainer approved this case on 2026-12-15. The copy isn't one of the branch's reports, so nothing the user asked to sync is missing.

## Partial delivery

#1175 is a partial delivery. The maintainer decided on 2026-12-16 to deliver only the security guarantees that are established, to turn off any path that sends reports and can't guarantee where they go, and to move the rest to a follow-up issue, #1261. This section wins over the rest of the spec where they differ.

**Delivered now**

1. Reports and held findings stay on the machine, whatever `sync_security_findings` is set to. No code in the state store sends one.
2. The rest of the state still syncs, and wfctl refuses a push that would send a report already in the history.
3. If the main branch sets `sync_security_findings` to `true` and there are reports, the store keeps them, says this version doesn't send them, and exits 1. A worktree removal goes ahead.

**Outstanding, kept as written for the follow-up issue**

1. Sending reports to one confirmed private address: User Story 2, FR-006, FR-008, FR-009, FR-010, and the part of FR-014 about asking GitHub. FR-006 to FR-010 hold today only because nothing is sent.
2. FR-025: wfctl names the command that downloads the trunk's `wfctl.json`. Today the named command doesn't always download it in a partial clone. Reading the setting still uses no network.
3. FR-026: the store contacts only an address it has checked. Today wfctl gives git only a checked address, follows no submodule, and refuses a partial clone, but it can't rule out that the user's git settings or the remote's server make git contact another address. No report goes with it.
4. FR-027: the next store can run after Ctrl-C. Today Ctrl-C reaches every program the store started, but a rebase it interrupts stays unfinished.

**Workarounds, also in `docs/reference.md`**

1. After Ctrl-C during a rebase, run `git rebase --abort` in the state repository, then run the store again.
2. In a partial clone, run `git show refs/remotes/origin/main:wfctl.json` in the project, with the trunk's name in place of `main`.

The PR doesn't close #1175 unless the maintainer says so.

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

**Outstanding**: this story moves to the follow-up issue. See Partial delivery.

A maintainer turns sync on in the project's main branch. Contributors whose state repository is private on GitHub get their reports on their other machines. Everyone else's reports stay local, and wfctl says why.

**Why this priority**: Sync is useful, but it's safe only once Story 1 is in place.

**Independent Test**: Turn the setting on in a throwaway project, and run the state store once for each answer GitHub can give.

**Acceptance Scenarios**:

1. **Given** sync is on, the remote has one push address, and GitHub confirms it's private, **When** the state store runs, **Then** it pushes this project's reports with the rest of the state and exits 0.
2. **Given** sync is on, and the remote has more than one push address or GitHub doesn't confirm the one it has, **When** the state store runs, **Then** it pushes the rest of the state, keeps the reports local, says why, and exits 1.
3. **Given** the machine holds reports from a second project, **When** the store runs from the first one, **Then** it doesn't send the second project's reports.
4. **Given** the remote becomes public after the reports are copied, **When** the store is about to push, **Then** it pushes nothing and says why.
5. **Given** sync is on, and a reviewer left a copy of some source code in a run's folder, **When** the store runs, **Then** it sends the branch's reports, keeps the files in the copy's own `reviews` folder, names them, and exits 0.
6. **Given** sync is on, and wfctl can't tell which checkout wrote a branch's reports, **When** the store runs, **Then** it keeps them, says which files stayed and why, prints no step that would send them, and exits 1.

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
- Someone made a link at the name of the copy wfctl keeps of a report, and it leads into the state repository. wfctl replaces the link with the copy, so nothing goes through it.
- `$HOME` is itself a Git repository. The private folder ignores everything in it, so the reports aren't committed.
- A reviewer can't write to the private folder. The agent saves its report with `wfctl relay`, as it does today.
- A file saved from a removed worktree was in a folder called `reviews`, such as `src/reviews/index.ts`. wfctl can't tell it from a report, so it stays on the machine, and the store lists its folder.
- A branch has `reviews` or `held-findings` after the first part of its name, such as `a/reviews/b`. Its handoff and other state stay on the machine, and the store lists them. Its reports still sync if every check passes.
- A checkout moves to another disk, so wfctl no longer recognizes it as the one that wrote the older reports. Those reports stay on the machine, and reports on a new branch sync as usual.
- The store runs from the main branch's own checkout. The reports stay local, since wfctl can't tell that checkout from one where the agent moved the default branch.

## Requirements

### Functional Requirements

**Where reports are kept**

- **FR-001**: wfctl MUST keep every review report, every file built from one, and every held finding in a private folder outside the state repository. `run.json` stays in the state dir.
- **FR-002**: wfctl MUST choose the private folder and tell each reviewer where to write. The agent doesn't choose it.
- **FR-003**: Only the user MUST be able to read the private folder, and a Git repository above it MUST ignore its contents.
- **FR-004**: wfctl MUST refuse to write a report if the private folder is inside the state repository, and say why.
- **FR-028**: When wfctl writes a report, or a copy of one, it MUST NOT write through a link at that file's name. This covers only the files wfctl writes. A reviewer writes its own report with its own tools, and a link someone made at that report's name is an accepted risk, as the maintainer decided on 2026-12-17.
- **FR-005**: Every command that reads reports MUST check the private folder first and then the state dir. This covers `wfctl review check`, `wfctl review findings`, `wfctl relay`, the brief for the next round, and `wfctl measure`.

**What can leave the machine**

- **FR-006** (outstanding, see Partial delivery): The state store MUST send reports only if `sync_security_findings` is `true` on the project's main branch. A missing, invalid, or unreadable setting means no.
- **FR-007**: wfctl MUST read the setting with the same protections as `file_security_findings`, so a branch can't turn it on for itself.
- **FR-008** (outstanding, see Partial delivery): The state store MUST send reports only if the remote has exactly one push address and GitHub confirms that address is private. More than one address means no, and so does every other answer from GitHub, including no answer.
- **FR-009** (outstanding, see Partial delivery): The state store MUST run both checks before it copies the reports, and again right before it pushes. It MUST push only to the exact address it checked, whatever git's config says by then. If the push addresses changed since the check, it MUST push nothing, keep the reports local, and say why.
- **FR-010** (outstanding, see Partial delivery): The state store MUST send only the current project's reports. It sends a report only if marks wfctl wrote show that this checkout, and no other, wrote to every folder that could be the branch's private folder. If a mark is missing, names another checkout, or can't be read, the files stay.
- **FR-011**: The state store MUST leave a report out of its commit unless it copied that report itself after both checks passed. Deleting a report is the exception, and the store commits that.
- **FR-012**: If a push would send a commit that holds a report, other than the one the state store just built for reports that passed both checks, the state store MUST push nothing. It MUST check what each push address lacks, and treat an address it can't read as lacking every report in the history. It never rewrites the commit. The message names each project whose reports stopped the push. A commit that only deletes reports doesn't count.
- **FR-013**: If wfctl establishes that no report would go with it, the state store MUST push the rest of the state, whatever the setting or the remote. A file that wfctl can't tell from a report isn't part of the rest.
- **FR-014**: The state store MUST NOT contact GitHub when there are no reports to send or check.
- **FR-022**: wfctl MUST decide whether a file can hold a report from its path alone. Any file under a `reviews` or `held-findings` folder, in any letter case, counts as a report at any depth, unless it's one of the files that hold only commits and counts. That includes the first two folders, which are usually a project and a branch, since a `WFCTL_STATE_DIR` inside the state repository has neither. Nothing else on disk changes the answer.

**What the user sees**

- **FR-015**: When sync is on and reports stay local, the state store MUST say why and exit 1, with two exceptions that exit 0: reports whose run isn't complete, and files in a folder inside the branch's own reviews whose writer wfctl can't confirm, when this checkout is the only one that wrote to the branch's private folder. When sync is off, it exits 0. If a push would send a report, FR-012 applies, and the exit code is 1 whatever the setting. The worktree removal goes ahead in every case.
- **FR-016**: The state store MUST NOT print a remote's address or any part of it, and MUST NOT print what git, ssh, a hook, or `gh` said about a failure. It names the remote, or the push address by its position in the list `git remote get-url --push --all` prints. It gives the cause from a fixed list in wfctl, with what to check next. If no cause on the list matches, or more than one does, it MUST say it can't tell why, and name a command that shows the error, sends nothing, and commits no report. The same holds for git's error when it can't read the trunk's `wfctl.json`. The command MUST be one for the call that failed. If no single command shows that call's error, the store says so. Git MUST NOT ask for a login on the terminal during a store, since the question holds the address. This requirement doesn't cover the programs the user has set up for git, such as a login helper, a password program, ssh, or a hook. They can write an address to the user's terminal, and the maintainer accepted that limit on 2026-12-16. If an address holds a line break or another control character, whether from the remote's own setting or a rewrite rule, the store MUST contact nothing and say so. The maintainer decided this on 2026-12-16, after three corrections that hid only the password each missed an address.
- **FR-025** (outstanding, see Partial delivery): Reading a setting from the trunk MUST NOT use the network. If the clone lacks the trunk's `wfctl.json`, the setting counts as one wfctl can't read, and wfctl names the command that downloads the file.
- **FR-026** (outstanding, see Partial delivery): Only the state store's own fetch and push, including the check of what the remote has, MAY use the network, and only for an address the store has checked. They MUST NOT follow a submodule. The store MUST refuse a state repository that is a partial clone, commit nothing, exit 1, and say how to convert it. A hook that runs during any other call can't use git's network.
- **FR-027** (outstanding, see Partial delivery): Ctrl-C during a store MUST reach every program the store started, so git can remove its own lock and the next store can run.
- **FR-017**: When the state repository already holds reports and the current project doesn't allow sync, `wfctl store state` MUST print one line with the count of this project's reports, saying the setting doesn't take them back. wfctl never deletes them.
- **FR-023**: When the state store keeps a file because wfctl can't establish that it's safe to push, it MUST print the reason, how many files stayed, and where they are. This covers files in the state repository and in the private folder, whatever the setting, except private reports when sync is off.
- **FR-024**: Nothing the state store prints may lead to a report being sent without passing every check. It MUST NOT print a step that changes who wfctl thinks wrote a report, or that moves, renames, or commits a file it kept. A step it does print, such as undoing a rebase or running the store again, MUST leave every check in place.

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
- **SC-002**: All 8 forms that `review-reports-stay-local.md` lists under `Must keep catching` keep the reports off the remote, and both under `Must let through` work.
- **SC-003**: A user who never turns sync on sees no new prompt, no new failure, and no call to GitHub. The store may print a line naming files it kept. The one exception is a new failure when a push would send reports already in the history, or wfctl can't tell whether it would.
- **SC-004**: Every report written before the upgrade can still be read after it.
- **SC-005**: Whenever the store keeps a file because a check failed, the message names the reason and the files.
- **SC-006**: For every line the store can print, following it sends 0 reports that failed a check.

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
