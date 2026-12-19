# Workspace cleanup removes merged worktrees after saving their work

Contexts: session-continuity, evidence-and-derivation, install-and-drift, workmux

Auto-approve is on for this branch. Every gate below was answered by the agent from the issue, the maintainer's 2026-12-18 comment, and the code, and the maintainer reviews the answers at the PR.

## Problem Statement

A maintainer runs `/wfctl-workspace-cleanup` from the `main` checkout, and every worktree whose work merged is measured, stored, and removed, while every other worktree stays with a reason. A plain `workmux remove` saves the same final measurement, so a manual removal is as safe as the skill.

Who it's for: the maintainer, cleaning up after a batch of merged PRs. Success: no measurement or spec change lost, no worktree removed that still holds work, and one report saying what happened to each worktree. Both answers come from the issue's Goal and acceptance criteria.

## Recommended Direction

The work splits across three places, and each owns one part:

1. The removal hook (`wfctl hook worktree-remove`) gains `wfctl measure` before its spec push, so every removal saves the final measurement (`removal-hook-measures-branch.md`). A failed measurement warns and the removal goes ahead.
2. A new `wfctl cleanup` command decides which worktrees can go, from git and workmux (`merged-worktree-read-from-git.md`). With `--remove`, it measures and stores each branch first, keeps the worktree when either fails, runs `workmux remove`, and retries the state push once at the end (`design/1287-cleanup-saves-before-removal.md`).
3. The `wfctl-workspace-cleanup` skill and its slash command run `wfctl cleanup`, ask once, run `wfctl cleanup --remove`, and report. The skill holds no rule of its own, as the maintainer decided on 2026-12-17.

### Variations considered (idea-refine phase 1 and 2)

The approved direction is the one above. Each other variation was set aside for one reason:

