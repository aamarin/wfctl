A workspace cleanup skill removes merged worktrees after saving their work

## Goal

A maintainer runs `/wfctl-workspace-cleanup` from the `main` checkout, and every worktree whose PR merged is measured, stored, and removed. The spec store and the state repository are pushed, and unmerged worktrees are left alone.

## Context

Currently, the maintainer asks an agent to clean up, and the agent works out the steps again each time. The commands exist, but no skill says which ones to run, in what order, or from which checkout. A missed step loses the final measurement or leaves it unpushed.

The 2026-12-17 cleanup of `1121-keep-review-commits` ran into four problems the skill has to handle:

1. **A fresh measurement wasn't pushed.** `wfctl measure <branch>` ran from `main`, but `wfctl store specs` has no branch option and stores only the current branch's folder.
2. **The installed wfctl was older than `main`.** The removal hook calls the installed `wfctl`. Version 0.33.0 doesn't save discarded review commits (#1121) or keep review reports out of the state push (#1175).
3. **The worktree guard refused the workaround.** It blocked `wfctl hook worktree-remove` for another worktree, and told the agent to hand the step to that worktree's session. That handoff worked.
4. **The removal's state push was skipped.** Another process was using the state repository, so the hook warned and the removal continued. Running `wfctl store state` again pushed it.

## Visualization

```mermaid
flowchart TD
    A["List worktrees and their PRs"] --> B{"PR merged, and no work left behind?"}
    B -- no --> K["Leave it and say why"]
    B -- yes --> C["wfctl measure"]
    C --> D["wfctl store specs"]
    D --> E["workmux remove, which runs the removal hook"]
    E --> F["wfctl store state, once at the end"]
    F --> G["Report what was removed, kept, and pushed"]
    K --> G
```

## Scope

Covers:

- A skill and its slash command, which call existing commands in order and report the result of each.
- Finding the merged worktrees, and giving a reason for each one that stays.
- Measuring again when the stored measurement is missing or older than the branch's last activity.

Doesn't cover:

- Deleting state folders, which is #932.
- Making the state store wait for another process, which is #993.
- Deleting branches on `origin`.
- New storage or removal logic inside the skill.

Dependencies: none has to land first. Once #932 ships a cleanup command, the skill can call it as one more step.

## Decisions and constraints

- The maintainer decided that the skill is a collection of calls to other commands (2026-12-17). If a step needs logic that no command has, that logic goes into a command.
- workmux owns the worktree lifecycle (`docs/architecture/domain/vision.md`), so the skill removes worktrees with `workmux remove` and never with `git worktree remove` or `--force`.
- The skill names no agent in what it ships (`no-hardcoded-agent`), and `wfctl store state` keeps sending no review reports (`review-reports-stay-local`).
- A failed measure or store keeps that worktree, and the skill continues with the next one. An unreachable tracker never counts as merged.
- A worktree stays if its agent is working, or if it has uncommitted changes or commits made after the merge.

Verified: `wfctl measure` takes a branch, and `wfctl store specs` doesn't (`--help`, 0.33.0, 2026-12-17).
Verified: `workmux remove` runs the `pre_remove` hook, which stores the spec folder and the state folder (`.workmux.yaml`, 2026-12-17).
Assumed: every merged worktree can run its own measure and store steps. A worktree with no running session would show whether the handoff needs another route.

Open, for the design pass to propose and the maintainer to decide:

1. How `wfctl store specs` runs for another branch, either through a branch option or by handing off to that worktree's session.
2. What the skill does when the installed wfctl is older than `main`, such as stopping with the reinstall command.
3. Whether the skill asks before each removal or once for the whole list.

## Acceptance criteria

- [ ] With one merged and one unmerged worktree, the skill removes only the merged one and gives the reason the other stays. Verified by a walkthrough in a throwaway repository.
- [ ] The removed branch's latest measurement is on the spec store's remote before its worktree is removed. Verified in the same walkthrough with `git log` on the remote branch.
- [ ] If `wfctl measure` or `wfctl store specs` fails, the worktree stays and the report names the failed command. Verified by a walkthrough with an unreachable spec store.
- [ ] If the state push is skipped during a removal, the skill runs `wfctl store state` again and reports whether it pushed. Verified by a walkthrough that holds the state repository's lock during a removal.
- [ ] A merged worktree with a working agent, uncommitted changes, or commits made after the merge stays. Verified by a walkthrough of each case.
- [ ] The skill contains only calls to existing commands and the rules for choosing between them. Verified in review.
- [ ] `wfctl install-skills` installs the skill and its command. Verified by the skill-shipping tests.

## References

- #982 added `wfctl store state` and runs it when a worktree is removed.
- #1042 looked at which evidence has to survive a cleanup. It's closed, and it didn't authorize a cleanup workflow.
- #1062 is piloting the measurements this keeps.
- `wfctl/agents/skills/using-wm/SKILL.md` covers creating and removing a worktree.
