---
status: accepted
diagram: data-flow
governs: evidence-and-derivation, worktree-guard, consumer-repo
supersedes: first-review-group-runs-once
---

# The first review group runs once, and a person can skip it

## Decision

A repository can mark one review group as the first group with `"when":
"first"` in `wfctl.json`. The others wait for the first, and wfctl starts them
only after the first group has reviewed a commit on the branch. Once that
review is done, new commits don't need the first group's review. Every other
group still reviews every commit, including the fixes for the first group's
findings.

If the first group can't run, a person can sign off on the first group alone
(using `wfctl review sign-off --group <name>`). That sign-off counts as the
first group's one review, so the other groups can start. It covers no other
group, so the security and code groups still review every commit on the branch.
The command accepts only the trunk's first group and refuses any other name.

wfctl reads which group is first from the trunk's `wfctl.json`, the same copy
`review.rounds` and `review.commands` come from. If a branch marks a group
first, or adds a first group of its own, what each group has to review doesn't
change until the change merges.

## Boundary

![The first group reviews once, every other group reviews every commit, and a person can sign off the first group alone](drawings/first-review-group-sign-off-data-flow.svg)

A solid arrow is a call wfctl waits on, a dotted arrow is a file or note wfctl
reads later, and a red edge ending in ✗ is a claim wfctl doesn't accept.

## Context

Currently, every review group runs on every round, and every group has to
review every commit before a PR can merge. That works for Claude and Codex, but
not for a reviewer with an hourly limit. The CodeRabbit CLI allows 5 reviews an
hour on our plan. Adding it as a third group would spend that allowance on
every round, including rounds where the other groups still find problems.

With this decision, the agent runs the first group, CodeRabbit, and commits
fixes for what it finds. Then it runs every other group on the branch,
CodeRabbit's fixes included, the same way it does today. CodeRabbit runs once
per branch, and the panel reviews its fixes instead of another CodeRabbit run.
After the PR opens, CodeRabbit reviews the whole diff again on GitHub.

Previously, if CodeRabbit couldn't run, for example because its hourly limit
was used up or the CLI wasn't installed, a person released the wait with an
ordinary sign-off (`first-review-group-runs-once.md`). An ordinary sign-off
covers every group, so unblocking a branch that way also waived the security
and code reviews of every commit up to the sign-off. The goal is to skip only
CodeRabbit, which is why this record adds a sign-off for the first group alone.

This decision loosens the check that blocks a PR while a group has unreviewed
commits. The worktree guard runs that check before `gh pr create` and `gh pr
merge`, and the `review` job on GitHub runs it before a merge. That's why this
record carries a threat model.

## Threat model

### Defends against

The check stops an agent from opening or merging a PR whose commits a required
group hasn't reviewed, whether by mistake, by habit, or because a document told
it to.
The agent reaches the check through `gh pr create` and `gh pr merge` in the
worktree guard, and through the `review` job on GitHub when the PR is pushed.
The agent can edit the branch, including its `wfctl.json`, and choose the order
in which it runs the groups.

It doesn't stop an agent that writes a review note by hand or moves the
trunk's ref. The worktree guard blocks note writes separately, and
`review-commands-from-trunk.md` already accepts that limit for the trunk's ref.

### Must keep catching

1. A branch the first group never reviewed: `security and code at A, no rabbit note`
2. A commit another group hasn't reviewed, after the first group's review: `rabbit at A, a fix commit B, no security note at or after B`
3. A trunk group that the branch marks first: `"when": "first" on money-rules in the branch's wfctl.json`
4. A first group that only the branch's `wfctl.json` declares, which owes every commit like any group the branch adds: `a branch adds a group with "when": "first"`
5. More than one first group on the trunk: `two groups with "when": "first"`
6. Starting another group before the first group has reviewed: `wfctl review start security before rabbit has reviewed`
7. A first-group sign-off counted as another group's review: `a first-group sign-off at B, no security note`
8. A first-group sign-off naming a group other than the trunk's first group: `wfctl review sign-off --group security`
9. The security or code group marked first, in any copy of `wfctl.json`: `"when": "first" on security`

### Accepts

1. The first group sees only the code up to its review: `rabbit at A, a commit B that rewrites what rabbit reviewed`
2. The agent runs the first group on an early commit to get it out of the way: `rabbit at a first commit that changes one line`

wfctl can't tell how much of the change the first group saw, and the agent
picks when to run it. Every other group reviews every commit, so the panel
still sees each change the first group missed. CodeRabbit's review on the PR
also reads the whole diff before merge.

### Must let through

