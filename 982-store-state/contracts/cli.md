# CLI contract: `wfctl store state` and the removal hook

## `wfctl store state`

```
wfctl store state
```

It takes no options or arguments. It's listed in `wfctl store --help` beside
`specs` and `reviews`.

Behavior: the steps in research R3, from the start folder in research R1.

Output: one line, printed unwrapped and without markup, so a path or a command
in it can be copied. Two outcomes add a second line: `not_repo` prints the
path, and `busy` prints `If no Git process is running, delete <lock file>`
(FR-012). When the run committed nothing but earlier commits are unpushed, the
lines that start `committed N files (<short sha>)` start `N unpushed commits
(<short sha>)` instead (FR-004). When `git rebase --abort` fails, the conflict
and rebase-stopped lines end `Run git rebase --abort in <top folder>` (FR-005).
When another process starts a rebase or merge after the commit, `unfinished`
prints the another-process line from FR-004 instead of the line that says
wfctl didn't touch the state dir (FR-005). With no upstream and nothing to push, `up_to_date` prints `✓ state is stored;
nothing is waiting to be pushed` (research R3 step 8). The lines are FR-004's,
with these values filled in:

| Placeholder | Value |
| --- | --- |
| `<top folder>` | the repository's top folder, as git prints it |
| `<upstream>` | the upstream, such as `origin/main` |
| `N files` | the committed file count, with `file` for one |
| `N commits` | the pushed commit count, with `commit` for one |
| `<short sha>` | `git rev-parse --short HEAD` after the run |
| `<file>` | the first conflicted file, relative to the top folder |
| `<git's reason>` | git's stderr, or its stdout when stderr is empty, joined onto one line |

Exit code: 0 or 1, as FR-004 gives it.

Environment it reads:

| Variable | Effect |
| --- | --- |
| `WFCTL_STATE_DIR` | Pins the start folder, and makes it the only allowed top folder |
| `XDG_STATE_HOME` | Sets the base of `$XDG_STATE_HOME/wfctl` |
| `GIT_SSH_COMMAND` | Kept, with `-o BatchMode=yes` added (`quiet_env`) |

It writes nothing to wfctl's event log, since the commit and the push are the
record, and the user's remote holds them.

## Removal hook (`wfctl worktree-remove`)

Unchanged, except for one step. After each `_record_span` call, the hook runs
the store and prints its line. The hook's own exit code and its other output
are unchanged for every store outcome (FR-009). An exception from the store
prints `⚠ couldn't store the state dir (<error>)` and doesn't propagate.

The seeded `.workmux.yaml` hook is unchanged (FR-010).
