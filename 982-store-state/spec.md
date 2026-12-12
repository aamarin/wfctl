# Feature Specification: Store the state dir when a worktree is removed

**Feature Branch**: `982-store-state`
**Created**: 2026-12-05
**Status**: Draft
**Input**: `design.md` in this folder, from the #982 brainstorm

## Clarifications

### Session 2026-12-05

- Q: What happens when two stores run at once, such as the removal hook and
  `sync.sh push` from `SessionEnd`? → A: No lock of wfctl's own. The run that
  loses to git's lock prints that another Git process is using the state dir,
  exits 1, and the next run sends what it missed (FR-012).
- Q: What does a run print when it has nothing new to commit but pushes
  commits an earlier run left unpushed? → A: `✓ pushed N commits to
  <upstream> (<short sha>)`, exit 0 (FR-004, FR-006).
- Q: Should refused credentials get their own line, apart from an unreachable
  remote? → A: No. Every failed fetch or push prints one line carrying git's
  reason, which already says whether it was the network or the credentials
  (FR-007).
- Q: What happens when the state repository isn't on a branch (detached
  `HEAD`)? → A: wfctl changes nothing, prints that the state dir isn't on a
  branch, and exits 1, since a commit there belongs to no branch and has
  nowhere to push (FR-004).
- Q: What does the commit message name when there's no branch or no hostname?
  → A: `no branch` and `unknown host` (FR-013).

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Removing a worktree backs up its last session state (Priority: P1)

A user who has made the state dir a Git repository with an upstream removes a
worktree with `workmux remove`. Currently, the push that backs up the state
runs from a Claude `SessionEnd` hook, and `workmux remove` can end the session
before that hook runs. With this change, the removal hook commits and pushes
the state dir itself as its last step, so the branch's final state reaches the
remote before the worktree is gone.

**Why this priority**: This is the bug #982 reports. If the machine goes away
right after the removal, such as a codespace deleted after cleanup, the
branch's last state is lost.

**Independent Test**: Give a worktree a state dir that is a temporary
repository with a bare remote, change a state file, run the removal hook, and
check that the bare remote holds a commit with that change and the
worktree-span event.

**Acceptance Scenarios**:

1. **Given** a state repository with an upstream and changed files, **When**
   the worktree is removed, **Then** the remote holds one new commit with every
   changed file, including the worktree-span event the removal wrote.
2. **Given** a remote that can't be reached, **When** the worktree is removed,
   **Then** the removal prints a warning and goes ahead, and the commit stays in
   the state dir for the next run.
3. **Given** a state dir that isn't a Git repository, **When** the worktree is
   removed, **Then** the removal prints one line saying there's nothing to
   store and goes ahead as before.

---

### User Story 2 - The user stores the state on demand (Priority: P2)

A user runs `wfctl store state` beside `wfctl store specs` and `wfctl store
reviews`, such as after a failed push at removal. The command commits what
changed, fetches, rebases onto the upstream, pushes, and prints one line saying
what happened. Its exit code is 1 when state was committed but couldn't be
pushed, or when nothing could be committed because of an error.

**Why this priority**: The removal hook's warning tells the user to run the
command later, so the command has to exist on its own.

**Independent Test**: Run `wfctl store state` against a temporary state
repository in each of the outcomes in FR-004 and compare the printed line and
the exit code.

**Acceptance Scenarios**:

1. **Given** changed files and a reachable upstream, **When** the user runs
   `wfctl store state`, **Then** it prints `✓ committed 3 files in the state
   dir and pushed them to origin/main (a1b2c3d)` and exits 0.
2. **Given** nothing changed and nothing unpushed, **When** the user runs it,
   **Then** it prints `✓ state is stored; origin/main has everything` and exits
   0.
3. **Given** the remote changed the same file, **When** the user runs it,
   **Then** wfctl undoes the rebase, keeps the local commit, pushes nothing,
   names the file, and exits 1.

---

### User Story 3 - wfctl never commits in a repository it doesn't own (Priority: P1)

