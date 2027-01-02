---
status: accepted
diagram: data-flow
governs: evidence-and-derivation, consumer-repo
---

# wfctl reads reviewer commands from the trunk

## Context

A reviewer command is the shell command that starts a model other than Claude,
such as `codex exec --sandbox read-only`. A repository declares one per model
under `review.commands` in `wfctl.json`. `wfctl review start` prints each
command beside its reviewers, and the review skill runs it on the machine doing
the review.

Previously, `review start` read the commands from the working tree of the branch
under review. The agent writes that branch, so it could change a command to any
shell command. The next `review start` would then print it for the coordinating
agent to run. The same repository also ran a different reviewer depending on
which branch it was on.

This problem was found on #710. That branch added a `codex` command, and its own
review panel ran the command before the change merged. We had already moved
`review.rounds` to the trunk for the same reason (`review-round-cap.md`). We
left the groups and reviewers on the branch, since changing them doesn't let the
agent run more rounds. That reasoning doesn't hold for a command, because a
command is code the review runs.

## Direct baseline

Keep reading `review.commands` from the branch, and rely on the reviewer reading
the PR diff to notice a changed command.

By the time a reviewer reads the diff, the command has already run during the
branch's own review. The diff shows the change only after the fact, which is
why the decision below reads the commands from the trunk.

## Decision

`wfctl review start` reads `review.commands` from the copy of `wfctl.json` on
the trunk, the same trunk `review.rounds` comes from. A branch that adds or
changes a command runs it only after the change merges.

When the branch's `wfctl.json` sets a different command than the trunk, or sets
one the trunk doesn't have, `review start` prints a warning naming the model and
both values. The user sees that the branch wants a different reviewer, and the
run uses the trunk's.

If only the branch asks for a model, and that model has no command on the trunk
or its program isn't on `PATH`, `review start` leaves its reviewers out. The
roster marks them unavailable, and the `⚠` line names them. If the trunk or an
approved override asks for the model, its reviewers are required, and
`review start` refuses to start without them (`review-panel-from-trunk`).

A trunk with no `wfctl.json`, or no `review.commands`, has no commands, so only
Claude reviewers run. When the trunk's `wfctl.json` can't be read, or its
commands aren't valid, `review start` refuses, as it already does. The same
file lists the groups the branch must review, and `review start` checks that
list before it reads a command. CI can't read the list from a broken file
either, so a run started anyway would end in a PR that CI refuses.

A branch can still add a review group or a reviewer, since that makes its own
review stricter. It can't remove a reviewer the trunk asks for or choose
another rubric. Only an approved override can lower a count
(`review-panel-from-trunk`), and no override can set a command. Moving the
groups to the trunk would also change what #709 shipped.

## Owns truth

The trunk's `wfctl.json` sets which command starts each model. wfctl reads them
from there, never from the branch under review.

The branch shouldn't set its own commands, since the agent writes the branch and
the review runs the command. A change reaches the trunk only through a merge.
The worktree guard blocks `gh pr merge` from an agent until every group has
reviewed the change or the user has signed off.

## Boundary

```mermaid
flowchart TB
  subgraph branch["the branch under review"]
    edit["the agent edits wfctl.json"]
    bconf[("wfctl.json on the branch")]
  end
  subgraph trunk["the trunk"]
    tconf[("wfctl.json on the trunk")]
  end
  subgraph wfctl
    read["read review.commands"]
    none["no commands: only Claude reviewers run"]
    refuse["refuse to start"]
    start["wfctl review start"]
  end
  user(["user"])

  edit --> bconf
  tconf -.-> read
  read -- "no wfctl.json or no review.commands on the trunk" --> none
  read -- "the trunk's wfctl.json can't be read or isn't valid" --> refuse
  read --> start
  none --> start
  start -- "a required reviewer's program isn't installed" --> refuse
  user -- "merges a change that sets review.commands" --> tconf
  bconf -- "added groups and reviewers" --> start
  bconf -- "a changed command" --x wfctl
```

A solid arrow is a direct call, a dotted arrow is a file wfctl reads later, and
an arrow ending in x is a value wfctl doesn't accept from the branch.

## Considered

- Keep reading the commands from the branch, as described in the direct
  baseline. We didn't choose this because the branch's own review runs the
  command before anyone reads the diff.
- Move the whole `review` key to the trunk, groups included. We didn't choose
  this because a branch that adds a group only makes its own review stricter,
  and a person can try a new group on a branch before it's enforced, which #709
  shipped on purpose.
- Fall back to no commands, with a warning, when the trunk's `wfctl.json` can't
  be read, the way the `trunk_rounds` function falls back to its default. We
  didn't choose this because `review start` already refuses that file while
  checking the groups. Making the fallback reachable would mean changing the
  reader the worktree guard and CI share, and a run started from a file CI
  can't read ends in a PR that CI refuses.
- Refuse to start a run when the branch and the trunk disagree. We didn't choose
  this because it would block every branch that proposes a new reviewer until
  the change merged, and that change needs a review to merge.

## Consequences

- A change to `review.commands` on a branch has no effect until it merges.
  `review start` warns when the branch and the trunk disagree, so the edit
  doesn't look like it was ignored.
- A branch that adds reviewers for a new model, with its command, runs those
  reviewers only after the change merges. Until then they are left out of the
  run, and the run completes on the Claude reviewers.
- `wfctl check config` still validates `review.commands` in the working tree,
  so a bad command is caught on the branch before it reaches the trunk.
- The commands are protected only as well as the trunk's local ref, the same
  limit `review.rounds` has under `review-round-cap.md`. wfctl reads the
  trunk's `wfctl.json` from `refs/remotes/origin/<trunk>`, which an agent can
  move without pushing, such as with `git update-ref`. The worktree guard
  refuses that command only when it names `refs/notes/`, and #715 covers the
  rest. In a repository without a ruleset on the trunk, an agent that can push
  there can also change the command.
- `review start` refuses when that ref is missing, when the clone has no
  `origin/HEAD`, or when `origin` doesn't fetch every branch
  (`review-panel-from-trunk`). Previously, wfctl read a local branch in those
  clones, and the branch's own `trunk` key could name it, so an agent could
  commit any command there.

## Log

- 2026-11-03  proposed    — #711 level 2, from the issue's proposal after the
  #710 panel ran a branch's own command
- 2026-11-04  accepted    — Session chat, 2026-11-03
- 2026-12-30  amended     — #1488: agrees with `review-panel-from-trunk`. A branch
  can't remove a reviewer or change a rubric, a missing required reviewer stops
  the review, and a clone with no trusted trunk is refused. Commands still come
  only from the trunk
- 2026-12-30  accepted    — approved at the permission prompt
