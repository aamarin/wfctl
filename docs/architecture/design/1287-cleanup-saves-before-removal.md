---
status: proposed
governs: session-continuity, evidence-and-derivation
---

# A cleanup command saves each branch before removing its worktree

## Context

The maintainer decided on 2026-12-17 that the cleanup skill only calls commands, and any logic it needs goes into a command. The issue asks that a failed measurement or spec push keeps the worktree and names the failed command, and that a skipped state push is retried once at the end. The removal hook lets a removal go ahead when the spec push fails, because the commit stays in the spec store on disk (`removal-hook-measures-branch.md` keeps that). So the stricter rule has to run before `workmux remove` starts, and only when the cleanup starts the removal.

`merged-worktree-read-from-git.md` sets which worktrees can be removed.

## Verified

- The removal hook calls `_spec_store.store(spec_dir, branch, repo_root)` (`wfctl/cli.py`, `worktree_remove_cmd`), so the store already takes a branch, and only the command line lacks one.
- `wfctl measure` takes a branch and writes into that branch's spec folder (`wfctl/evidence/_measure/_collect.py`, `collect`).
- `workmux list --json` reports `branch`, `path`, `is_main`, `has_uncommitted_changes` and `agent_statuses` for every worktree, run on 2026-12-18.
- The worktree guard allows `workmux remove` aimed at another worktree (`_WORKMUX_OK` in `wfctl/guard/_guard.py`), and the hook then runs as a child of workmux, where the guard doesn't see it.
- `wfctl measure` took about 5 seconds on `1212-isolate-shared-state`.

## Assumed

- `workmux remove -k <handle>` removes a clean worktree without asking for confirmation when no terminal is attached. A plain `workmux remove` asks, because it compares the branch with the local `main`, which is usually behind `origin/main`. With no terminal it aborts and still exits 0. Both were checked on 2026-12-18.
- A spec store push from the `main` checkout reaches the same remote as one from the worktree, since the spec store is one repository outside both.

## Direct baseline

The skill runs, for each worktree it chose, `wfctl measure <branch>`, then a new `wfctl store specs --branch <branch>`, then `workmux remove <handle>`, and `wfctl store state` once at the end. The rules for which worktree to remove, what a failure means, and what to report live in the skill text.

## Decision

A new `wfctl cleanup` command in the session continuity package does the work in two modes:

1. With no option, it fetches the trunk and prints each worktree as "remove" or "keep" with the reason, and changes nothing.
2. With `--remove`, it reads the same list again. For each worktree it can remove, it measures the branch and stores its spec folder. If either fails, it keeps that worktree, names the failed command, and moves to the next one. Otherwise it runs `workmux remove -k <handle>`, and the hook saves the rest. Since workmux exits 0 when it aborts, the command then checks that the worktree is gone. Only then does it delete the local branch, and only while the branch still points at the commit the merge check passed. After the last removal it runs the state push once and reports whether it pushed.

Before `--remove` changes anything, it checks that the installed wfctl is current, since the hook that `workmux remove` runs is the installed one. In wfctl's own repository, current means the installed package's files match the trunk's. Elsewhere, it means the installed version is the latest release. If it isn't current, the command stops and prints the reinstall command for the user to run.

The skill runs `wfctl cleanup`, shows the list, asks once whether to remove the worktrees marked "remove", runs `wfctl cleanup --remove`, and reports what it printed.

## Diagram

```
          baseline                                   decision

stable    ┌──────────────┐ ┌──────────────┐          ┌──────────────┐ ┌──────────────┐
          │ wfctl measure│ │ spec store   │          │ wfctl measure│ │ spec store   │
          └──────────────┘ └──────────────┘          └──────────────┘ └──────────────┘
               ▲ calls          ▲ calls                    ▲ calls         ▲ calls
               │                │                          └──────┬────────┘
════ workmux owns the worktree lifecycle ═════════════════════════╪══════════════════
               │                │                          ┌──────┴────────┐
               │                │                          │ wfctl cleanup │──► workmux
               │                │                          │ (new)         │    remove
               │                │                          └───────────────┘
               │                │                                 ▲ calls
volatile  ┌────┴────────────────┴──┐                       ┌──────┴────────┐
          │ skill text: rules,     │──► workmux remove     │ skill text:   │
          │ order, failure policy  │                       │ list, ask, run│
          └────────────────────────┘                       └───────────────┘
```

The change this absorbs is a new reason to keep a worktree, such as a worktree whose PR has an open follow-up. In the baseline, that change edits the skill text, which no test covers. In the decision, it edits one function in `wfctl cleanup`, which the suite tests. The skill's arrows drop from three to one.

## Considered

- Rules in the skill text, as in the direct baseline. We didn't choose this because the maintainer decided a skill holds no logic, and no test would cover a failure rule written in prose.
- Make the removal hook stop the removal when the spec push fails, so the skill needs only `workmux remove`. We didn't choose this because a plain removal on a machine with no network would then stop, though the commit is safe in the spec store on disk.
- Hand each save step to the worktree's own session with `workmux send`, as the 2026-12-17 cleanup did. We didn't choose this because a worktree with no running session has nobody to receive it.
- A `--branch` option on `wfctl store specs`, with the loop in the skill. We didn't choose this because it adds a public option only the skill uses, and the loop still holds the failure rule.

## Consequences

A removal started by the cleanup measures and stores the branch twice, once in the command and once in the hook. The second store finds a new `measurement.json` and pushes one more commit, which costs about 5 seconds and one small commit for each worktree.

## Verification

- A test for each keep reason, using a throwaway repository with an `origin` and a fake `workmux` on `PATH`.
- A test where the spec push fails, checking that `workmux remove` never runs for that worktree and the report names the failed command.
- A test where the state push reports a busy repository, checking that the command runs the state push once more and reports the result.
- The issue's walkthroughs in a throwaway repository with real workmux.

## Log

- 2026-12-18  proposed  — #1287: the stricter failure rule has to run before the removal starts
