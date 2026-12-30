---
status: superseded
diagram: sequence
governs: evidence-and-derivation, session-continuity, workmux
---

# The removal hook measures a branch before storing it

## Decision

The removal hook (`wfctl hook worktree-remove`) runs `wfctl measure` for the branch before it stores the spec folder, so the final measurement goes out in the same spec push. If the measurement fails, the hook warns and the removal goes ahead. The hook doesn't measure a branch that `wfctl cleanup` already measured and backed up, which the cleanup says by setting `WFCTL_MEASURED` to the branch on the `workmux remove` it starts. The hook still doesn't retry a state push another process blocked, and the `wfctl cleanup` command retries it once for each state repository its removals used.

## Boundary

```mermaid
sequenceDiagram
  participant U as user or wfctl cleanup
  participant WM as workmux remove
  participant H as removal hook
  participant SP as spec store
  participant ST as state store
  U->>WM: remove the worktree
  WM->>H: pre_remove
  H->>H: unsaved-work checks
  H->>SP: wfctl measure writes measurement.json
  alt measure fails
    H--xSP: warning, older measurement kept
  end
  H->>SP: commit and push the spec folder
  H->>ST: commit and push the state folder
  alt state repository busy
    H--xST: warning, removal goes ahead
    U->>ST: wfctl cleanup runs wfctl store state once at the end
  end
```

The crossed arrows are the failing steps. Neither one stops the removal.

## Context

The removal hook already saves what a removal would delete. It commits and pushes the spec folder when the spec folder is its own Git repository, saves untracked files, and pushes the state folder (`state-commit-needs-own-repo.md`). It doesn't measure the branch, so the final measurement is lost unless someone runs `wfctl measure` first. When the 2026-12-17 cleanup ran the measurement from `main`, nothing pushed it, since `wfctl store specs` stores only the current branch's folder.

The measurement goes into the branch's spec folder (`measurement-evidence-kept-with-specs.md`), and the hook runs inside the worktree being removed. As a result, a measurement taken there is in the spec folder before the hook's spec push.

## Direct baseline

The cleanup skill runs `wfctl measure <branch>` before each `workmux remove`, and the hook stays as it is. A plain `workmux remove` then loses the final measurement, which is the gap the issue's comment asks to close.

## Owns truth

The removal hook decides what is saved when a worktree goes away, whoever started the removal. The skill shouldn't decide it, because a plain `workmux remove` never runs the skill.

The `wfctl cleanup` command decides whether a branch is backed up well enough to remove, and measures and stores it itself before asking for the removal. It can't leave that to the hook, because the hook lets a removal go ahead when a push fails. If the hook then measured again, the newest measurement could stay on this machine only.

The hook doesn't decide whether a failed measurement keeps the worktree. Measuring again from the `main` checkout still reads the branch's commits from `origin` and its transcripts from the folder the removed worktree used, so keeping the worktree doesn't protect the measurement. A failure that stopped the removal would strand worktrees on a bug in `wfctl measure`, which the hook's rule against stopping for anything but lost work forbids.

## Considered

- Stop the removal when the measurement fails. We didn't choose this because the measurement can be repeated after the removal, and the hook stops a removal only to keep work that would be lost.
- Retry a busy state push inside the hook. We didn't choose this because waiting for another process belongs to #993, and a retry with no wait inside one hook run fails the same way.
- Let the hook be the only place that measures and stores, and make it stop the removal when the cleanup asks. We didn't choose this because a project whose `pre_remove` hook is missing or different would then remove worktrees with nothing backed up.
- Measure in the skill only, as in the direct baseline. We didn't choose this because a plain `workmux remove` would still lose the final measurement.

## Consequences

Every removal takes about 5 more seconds, the time `wfctl measure` took on `1212-isolate-shared-state`. A spec folder inside the worktree isn't measured by the hook. The hook compares that folder with the main checkout's copy, and a new measurement that differs from an earlier copy would stop the removal. In that layout the hook prints a line naming the two commands that keep a final measurement, and the removal goes on as it does today.

## Log

- 2026-12-18  proposed    — #1287: the maintainer's comment asks the hook to save the final measurement on every removal
- 2026-12-18  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-18  amended     — #1287 plan: the hook doesn't measure a spec folder inside the worktree, found while placing the call
- 2026-12-18  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-19  amended     — #1287 review: the hook skips measuring a branch the cleanup already backed up, and the cleanup retries each state repository
- 2026-12-19  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-28  superseded  — by removal-preserves-measurement