- Hook only, with the skill calling `workmux remove` (the comment's proposal). We didn't take it alone because the issue's acceptance criteria keep a worktree whose spec push fails, and the hook lets that removal go ahead on purpose.
- Skill text runs every step. Set aside because the maintainer ruled out logic in a skill.
- Hand each save to the worktree's own session. Set aside because a worktree with no session has nobody to receive it.
- `workmux remove --gone`. Set aside because this repository doesn't delete branches on `origin`.
- A tracker-based merge check. Set aside because a merged PR doesn't show the commits made after the merge.

## Level 1: what the user sees

The command prints one line per worktree. These are the states it can reach, each with the line it prints, and each line is true in its state.

Dry run, `wfctl cleanup`:

```
remove  1212-isolate-shared-state   merged into main at e91ce57
keep    1278-acceptance-trace       an agent is working in it
keep    1183-acceptance-driven-scope  not merged into main
keep    1287-workspace-cleanup      not merged into main (no commits of its own yet)
keep    1232-maintainer-signs-unreviewed  uncommitted changes
keep    1221-example                2 commits after the merge
keep    wfctl-specs                 not a workmux worktree for a branch (specs-trunk has no merge into main)

1 to remove, 6 kept. Run `wfctl cleanup --remove` to remove them.
```

The main checkout never appears, since workmux marks it `is_main` and it's where the command runs.

Installed wfctl not current, with `--remove`:

```
✗ the installed wfctl doesn't match main, so removals would run an older hook — nothing removed
  Reinstall it from the main checkout, then run this again:
    uv tool install --force /home/pfms/wfctl
```

Outside wfctl's own repository the first line reads "the installed wfctl 0.32.0 is older than the latest release, 0.33.0", and the command is the upgrade line `wfctl doctor` already prints.

The fetch fails:

```
✗ couldn't fetch origin/main (…) — nothing removed, since a stale trunk can't show what merged
```

`--remove`, per worktree:

```
1212-isolate-shared-state
  ✓ measured
  ✓ specs pushed to origin/specs-trunk
  ✓ removed
1221-other
  ✗ kept — `wfctl store specs` couldn't push (…); run it again from that worktree
```

After the last removal:

```
✓ state pushed
```

or, when another process holds the state repository both times:

```
⚠ state not pushed — another process is using the state repository. Run `wfctl store state` once it's done.
```

Nothing to remove:

```
Nothing to remove — 6 worktrees kept.
```

A manual `workmux remove` adds one line to what the hook already prints, `✓ measured`, or `⚠ couldn't measure <branch> (…) — the measurement is older than the branch's last activity`.

Level-3 consequences of these states:

1. "an agent is working in it" and "uncommitted changes" read workmux's report, so the command needs `workmux list --json`, and a missing workmux stops the command.
2. "not merged into main" for a branch with no commits needs the first-parent test, not only reachability, since an empty branch is reachable from `main`.
3. "2 commits after the merge" needs a count, so the merge check finds the commits on the branch that `origin/main` doesn't have.
4. The installed-wfctl line needs two checks, one for wfctl's own repository and one for every other.
5. "✗ kept" names the failed command, so each save step reports its own failure separately from the removal.

The skill asks once, after showing the dry run: "Remove these 1 worktree(s)? Each removal deletes the worktree and its local branch." Asking once matches how the maintainer cleans up a batch, and every kept worktree is already explained, so there is nothing to decide per worktree. This answers the issue's open question 3.

## Boundaries and Ownership

- Git decides whether a branch's work is on the trunk and whether it gained commits afterward (`merged-worktree-read-from-git.md`).
- Workmux reports uncommitted changes and whether an agent is working, and removes the worktree.
- The removal hook decides what every removal saves, including the measurement (`removal-hook-measures-branch.md`).
- `wfctl cleanup` decides what a cleanup does when a save fails, and that it retries the state push once (`design/1287-cleanup-saves-before-removal.md`).
- The user runs any reinstall of wfctl. The command prints it and never runs it, since it changes the machine rather than the repository.

Answers to the issue's open questions:

1. Storing specs for another branch: `wfctl cleanup` calls the spec store with the branch from the `main` checkout, and the hook stores it again from inside the worktree. No `--branch` option is added to `wfctl store specs`.
2. An installed wfctl older than `main`: `wfctl cleanup --remove` stops before changing anything and prints the reinstall command.
3. Asking: once, for the whole list.

Answers to the handoff's questions: the measurement runs in the hook as well as in the command, and the state push is retried once by the command, never by the hook, since waiting belongs to #993.

## Level 3: checked and assumed

| checked | assumed |
|---|---|
| The hook calls `_spec_store.store(spec_dir, branch, repo_root)`, so storing another branch needs no new store code (`wfctl/cli.py`, `worktree_remove_cmd`). | `workmux remove -k <handle>` removes a clean worktree with no confirmation prompt when no terminal is attached, checked 2026-12-18. The plain form prompts and aborts with exit 0, so the cleanup uses `-k` and deletes the branch itself. |
| `wfctl measure` takes a branch and writes `measurement.json` into its spec folder (`_measure/_collect.py`). | The hook can run `measure` in-process before its unsaved-work checks without changing what they refuse. In particular, an in-tree spec folder compared with the main checkout's copy now has a new `measurement.json`, and the comparison must not read that as a difference that stops the removal. The plan has to order the measurement against `copy_out`. |
| Measuring after removal still finds transcripts through the guessed sibling folder and commits through `origin/<branch>` (`_claude.py`, `log_folders`; `_sources.py`, `commit_records`). | The installed package's files can be compared with the trunk's by Git blob hash cheaply enough to run each time. |
| `workmux list --json` reports `is_main`, `has_uncommitted_changes`, and `agent_statuses` with values `working` and `done`. | `agent_statuses` reads `working` while an agent is mid-turn and not only while it is typing. |
| The guard allows `workmux remove` aimed at another worktree (`_WORKMUX_OK`). | A spec store push from the `main` checkout reaches the same remote as one from the worktree. |
| The state store reports a held lock as `busy` (`_state_store.py`). | |
| `wfctl measure` took about 5 seconds on one branch. | |

## Key Assumptions to Validate

- [x] `workmux remove -k` needs no prompt answered. Checked 2026-12-18 in a throwaway repository with stdin closed.
- [ ] Measuring in the hook doesn't create a spec-file difference that stops a removal — a test with an in-tree spec folder.
- [ ] The installed-package comparison takes under a second — time it on this repository.
- [ ] `agent_statuses` reads `working` for an agent waiting on a tool — check it in the walkthrough.

## MVP Scope

In:

1. The removal hook measures before its spec push.
2. `wfctl cleanup` and `wfctl cleanup --remove`, with the keep reasons, the save-first rule, the installed-wfctl check, and the single state-push retry.
3. The `wfctl-workspace-cleanup` skill and slash command under `wfctl/agents/`, installed by `wfctl install-skills`.
4. A release note, `changes/1287.addition.md`.

Out: everything in Not Doing.

## Not Doing (and Why)

- Deleting state folders — #932 owns it, and the skill can call its command once it ships.
- Making the state store wait for another process — #993 owns it.
- Deleting branches on `origin` — out of the issue's scope, and the merge check doesn't need it.
- A `--branch` option on `wfctl store specs` — the cleanup command calls the store directly, so no user needs it.
- A tracker check for squash-merge repositories — this repository merges with merge commits, and a squash repository keeps every worktree safely until one asks.
- Running the reinstall for the user — it changes the machine, which is the user's call.

## Software design decisions

- docs/architecture/merged-worktree-read-from-git.md — git decides whether a worktree's work is merged, and workmux reports whether it is in use
- docs/architecture/removal-hook-measures-branch.md — the removal hook measures before its spec push, and a failed measurement warns
- docs/architecture/design/1287-cleanup-saves-before-removal.md — a `wfctl cleanup` command saves each branch before removing its worktree

The install-and-drift and workmux contexts make no structural choice, and each carries a claim saying so in the spec folder. install-and-drift also carries a boundary answer, since the skill ships through the existing install.

## Open Questions

None that block the spec. The four assumptions above are checked in the plan and the first walkthrough.
