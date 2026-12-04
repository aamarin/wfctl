---
status: accepted
diagram: data-flow
governs: evidence-and-derivation
---

# Pre-open runs the trunk's copy of the import check

## Decision

The pre-open step runs the import check from the trunk, the same copy CI's
`review` job runs. wfctl reads `.github/scripts/check_imports.py` from the
trunk ref the step already compares against, and runs it on the branch's tree
in two modes:

1. The rule check. A failure, such as an import through a module instead of
   its package, is a problem for the agent to fix.
2. The approval check. A widening nobody has approved, such as a new baseline
   line or a new map arrow, is a problem that needs a person. Under
   auto-approve it goes in the PR body instead.

If the trunk has no copy of the script, the import check finds nothing. A
repository can't declare its own pre-open check in `wfctl.json`.

## Boundary

![Pre-open runs the trunk's copy of the import check on the branch's tree, and never the branch's copy](drawings/pre-open-runs-trunk-import-check-data-flow.svg)

Solid edges are calls. Dotted edges are files read later. The red edge is the
claim wfctl never takes from the branch: the branch's own copy of the script
deciding what counts as a widening.

## Context

The import check runs in `wfctl verify` and in CI. `verify` runs the branch's
copy of the rule check after every review fix, so an import through a module
already fails before the PR opens. The approval check runs only in CI's
`review` job. A review fix can add a baseline line that makes the rule check
pass, and then the agent learns about the widening only when the `review` job
fails on the PR.

`pre-open-is-pipeline-step.md` adds the import check to the pre-open step's
list of checks. The #809 design record left two questions for this change.
The first is whether a repository declares its pre-open checks in
`wfctl.json`. The second is which copy of the script decides what pre-open
reports.

Three drivers decide it, in this order:

1. If the agent edits the branch's copy of the script, pre-open still reports
   every widening the trunk's copy finds. You can test this with a branch that
   deletes a check from the script: pre-open still reports the change to the
   script as needing a person.
2. Pre-open predicts what the `review` job reports on the PR. That job runs
   the trunk's copy, once for the rules and once with `--approvals`
   (`.github/workflows/review.yml`).
3. A repository that doesn't carry the script sees no change. Pre-open there
   prints what it printed before.

## Direct baseline

Add nothing. `verify` already runs the branch's copy of the rule check, and
the `review` job catches a widening once the PR is open. Under auto-approve
that means an unattended run opens a PR whose `review` check fails, with no
earlier sign that the branch widened the check. This option meets driver 3
and misses drivers 1 and 2. It also leaves out the import check that
`pre-open-is-pipeline-step.md` adds to the step.

## Owns truth

The trunk's copy of the import check decides which imports pre-open reports
and which additions need a person's approval. The branch's copy shouldn't
decide, since the agent can edit it, and a script that grades its own branch
could leave out the widening it adds. `wfctl arch approve-imports` and the
`review` job already run the trunk's copy for the same reason, as the comment
above `IMPORTS_APPROVED_PREFIX` in `wfctl/_review_notes.py` explains.

wfctl decides which checks the pre-open step runs. The repository doesn't,
because a `wfctl.json` key would be a contract with every repository that uses
wfctl, and the only check that would use it today is this repository's own
script.

## Considered

- Run the branch's copy, the one `verify` runs. We didn't choose this because
  it fails driver 1: an agent that edits the script on the branch also changes
  what pre-open reports. It also disagrees with the `review` job on any branch
  that changes the script.
- A `pre_open` key in `wfctl.json`, listing commands the way `verify` does. It
  would let any repository add a check. We didn't choose it because a command
  reports only an exit code, so the key would also need a way to tell a
  problem to fix from one that needs a person. It would also need a way to say
  "run the trunk's copy". That's a contract designed around one script. If a
  second repository needs its own pre-open check, that need is the one to
  design the key around.

## Consequences

wfctl's code names the script's path in two places, `wfctl arch
approve-imports` and the pre-open step. Both read it from the trunk, so the
path lives in one constant they share.

Pre-open reads the trunk ref it has locally and doesn't fetch. If
`origin/main` is behind, pre-open runs an older copy of the script than the
`review` job will. `wfctl arch approve-imports` fetches first, so the
approval itself is unaffected.

This doesn't change who approves a widening, and it adds no way around the
approval. The `review` job still fails until the user runs `wfctl arch
approve-imports`. Under auto-approve, pre-open lists the widening for the PR
body, and an unattended run reaches an open PR with a failing `review` check,
which it already did before this change. #813 decides what the PR body says
about the widening.

## Log

- 2026-12-04  proposed  — #810: the pre-open step runs the import check, and
  the #809 design record left open which copy runs and whether a repository
  declares it
- 2026-12-04  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/pre-open-runs-trunk-import-check-data-flow.svg sha256:19b3bc49bb47
