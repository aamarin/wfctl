# Data model: Store the state dir when a worktree is removed

The feature adds no persistent state of wfctl's own. It writes commits into a
repository the user created, and it holds one value in memory per run: the
store result.

## Store result

`StateStoreResult`, a `NamedTuple` in `wfctl/session/_state_store.py`. The
store returns it, and `report_line(result)` turns it into the one line FR-004
names. The removal hook and `wfctl store state` both print that line, so the
wording lives in one place.

| Field | Type | Meaning |
| --- | --- | --- |
| `outcome` | `Outcome` | Which row of FR-004 the run reached |
| `path` | `str` | The start folder (research R1), printed by `not_repo` |
| `top` | `str \| None` | The repository's top folder, printed by `foreign_repo` |
| `files` | `int` | How many files the run committed, 0 when it committed none |
| `pushed` | `int` | How many commits the push carried, used by `pushed` |
| `sha` | `str \| None` | The short id of `HEAD` after the commit or the push |
| `upstream` | `str \| None` | The upstream as git names it, such as `origin/main` |
| `file` | `str \| None` | The first conflicted file, for `conflict` |
| `reason` | `str \| None` | Git's own text, for `push_failed`, `rebase_stopped`, and `commit_failed` |
| `unpushed` | `int` | Unpushed commits when the run committed nothing, which picks the `N unpushed commits` form of a line (FR-004) |
| `abort_failed` | `bool` | The rebase couldn't be aborted, so the line tells the user to run the abort (FR-005) |
| `lock_file` | `str \| None` | The lock file's path, for `busy`'s second line (FR-012) |

`exit_code` is a property: 1 for the outcomes in `FAILED`, and 0 otherwise.

## Outcome

A `Literal` of thirteen values, one per FR-004 row:

| Outcome | FR-004 row | Exit | Writes anything |
| --- | --- | --- | --- |
| `not_repo` | Not a Git repository | 0 | no |
| `foreign_repo` | Inside a repository wfctl doesn't own | 0 | no |
| `up_to_date` | Nothing new to store | 0 | no |
| `pushed` | Nothing new to commit, but unpushed commits were pushed | 0 | push only |
| `stored` | Committed and pushed | 0 | commit and push |
| `no_upstream` | No upstream | 0 | commit only |
| `push_failed` | Fetch or push failed | 1 | commit only |
| `conflict` | Rebase conflict | 1 | commit only, rebase aborted |
| `rebase_stopped` | Rebase stopped for another reason | 1 | commit only, rebase aborted |
| `unfinished` | Rebase or merge in progress | 1 | no |
| `detached` | The repository isn't on a branch | 1 | no |
| `busy` | Another Git process holds the repository | 1 | possibly a commit, when the lock met a later step; a lock met by the fetch or push is `busy` too (research R3) |
| `commit_failed` | Commit failed | 1 | no |

`FAILED` is the frozenset of the seven exit-1 outcomes.

## State transitions within one run

```
start ─▶ not_repo
  │
  ├─▶ foreign_repo
  ├─▶ unfinished
  ├─▶ detached
  │
  └─▶ add + commit ─┬─▶ busy | commit_failed
                    │
                    ├─ no upstream ─▶ no_upstream (anything unpushed) | up_to_date (nothing)
                    │
                    ├─ nothing unpushed ─▶ up_to_date (no network call)
                    │
                    └─ fetch ─┬─▶ push_failed | busy
                              ├─ upstream moved ─ rebase ─┬─▶ conflict | rebase_stopped (aborted)
                              │                           └─▶ push
                              └─ push ─┬─▶ stored | pushed
                                       └─▶ push_failed | busy
```

Every arrow that leaves the repository changed leaves it with no rebase or
merge in progress (FR-005).

## The repository wfctl may commit in

Not stored, and computed on every run (`state-commit-needs-own-repo.md`, Owns
truth). The user creates the repository and its upstream. wfctl checks that the
top folder is an allowed one (research R1) and has no setting for it.
