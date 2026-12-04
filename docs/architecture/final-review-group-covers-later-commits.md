---
status: rejected
diagram: data-flow
governs: evidence-and-derivation, worktree-guard, consumer-repo
---

# Only the final review group reviews commits after it starts

## Decision

A repository can mark one review group as the final group with `"when":
"final"` in `wfctl.json`. The agent runs every other group first, and wfctl
starts the final group only after each of them has reviewed the current commit.
Once the final group has reviewed a
commit that every other group also reviewed, every later commit on the branch
needs only the final group's review. The other groups can still run on those
commits, but nothing requires them to.

wfctl reads which group is final from the trunk's `wfctl.json`, the same copy
`review.rounds` and `review.commands` come from. A branch that marks a group
final, or adds a final group of its own, doesn't change what the other groups
have to review until the change merges.

## Boundary

![After the final group reviews a commit the other groups reviewed, later commits need only the final group](drawings/final-review-group-covers-later-commits-data-flow.svg)

A solid arrow is a call wfctl waits on, a dotted arrow is a file or note wfctl
reads later, and a red edge ending in ✗ is a claim wfctl doesn't accept.

## Context

Currently, every review group runs on every round, and every group has to
review every commit before a PR can merge. That works for Claude and Codex, but
not for a reviewer with an hourly limit. The CodeRabbit CLI allows 5 reviews an
hour on our plan. Adding it as a third group would spend that allowance on
every round, including rounds where the earlier groups still find problems.

Running CodeRabbit last solves that, but not the cost of its own fixes. When
CodeRabbit finds something, the agent commits fixes, and under the rule in
`review-covers-unreviewed-commits.md` each fix commit is unreviewed for every
group. As a result, the branch goes back through security and code, then
through CodeRabbit again, and this loop spends the allowance.

This decision loosens the check that blocks a PR while a group has unreviewed
commits. The worktree guard runs that check before `gh pr create` and `gh pr
merge`, and the `review` job on GitHub runs it before a merge. That's why this
record carries a threat model.

## Threat model

### Defends against

The check stops an agent that opens or merges a PR whose commits a required
group hasn't reviewed, by mistake, by habit, or because a document told
it to. The agent
reaches the check through `gh pr create` and `gh pr merge` in the worktree
guard, and through the `review` job on GitHub when the PR is pushed. The agent
can edit the branch, including its `wfctl.json`, and choose the order in which
it runs the groups.

It doesn't stop an agent that writes a review note by hand or moves the
trunk's ref. The worktree guard blocks note writes separately, and
`review-commands-from-trunk.md` already accepts that limit for the trunk's ref.

### Must keep catching

1. A commit after the other groups' last review, when the final group never ran: `security and code at A, a commit B, no rabbit note`
2. The final group's first review on a commit another group hadn't reviewed: `security at A, a commit B, rabbit's first note on B`
3. A commit after the final group's last review: `rabbit at C, a commit D`
4. A final group that only the branch's `wfctl.json` declares: `a branch adds a group with "when": "final"`
5. A trunk group that the branch marks final: `"when": "final" on code in the branch's wfctl.json`
6. More than one final group on the trunk: `two groups with "when": "final"`
7. Starting the final group while another group has unreviewed commits: `wfctl review start rabbit before security reviews HEAD`

### Accepts

1. An unrelated change in a commit after the final group's first review: `rabbit at A, a commit B that changes code rabbit's findings never named`

wfctl can't tell a fix commit from any other commit, since the agent writes
both. As a result, after the final group's first review, only the final group
reviews each new commit. The PR's own review limits the damage, since the human reviewer
and any PR review bot read the whole diff before merge.

### Must let through

1. The final group's fix commits, reviewed by the final group: `rabbit at A, a fix commit B, rabbit at B`
2. A repository with no final group, which behaves as it does today: `security and code only`
3. Another group running again after the final group, though nothing requires it: `rabbit at A, a fix commit B, security at B, rabbit at B`
4. A person's sign-off, which covers every group as it does today: `sign-off at B`

## Direct baseline

Add CodeRabbit as an ordinary third group, with no `when` key. It runs after
security and code because the list names it after them. Every fix it causes
sends the branch back through all three groups.

This needs no new code. However, it spends at least one CodeRabbit review per
round, including rounds where the earlier groups still find problems. Each
CodeRabbit fix also costs another full round. With 5 reviews an hour, a branch with
two CodeRabbit findings can use the allowance before it merges. That's why the
decision below lets the final group's fixes skip the earlier groups.

## Owns truth

wfctl decides which commits each group still has to review, from the trunk's
`wfctl.json` and the review notes. It uses only the order of the reviews, never
anything written in the commit.

The agent shouldn't decide which commits are fixes, since it writes both the
fixes and everything else. A label such as a commit trailer would be the agent
grading its own work. The agent can produce the order of the notes only by
running the groups, since the worktree guard blocks notes written by hand.

## Considered

- The direct baseline, CodeRabbit as an ordinary group. We didn't choose this
  because every CodeRabbit fix sends the branch through the full panel again,
  which loops and spends the hourly allowance.
- Mark fix commits with a trailer, such as `Review-fix: rabbit`, and skip the
  earlier groups only for those commits. We didn't choose this because the
  agent writes the trailer, so it protects no more than the order rule does,
  and it adds a step the agent can forget.
- Skip the earlier groups only while the final group's latest review asked for
  changes, so a commit after the final group approves goes back through every
  group. This is narrower, but the review notes would need each run's verdict,
  which they don't carry today. A fix commit can also still contain any change.
  We didn't choose this because the PR's own review covers what comes after the
  final group, and the simpler rule is enough until a repository needs more.
- Read `when` from the branch's `wfctl.json`. We didn't choose this because a
  branch could then mark `code` final and skip security on its own fixes.
- A general lifecycle structure, with groups nested under named phases. We
  didn't choose this because only one stage is needed, and a `when` key covers
  it.

## Consequences

- `wfctl check config` reports a second final group, and a `when` value other
  than `final`.
- `wfctl review start <final group>` refuses while any other group has
  unreviewed commits at HEAD, and names those groups.
- The final group gets its own rounds cap from `review.rounds`, counted
  separately, like every other group.
- The final group is required at merge, like every group the trunk lists.
- The worktree guard, `wfctl status`, and the `review` job compute what is
  unreviewed with the same function, so the three agree on which commits the
  final group excuses. The job runs the trunk's wfctl, so the rule applies on
  GitHub only after the change merges.

## Log

- 2026-12-02  proposed    — #945 level 2, from a session chat with the user
- 2026-12-02  rejected    — the user chose to run CodeRabbit first instead, so
  the full panel reviews every commit, CodeRabbit's fixes included. See
  `first-review-group-runs-once`.
