# Store the state dir when a worktree is removed

Contexts: session-continuity

## Problem Statement

When a worktree is removed, the branch's last session state reaches the state
dir's remote, if the user has made the state dir a Git repository.

## Recommended Direction

The `wfctl store state` command commits everything that changed in the state
dir, fetches, rebases onto the upstream, and pushes. The worktree removal hook
runs the same code as its last step, after it saves unsaved work and writes the
worktree-span event. As a result, every repository already wired to the hook
gets it, with no edit to `.workmux.yaml`.

wfctl commits only when the top folder of the state dir's repository is the
state dir itself or `$XDG_STATE_HOME/wfctl`. If `WFCTL_STATE_DIR` is set, that
folder is the only one allowed. This keeps wfctl from running `git add -A` in a
repository it doesn't own, such as a dotfiles repository at `$HOME`.

If the push or the rebase fails, wfctl prints a warning, and the removal goes
ahead. The commit message is `store state from <hostname> (<branch>)`.

## Behavior

The command prints one line for each outcome:

| Outcome | Line | Exit |
|---|---|---|
| The state dir isn't a Git repository | `ℹ state dir isn't a Git repository, so there's nothing to store`, then the path | 0 |
| The state dir is inside a repository wfctl doesn't own | `⚠ state dir is inside /home/u, a repository wfctl doesn't own, so nothing was committed` | 0 |
| Nothing new to store | `✓ state is stored; origin/main has everything` | 0 |
| Committed and pushed | `✓ committed 3 files in the state dir and pushed them to origin/main (a1b2c3d)` | 0 |
| The branch has no upstream | `⚠ committed 3 files (a1b2c3d), but the state dir's branch has no upstream, so they aren't backed up` | 0 |
| The push failed | `⚠ committed 3 files (a1b2c3d) but couldn't reach origin (Could not resolve host). They're still in the state dir; `wfctl store state` sends them later` | 1 |
| The rebase hit a conflict | `⚠ committed 3 files (a1b2c3d), but origin changed pfms/42-x/session-summary.md too. The rebase was undone and nothing was pushed` | 1 |
| A rebase, merge, or conflict was already in progress | `⚠ the state dir has an unfinished rebase, merge, or conflict, so wfctl didn't touch it` | 1 |
| The commit failed | `⚠ couldn't commit in the state dir: <git's message>` | 1 |

On a rebase conflict, wfctl runs `git rebase --abort` and keeps the local
commit, so the next run tries again.

Exit 1 matters only when you run the command yourself. The removal hook prints
the same line and never stops a removal over it.

## Boundaries and Ownership

- The user decides whether the state is synced, by creating the repository and
  its upstream. wfctl pushes only to that upstream.
- wfctl checks on each run whether it may commit there, from where the
  repository's top folder sits.

## Software design decisions

- docs/architecture/design/982-state-store-shares-git-basics.md — the state store reuses the spec store's git basics

The level-2 decision is `docs/architecture/state-commit-needs-own-repo.md`,
which is accepted.

## Key Assumptions to Validate

- [ ] Making the spec store's git basics public adds no line to the import-check
  baseline. Run `.github/scripts/check_imports.py` to confirm.
- [ ] `git rebase` keeps both sides of a `*.jsonl` file under `merge=union`.
  Confirm it with a test using two clones.

## MVP Scope

In scope:

1. The `wfctl store state` command.
2. The new last step in the removal hook.
3. A test guard so no test commits in a real state repository.
4. The release note.
5. An end-to-end check with `workmux add` and `workmux remove`.

## Not Doing (and Why)

- A new line in the seeded `.workmux.yaml` hook. The seed is written once and
  never updated, so existing repositories would never get the line. The
  existing hook step covers every wired repository instead. This departs from
  Proposal 2 in #982, and the PR body says why.
- Pulling the state at session start. `sync.sh` already does it, and #982
  doesn't ask for it.
- Replacing `sync.sh`. `wfctl store state` can replace its push half later, and
  that's the user's call.
- A `doctor` check for unpushed state. That's separate work.

## Open Questions

None.