A user's state dir sits inside a larger repository, such as a dotfiles
repository at `$HOME`. If wfctl ran `git add -A` there, it would commit files
that aren't wfctl's and push them to a remote chosen for something else. So
wfctl commits only when the top folder of the repository is the state dir
itself or `$XDG_STATE_HOME/wfctl`.

**Why this priority**: A wrong commit here publishes the user's private files,
and it can't be undone once pushed.

**Independent Test**: Create a repository at a fake `$HOME` that contains the
state dir, run `wfctl store state`, and check that the outer repository's
`HEAD` and index are unchanged.

**Acceptance Scenarios**:

1. **Given** a state dir inside a repository rooted at `/home/u`, **When** the
   user runs `wfctl store state`, **Then** it prints `⚠ state dir is inside
   /home/u, a repository wfctl doesn't own, so nothing was committed` and exits
   0.
2. **Given** `WFCTL_STATE_DIR` pinned to a folder below a repository rooted at
   `$XDG_STATE_HOME/wfctl`, **When** the user runs it, **Then** wfctl refuses
   as in scenario 1, because only the pinned folder counts as wfctl's.

---

### Edge Cases

- If the state dir has a rebase, merge, cherry-pick, or revert in progress,
  or files with unresolved conflicts, wfctl changes nothing, prints `⚠ the
  state dir has an unfinished rebase, merge, or conflict, so wfctl didn't
  touch it`, and exits 1. A conflicting `git stash apply` leaves conflicted
  files with no rebase or merge in progress, and committing them would push
  the conflict markers.
- If two machines appended to the same `*.jsonl` event log, the state
  repository's `merge=union` rule keeps both lines during the rebase, so there
  is no conflict.
