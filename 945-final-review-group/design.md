# A first review group runs once, before the others

Contexts: evidence-and-derivation, worktree-guard, consumer-repo

## Problem Statement

A repository can add a reviewer with an hourly limit, such as the CodeRabbit CLI at 5 reviews an hour, without spending that limit on every review round.

## Recommended Direction

A repository marks one review group as first with `"when": "first"` in the trunk's `wfctl.json`. The agent runs the first group once, commits fixes for what it finds, and then runs every other group over the whole branch, those fixes included. Once the first group has reviewed a commit on the branch, later commits don't need its review. Every other group still reviews every commit.

`wfctl review start` enforces the order. Before the first group has a complete run on the branch, starting any other group is refused:

```
$ wfctl review start security
✗ rabbit runs first, and it hasn't reviewed this branch yet
  Run wfctl review start rabbit, commit fixes for what it finds, then start security.
```

Once rabbit has reviewed, a later commit is unreviewed for the other groups only. The worktree guard, `wfctl status`, and the `review` job list it under `security` and `code`, and never under `rabbit`.

We chose first over the issue's original "final" group because a final group's fix commits would be seen only by CodeRabbit, and wfctl can't tell a fix commit from any other change. Running CodeRabbit first keeps the full panel on every commit. It also costs one CodeRabbit review per branch instead of one per fix.

## Boundaries and Ownership

- wfctl decides whether the first group still has to review a branch. It reads which group is first from the trunk's `wfctl.json` only, the same copy `review.rounds` and `review.commands` come from. The agent shouldn't decide this, since skipping a review is always cheaper for it.
- A first group that only the branch's `wfctl.json` declares is an ordinary group and owes every commit. Otherwise a branch could mark a group such as `money-rules` first and skip it on every later commit. `security` and `code` can't be first in any copy, since a first group can be signed off alone.
- The rule lives in the one check that finds unreviewed commits, so the worktree guard, `wfctl status`, `wfctl review sign-off`, and the `review` job on GitHub agree. The `review` job runs the trunk's wfctl, so the rule applies on GitHub only after this change merges.
- A rebase rewrites the branch's commits, so the commit the first group reviewed is no longer on the branch, and the first group reviews the branch again. The same is true of every group today, since a rebase leaves no record of where a review left off.

## Key Assumptions to Validate

- [ ] CodeRabbit's CLI quota is separate from its PR review quota. Running `coderabbit usage` within an hour of a PR review answers it. This doesn't block the design.
- [ ] Every caller of the unreviewed-commit check builds its groups through `required` or `load`, so a branch-added first group never keeps its flag. A grep for `Group(` outside `_review_config.py` shows it.

## MVP Scope

1. A `when` key on a review group, with `first` as its only value.
2. `wfctl check config` reports a second first group, and any other `when` value.
3. The unreviewed-commit check skips a first group that has reviewed a commit still on the branch.
4. `required` clears the flag on every group only the branch adds.
5. `wfctl review start` refuses every other group until the first group has a complete run on the branch, or a person has signed off on it, and names the first group.
6. The first group counts its own rounds against `review.rounds`, like every group.
7. `wfctl review sign-off --group <name>` signs off the trunk's first group alone, so a branch the first group can't review isn't blocked, and security and code still review every commit.

## Not Doing (and Why)

- A general lifecycle with groups nested under named phases. Only one stage is needed, and the `when` key covers it.
- Verdicts in the review notes, or treating approval as anything other than having reviewed the head. wfctl doesn't track verdicts anywhere today, and the first group doesn't need them.
- Sending commits back through particular groups. The PR review handles what comes after.
- Adding `rabbit` to this repository's or pfms's `wfctl.json`, and the CodeRabbit wrapper in `~/.local/bin`. Both are separate changes after this one merges.

## Open Questions

None that block the spec.

## Software design decisions

The level-2 decision is `docs/architecture/first-review-group-sign-off.md`, accepted. It supersedes `first-review-group-runs-once.md` and adds a sign-off for the first group alone, from the plan walkthrough.

- docs/architecture/design/945-first-group-rule-in-unreviewed.md — the first-group rule lives in the unreviewed-commit check, with a `first` flag on `Group` that only the trunk sets
