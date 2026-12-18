---
status: accepted
diagram: data-flow
governs: session-continuity, workmux
---

# Git decides whether a worktree's work is merged

## Decision

The `wfctl cleanup` command decides from git whether a worktree's work is on the trunk, and doesn't ask the tracker. A worktree can be removed when its branch tip is reachable from `origin/<trunk>` but isn't on the trunk's first-parent line, and when workmux reports no uncommitted changes and no agent working in it. Every other worktree stays, and the command says why.

## Boundary

```mermaid
flowchart LR
  subgraph git
    T["origin/trunk after a fetch"]
    B["branch tip"]
  end
  subgraph workmux
    L["workmux list --json"]
  end
  subgraph wfctl["wfctl cleanup"]
    M{"merged, and nothing after the merge?"}
    W{"uncommitted changes or agent working?"}
    R["remove"]
    K["keep, with the reason"]
  end
  subgraph tracker
    P["PR state"]
  end
  T -.-> M
  B -.-> M
  L -.-> W
  M -- yes --> W
  M -- no --> K
  W -- no --> R
  W -- yes --> K
  P --x|"PR merged, so remove it"| M
```

A dotted arrow is a value read when the command runs. The crossed edge is what the command refuses: a merged PR on its own doesn't make a worktree removable.

## Context

The maintainer cleans up merged worktrees from the `main` checkout, and an agent currently works out each time which ones are done. A worktree removed too early loses the commits made after its PR merged, and workmux deletes the local branch along with the worktree.

Three facts decide whether a worktree is done:

1. The branch's work is on the trunk.
2. Nobody committed to the branch after the merge.
3. Nothing is still happening in the worktree, such as an uncommitted edit or an agent mid-turn.

The tracker can answer the first one only. Git answers the first two, and workmux already reports the third for every worktree it lists.

## Direct baseline

The skill runs `gh pr list --head <branch> --state merged` for each worktree and removes the ones with a merged PR. It adds no command. It removes a worktree that gained commits after its merge, since the PR still reads merged, and the skill would hold the rule for which PR counts, which the maintainer decided a skill shouldn't hold (2026-12-17).

## Owns truth

Git decides whether every commit on the branch is on the trunk. The tracker shouldn't decide it, because a merged PR says nothing about commits made after the merge, and an unreachable tracker would leave the answer unknown.

Workmux reports whether a worktree has uncommitted changes and whether its agent is working. wfctl shouldn't work this out again, because workmux owns the worktree's panes and already reports both for every worktree.

The `wfctl cleanup` command combines the two into "remove" or "keep, and why". The skill only shows that list and runs the removal.

## Considered

- The tracker's PR state, as in the direct baseline. We didn't choose this because it removes a worktree with commits made after the merge, and it needs the network for every worktree.
- Both the tracker and git, with git checking for later commits. We didn't choose this because it adds a network call that changes no answer in a repository that merges with merge commits, which `main`'s ruleset requires.
- `workmux remove --gone`, which removes worktrees whose upstream branch was deleted. We didn't choose this because this repository doesn't delete branches on `origin`, and a deleted upstream doesn't show the work is on the trunk.

## Consequences

A branch that sits on the trunk's first-parent line, such as a new branch with no commits yet, stays, because nothing was merged from it.

A repository that squashes or rebases its merges keeps every worktree, since the branch tip is never reachable from the trunk. The reason line says "not merged into `<trunk>`", so keeping is the safe failure, and a squash-merge repository needs a tracker check added later.

## Log

- 2026-12-18  proposed    — #1287: the cleanup needs one rule for which worktrees are done
- 2026-12-18  accepted    — by the agent under auto-approve, with no person asked