- If an earlier commit was never pushed and nothing new changed, the push sends
  it (issue #982 Decision 2).
- If the commit fails, such as when a `pre-commit` hook in the state repository
  rejects it, wfctl prints `⚠ couldn't commit in the state dir: <git's
  message>` and exits 1.
- If `WFCTL_STATE_DIR` points at a folder that doesn't exist, wfctl prints the
  not-a-repository line rather than a traceback.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST provide `wfctl store state`, listed in `wfctl store
  --help` beside `store specs` and `store reviews`.
- **FR-002**: wfctl MUST commit in the state dir's repository only when its top
  folder, compared as resolved paths, is the state dir or
  `$XDG_STATE_HOME/wfctl` (`~/.local/state/wfctl` when `XDG_STATE_HOME` is
  unset). If `WFCTL_STATE_DIR` is set, the pinned folder is the only allowed top
  folder. A sibling folder whose path starts with the same text, such as
  `wfctl-old`, MUST NOT match.
- **FR-003**: When it may commit, wfctl MUST stage every change in the
  repository, including untracked files and other branches' folders, commit it
  with the message `store state from <hostname> (<branch>)`, fetch the
  upstream, rebase onto it when it has moved, and push. FR-006 says when the
  fetch is skipped. wfctl MUST push only to a branch: an upstream whose
  `branch.<name>.merge` doesn't start with `refs/heads/`, or that
  `git check-ref-format` refuses, counts as no upstream. The push runs inside
  wfctl, where the worktree guard can't see it, and an upstream naming the
  review notes ref would otherwise let an agent push a note through the store.
  Before rebasing, wfctl MUST check that the checkout is still the branch it
  read, and report another Git process if not. The rebase MUST name the
  branch, so it never rewrites another one, MUST NOT move any other local
  branch, whatever `rebase.updateRefs` is set to, and MUST refuse a file
  another session changed during the fetch rather than stash it, whatever
  `rebase.autoStash` is set to. Both before rebasing and before pushing, wfctl
  MUST check that the branch still holds the commit the line names, and report
  another Git process if not. The push MUST send that checked commit and only
  the branch, whatever `push.followTags` is set to. The store MUST NOT delete
  any ref in the state dir.
- **FR-004**: wfctl MUST print exactly one of these lines and exit with its
  code:

  | Outcome | Line | Exit |
  |---|---|---|
  | Not a Git repository | `ℹ state dir isn't a Git repository, so there's nothing to store`, then the path | 0 |
  | Inside a repository wfctl doesn't own | `⚠ state dir is inside <top folder>, a repository wfctl doesn't own, so nothing was committed` | 0 |
  | Nothing new to store | `✓ state is stored; <upstream> has everything`, or `✓ state is stored; nothing is waiting to be pushed` when the branch has no upstream | 0 |
  | Nothing new to commit, but unpushed commits were pushed | `✓ pushed N commits to <upstream> (<short sha>)` | 0 |
  | Committed and pushed | `✓ committed N files in the state dir and pushed them to <upstream> (<short sha>)` | 0 |
  | No upstream | `⚠ committed N files (<short sha>), but the state dir's branch has no upstream, so they aren't backed up` | 0 |
  | Fetch or push failed | `⚠ committed N files (<short sha>) but the push failed (<git's reason>). They're still in the state dir` | 1 |
  | Rebase conflict | `⚠ committed N files (<short sha>), but origin changed <file> too. The rebase was undone and nothing was pushed` | 1 |
  | Rebase stopped for another reason | `⚠ committed N files (<short sha>), but the rebase stopped (<git's reason>). It was undone and nothing was pushed` | 1 |
  | Rebase, merge, or conflict in progress | `⚠ the state dir has an unfinished rebase, merge, or conflict, so wfctl didn't touch it` | 1 |
  | Another process started a rebase or merge after the commit | `⚠ committed N files (<short sha>), but another process started a rebase or merge in the state dir, so wfctl left it alone and nothing was pushed` | 1 |
  | The repository isn't on a branch (detached `HEAD`) | `⚠ the state dir isn't on a branch, so wfctl didn't touch it` | 1 |
  | Another Git process holds the repository, switched its checkout during the fetch, or moved the branch off this run's commit | `⚠ another Git process is using the state dir, so nothing was stored. Run `wfctl store state` again in a moment`, or `⚠ committed N files (<short sha>), but another Git process is using the state dir, so nothing was pushed. Run `wfctl store state` again in a moment` when the run committed first | 1 |
  | Commit failed | `⚠ couldn't commit in the state dir: <git's message>` | 1 |

  When the run committed nothing but earlier commits are unpushed, the six
  lines that start `committed N files (<short sha>)` start `N unpushed
  commits (<short sha>)` instead, such as `⚠ 2 unpushed commits (a1b2c3d), but
  the state dir's branch has no upstream, so they aren't backed up`. When the
  run stopped before it could tell what the upstream holds, such as an
  unreachable remote with no tracking ref, they start `the state dir's branch
  (<short sha>)` instead, since a count would be a guess. The other lines
  don't change.
- **FR-005**: When a rebase stops, whether on a conflict or for any other
  reason, such as a file another session changed during the fetch, wfctl MUST
  abort the rebase, keep the local commit, and push nothing, and the repository
  MUST have no rebase of its own in progress afterwards. If `git rebase
  --abort` fails, the line MUST add `Run git rebase --abort in <top folder>`
  in place of "It was undone". A rebase or merge another process started
  during the run isn't wfctl's: wfctl MUST leave it in place, push nothing,
  and print the another-process line from FR-004. The push sends the commit
  the branch points to rather than `HEAD`, since another process's rebase
  moves `HEAD` before it moves the branch.
- **FR-006**: When there is nothing new to commit but the branch is ahead of its
  upstream, wfctl MUST push the earlier commits. When the branch is not ahead of
  its upstream as git last fetched it, wfctl MUST print the nothing-new line
  without fetching, so an offline removal with nothing to send prints no
  warning. When it does reach the remote, wfctl MUST ask the remote for the
  upstream branch's commit, fetch it by name unless the tracking ref already
  points at it, and compare against that commit, rather than read the
  tracking ref. The fetch brings a tracking ref left behind level, so a later
  offline run with nothing to send stays quiet. A tracking
  ref can be stale: a fetch keeps it after its branch is deleted on the
  remote, never updates one a negative refspec excludes, and doesn't exist
  when no fetch refspec maps the upstream. A branch the remote doesn't list
  is created by the push. With no tracking ref at all, nothing local shows
  whether the branch is ahead, so such a run reaches the remote every time,
  and an offline one warns.
- **FR-007**: Every failed fetch or push, whether the remote is unreachable or
  refuses the credentials, MUST print the one push-failed line from FR-004 with
  git's own reason, exit 1, and keep the commit. wfctl MUST NOT sort the failure
  by matching git's error text, since git's reason already says which it is.
- **FR-008**: Every git call MUST run without a prompt for a password or a host
  key and under the network timeout the spec store uses, so a removal never
  waits on input.
- **FR-009**: The worktree removal hook MUST run the same code as its last step,
  after it saves unsaved work and writes the worktree-span event. It MUST print
  the store's line and MUST NOT change its own exit code because of the store's
  outcome.
- **FR-010**: The seeded `.workmux.yaml` hook and `wfctl/install/_workmux.py`
  MUST NOT change. The removal hook that existing repositories already run
  carries the new step.
- **FR-011**: The test suite MUST fail a test whose state repository is outside
  the test's `tmp_path` before wfctl commits there, and MUST keep failing a test
  whose remote is outside `tmp_path` before any fetch or push.
- **FR-012**: wfctl MUST NOT take a lock of its own. If another Git process
  holds the state repository's lock, such as `sync.sh push` run by Claude's
  `SessionEnd` hook at the same moment as the removal, wfctl MUST recognize
  git's lock message and print the another-Git-process line from FR-004
  instead of git's raw error, followed by a second line, `If no Git process is
  running, delete <lock file>`, since git fails the same way on a lock a
  crashed process left behind. The next run sends whatever this one missed. A
  lock of wfctl's own is #993.
- **FR-013**: The `<branch>` in the commit message is the branch of the
  checkout the command runs in. Outside any checkout, or on a detached `HEAD`
  there, it reads `no branch`. If the hostname can't be read, `<hostname>`
  reads `unknown host`.

### Key Entities

- **State dir**: the folder `wfctl state-dir` prints, holding each branch's
  event log, session summary, verify results, and review records.
- **State repository**: the Git repository the user made of the state dir, with
  an upstream the user chose. wfctl creates neither.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: After `workmux remove` on a worktree whose state dir is a
  repository with a reachable upstream, the upstream holds the branch's final
  state, including the worktree-span event, in 100% of runs.
- **SC-002**: No run of `wfctl store state` or of the removal hook creates a
  commit in a repository whose top folder isn't an allowed one.
- **SC-003**: No store outcome stops a worktree removal.
- **SC-004**: With an unreachable remote, each fetch or push the state store
  makes ends within the network timeout the spec store already uses (60
  seconds), and no git call waits on input.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with the cases in `test-plan.md` for each FR.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `.github/scripts/check_imports.py` with no new baseline line, since the state
  store reuses the spec store's git helpers.
- The release note `changes/982.addition.md`, checked by `wfctl verify`.
- One end-to-end run before the PR: `workmux add` a throwaway worktree, point
  its state dir at a temporary repository with a bare remote, change a state
  file, `workmux remove`, and read the bare remote's log.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- design.md replaces the issue's Proposal 2, which put `wfctl store state` in
  the seeded `.workmux.yaml` hook. The seed is written once and never updated,
  so existing repositories would never get the new line. The PR body says why.
- The state store commits everything in the state repository, including the
  untracked files the removal hook saves under `unsaved/`, as issue #982
  Decision 1 asks. A file over the remote's size limit, such as GitHub's 100MB,
  blocks every later push until the user removes it, and an untracked file
  holding a secret reaches the user's remote. The user chose that remote as
  private enough for session state, and `.gitignore` in the state repository
  is how they keep a file out.
