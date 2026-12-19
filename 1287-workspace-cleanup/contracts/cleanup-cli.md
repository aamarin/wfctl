# Contract: `wfctl cleanup`

```
wfctl cleanup                       # list, change nothing
wfctl cleanup --remove HANDLE...    # recheck, save, and remove the given worktrees
```

Runs from any checkout of the repository. Reads `trunk` the way reviews do.

## Dry run

Fetches `origin/<trunk>`, reads `workmux list --json`, and prints one line per worktree other than the main checkout:

```
remove  <handle>  merged into <trunk> at <sha7>
keep    <handle>  <reason>
```

then a summary line:

```
N to remove, M kept. Run `wfctl cleanup --remove <handle> ...` to remove them.
```

or `Nothing to remove — M worktrees kept.`. The handles in the summary are the "remove" ones, so the skill copies the command as printed.

Exit 0 when the list printed. Exit 1 when the fetch fails or workmux can't be read, with one `✗` line saying which, and no list.

## `--remove`

1. Checks the installed wfctl (R5). If it isn't current, prints `✗ <line>`, the remedy, and `nothing removed`, and exits 1. It does the same when the `wfctl` first on `PATH`, which the removal hook runs, isn't the one that was run.
2. Fetches and lists as the dry run does. A given handle that no longer reads "remove" is kept with its reason. A handle that isn't a worktree is reported as "no such worktree".
3. For each remaining handle, in the order given: measure, store specs, check it again, `workmux remove -k <handle>`, then delete the local branch once the worktree is gone and the branch still points at the commit the merge check passed. Each step prints `✓` or `✗` with the command name. A failure keeps the worktree and moves to the next handle. The second check also keeps a worktree whose branch, path, or commit changed while it was saved. A branch another worktree checked out around its deletion is put back and reported.
4. After the last handle, runs the state push once for each state repository a removal used, and prints each line.
5. Exit 0 when every given handle was removed with its branch and no state push failed. Exit 1 otherwise, including a busy state repository, and a worktree that was removed while its branch moved and stayed.

Never runs `git worktree remove`, never passes `--force`, and never runs the remedy it prints. workmux exits 0 when it aborts, so the command checks `git worktree list` rather than trusting the exit.
