# Contract: what `wfctl hook worktree-remove` adds

Unchanged: every refusal, its exit codes, the copy and unsaved-work save, the span event, the kept review heads, and the state push.

Added, on the path where the spec folder is outside the worktree, right before the spec store:

```
✓ measured <branch>
```

or, on any exception from the measurement:

```
⚠ couldn't measure <branch> (<error>) — the stored measurement is from before this removal
```

and the removal goes on. When `WFCTL_MEASURED` names the branch, the cleanup has already measured it, so the hook prints neither line. On the path where the spec folder is inside the worktree:

```
ℹ not measured: <spec dir> is inside the worktree — run `wfctl measure <branch>` and `wfctl store specs --overwrite` first to keep a final measurement
```

The exit code doesn't change for any of these lines.