1. The other groups reviewing the first group's fix commits without another first-group review: `rabbit at A, a fix commit B, security and code at B`
2. A repository with no first group, which behaves as it does today: `security and code only`
3. The first group running again, which counts as a round: `rabbit at A, rabbit at C`
4. A person's ordinary sign-off, which covers every group as it does today: `sign-off at B`
5. A person's sign-off for the first group alone, which lets the other groups start and still has them review every commit: `first-group sign-off at B, security and code at B`

## Direct baseline

Add CodeRabbit as an ordinary group, with no `when` key. It reviews every
commit, like security and code.

This option requires no code changes. However, it spends at least one
CodeRabbit review per round, including rounds where the other groups still
find problems. Each CodeRabbit fix also costs another full round. With 5
reviews an hour, a branch with two CodeRabbit findings can use up the allowance
before it merges. That's why the decision has CodeRabbit review once.

## Owns truth

wfctl decides whether the first group still has to review a branch. It reads
the trunk's `wfctl.json`, the review notes, and the sign-offs. In the notes, it
checks only whether the branch has a review, an ordinary sign-off, or a
first-group sign-off for the first group, and never reads anything written in a
commit.

The user decides whether to skip the first group on a branch. The agent
shouldn't decide this, since skipping a review is always cheaper for it. The
user approves each `wfctl review sign-off` at the permission prompt, and the
worktree guard blocks notes written by hand. As a result, the agent can produce
a review note only by running the group.

## Considered

- The direct baseline, CodeRabbit as an ordinary group. We didn't choose this
  because every CodeRabbit fix costs another CodeRabbit review, which spends
  the hourly allowance.
- Run CodeRabbit last, after the other groups approve, and let its fix commits
  skip the other groups (`final-review-group-covers-later-commits.md`). We
  didn't choose this because only CodeRabbit would see those fixes, and wfctl
  can't tell a fix commit from any other change. Running CodeRabbit first
  keeps the full panel on every commit.
- Run CodeRabbit first by convention, without a refusal in `wfctl review
  start`. We didn't choose this because nothing would stop the agent from
  running it after the panel. Its fixes would then cost the panel another round,
  which is the work running it first avoids.
- Read `when` from the branch's `wfctl.json`. We didn't choose this because a
  branch could then mark a group such as `money-rules` first and skip it on
  every later commit.
- A general lifecycle structure, with groups nested under named phases. We
  didn't choose this because only one stage is needed, and a `when` key covers
  it.
- Let the ordinary sign-off release the wait, as `first-review-group-runs-once.md`
  did. We didn't choose this because that sign-off covers every group, so the
  only way to unblock a branch when CodeRabbit can't run would also waive the
  security and code reviews.
- Let a sign-off name any single group. We didn't choose this because a person,
  or an agent asking a person, could then skip the security group alone, which
  loosens the check more than this feature needs.
- Offer no release, so the branch waits for CodeRabbit's limit to reset. We
  didn't choose this because if the machine doesn't have the CodeRabbit CLI
  installed, the branch stays blocked until someone removes the `when` key on
  the trunk.

## Consequences

- `wfctl check config` reports a second first group, a `when` value other
  than `first`, and `when` on the security or code group. A first-group
  sign-off skips that group alone, so if security could be first, a person
  could skip security alone, which is the option this record didn't choose.
- `wfctl review start` refuses every other group until the first group has
  reviewed a commit on the branch or a person has signed off on the first
  group. The refusal names the first group.
- `wfctl review sign-off --group <name>` accepts only the trunk's first group.
  It writes a note naming that group, and the check for unreviewed commits
  counts that note for the first group only. The ordinary sign-off still covers
  every group.
- The first group gets its own rounds cap from `review.rounds`, counted
  separately, like every other group.
- The first group is required at merge, like every group the trunk lists. One
  review, one ordinary sign-off, or one first-group sign-off anywhere on the
  branch meets that requirement.
- The worktree guard, `wfctl status`, and the `review` job compute which
  commits are unreviewed with the same function, so the three agree on what
  the first group still has to review. The job runs the trunk's wfctl, so the
  rule applies on GitHub only after the change merges.

## Log

- 2026-12-03  proposed    — #945 plan walkthrough, from a session chat with the
  user, superseding `first-review-group-runs-once`
- 2026-12-03  accepted    — approved at the permission prompt · drawing drawings/first-review-group-sign-off-data-flow.svg sha256:f2fdf3b0b66b
- 2026-12-04  amended     — names the ordinary sign-off beside the review and the first-group sign-off as meeting the first group's requirement (CodeRabbit on #956)
- 2026-12-04  accepted    — approved at the permission prompt · drawing drawings/first-review-group-sign-off-data-flow.svg sha256:f2fdf3b0b66b
