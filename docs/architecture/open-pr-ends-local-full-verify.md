---
status: accepted
diagram: data-flow
governs: evidence-and-derivation, trackers
---

# The tracker tells wfctl when a PR is open, which ends local full runs

## Decision

When a repository declares `verify_light` and a branch is ready for its full
run, wfctl asks the tracker whether the branch has an open PR. If it does, a
light pass at HEAD is enough, since CI runs the full suite on every push. If
there's no open PR, or the tracker can't answer, wfctl asks for a full run.
So when the agent pushes a fix after the PR opens, it runs only the light list.
A full run that failed at HEAD still holds the branch with a PR open, since CI
would fail on the same commit.

## Boundary

![wfctl asks the tracker whether a PR is open, and asks for a full run when the tracker can't answer](drawings/open-pr-ends-local-full-verify-data-flow.svg)

A solid arrow is a call the sender waits on. The red edge is the claim wfctl
never accepts from the agent.

## Context

The full run before the PR is the result the PR carries. After the PR opens,
CI runs the full suite on every push. In this repository CI runs the same
`pytest -q` as the local run, on Python 3.11 and 3.13, and skips nothing, so a
local full run after that repeats CI.

wfctl reads the pipeline from files and git, and none of them records that a
PR was opened. Without that fact, every push after the PR opens looks like a
branch that hasn't had its full run yet, and wfctl would ask for one each time.

A repository whose CI skips tests, such as pfms's database integration tests,
still needs a local full run after the PR opens. That repository sets
`verify_light` to an empty list, which keeps a full run every round, as
`light-verify-between-review-rounds` says.

## Direct baseline

Keep the full run required at every commit once the branch is past review,
whether or not a PR is open. This needs no tracker call. Every push after the
PR opens then costs a local full run that repeats CI, which is the cost this
change exists to remove.

## Owns truth

The tracker answers "does this branch have an open PR?". wfctl's own files
can't answer it, because nothing wfctl writes records that a PR was opened.
The agent shouldn't answer it either, since a claim that the PR is open is
what would let it skip the full run, and it would be grading its own work.

This keeps the answer out of the agent's own report, but not out of its reach.
The tracker command is defined in `.agents/trackers/`, which `install-skills`
writes and the agent can edit, so an agent could make the lookup report an open
PR. If it did, the agent would skip the local full run, and CI would still run
the full suite on the PR before it merges. We accept that, since the local run
saves time and doesn't stand in for CI.

wfctl decides "does this branch still need a full run?". It reads the
tracker's answer, and when the tracker fails or times out, wfctl asks for the
full run. A failed lookup then costs a test run and never lets a branch skip
one.

## Considered

- The agent records the PR with `wfctl report-action pr-open` after it runs
  `gh pr create`. This works offline and costs no tracker call. We didn't
  choose it because the agent's own report would decide whether a check runs.
- A hook records the PR when `gh pr create` succeeds. We didn't choose it
  because the worktree guard runs before a command, not after it, and a hook
  that reads command output would only work in agent hosts that run one.
- Drop the rule, and ask for a full run after every push. This is the direct
  baseline, and it repeats CI on every push after the PR opens.

## Consequences

- The tracker finds the PR by the branch name. wfctl reuses that existing
  lookup, the one the session report already makes, so no tracker gains a verb.
- `wfctl status` makes the tracker call only once review is done and the
  latest pass is light, so earlier steps never wait on the network.

## Log

- 2026-12-02  proposed    — #935, brainstorm level 2
- 2026-12-02  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/open-pr-ends-local-full-verify-data-flow.svg sha256:d6f1b4197ce5
