---
status: accepted
supersedes: removal-hook-measures-branch
diagram: sequence
governs: evidence-and-derivation, session-continuity, workmux
---

# A removal keeps the measurement on this machine first

## Decision

Every removal measures the branch and saves the measurement in wfctl's private folder, outside the worktree, before the worktree goes away. If that copy can't be saved, the worktree stays, and wfctl says why and how to recover. If the copy is saved but can't be pushed to the private repository, the removal goes ahead with a warning, and a later sync sends it.

This holds for `workmux remove`, through the removal hook, and for `wfctl cleanup`. The hook doesn't measure a branch that `wfctl cleanup` already measured, which the cleanup says by setting `WFCTL_MEASURED` to the branch.

A sync sends every measurement the private repository doesn't have yet, so one that failed earlier goes out with the next. The user can also run it by hand (using `wfctl store measurements`). Each branch has one folder there, so running a sync again adds nothing.

## Boundary

```mermaid
sequenceDiagram
  participant U as user or wfctl cleanup
  participant H as removal hook
  participant P as private folder
  participant G as private repository
  U->>H: remove the worktree
  H->>P: measure and save
  alt save fails
    P--xH: worktree stays, recovery printed
  end
  H->>G: commit and push, if a path is set
  alt push fails
    G--xH: warning, removal goes ahead
    U->>G: a later sync sends it
  end
```

The crossed arrows are the failing steps. Only the first one stops the removal.

## Context

Currently, a failed measurement only prints a warning, and the worktree is removed. The removal hook then pushes the measurement with the specs. `wfctl cleanup` keeps a worktree when its measurement didn't reach the spec store.

Measurements no longer go to the spec store (`measurements-stay-private.md`), so neither rule fits. On 2026-12-28 the maintainer decided that a removal waits for the local copy, and never for the network.

## Direct baseline

Keep the warning when a measurement fails, and drop the cleanup's check on the spec store. This needs the least code, but a removal could then lose a measurement with only a warning.

## Owns truth

The removal hook decides what is saved when a worktree goes away, whoever started the removal. The cleanup skill shouldn't decide it, because a plain `workmux remove` never runs the skill.

wfctl confirms the local copy by reading it back from the private folder. The agent shouldn't confirm it, since its report could be wrong and the worktree would already be gone.

## Considered

- **Keep the worktree when the push fails.** We didn't choose this because the local copy is already outside the worktree, so a network failure would hold worktrees for no gain.
- **Stop only when the disk write fails, and warn when measuring itself fails.** We didn't choose this because both leave no measurement, and the user has the same recovery options.
- **Queue failed pushes in a file.** We didn't choose this because comparing the private folder with the private repository already shows what's missing.

## Consequences

A bug in `wfctl measure` can now stop a removal. The message gives the command to try again (using `wfctl measure <branch>`) and the commands that remove the worktree without a measurement.

A spec folder inside the worktree no longer prevents measuring, since the measurement isn't written there.

Every removal still takes about 5 more seconds to measure.

## Log

- 2026-12-28  proposed    — #1384: the maintainer decided that a removal waits for the local copy and not for the network
- 2026-12-28  accepted    — approved at the permission prompt
