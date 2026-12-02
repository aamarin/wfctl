---
status: accepted
diagram: data-flow
governs: evidence-and-derivation, consumer-repo
---

# A light verify runs between review rounds, and a full verify runs before the PR opens

## Decision

A repository can declare a second command list, `verify_light`, beside `verify`
in `wfctl.json`. `wfctl verify --light` runs that list, and `wfctl verify` runs
the full one. wfctl records which kind ran with the commit it ran against. A
light or full pass at HEAD completes `implement`, so after a review fix the
agent runs only the light list. Before the PR opens, wfctl asks for a full pass
at HEAD, and `wfctl check-body` reports a branch that has only a light one.

A repository that declares no `verify_light` keeps today's behavior: every
round runs the full list. `wfctl check config` and `wfctl verify` print a
notice saying so, with the two choices. The repository either declares a light
list, or sets `verify_light` to an empty list to keep a full run every round
and turn the notice off.

## Boundary

![wfctl runs the list the repository declared and records which kind passed](drawings/light-verify-between-review-rounds-data-flow.svg)

A solid arrow is a call the sender waits on. A dotted arrow is a record read
later.

## Context

Currently, any commit after a review makes the last `wfctl verify` out of date,
since its record binds to a commit. `wfctl status` then asks for `wfctl verify`
again, then the review groups, then `pre-open`. Each `wfctl verify` runs the
whole suite, and in this repository pytest is nearly all of its cost.

Over the 30 days before 2026-12-01, `wfctl verify` ran 254 times across 47
branches, about 68 hours of test runs. The median branch ran it 4 times, and
the busiest ran it 22 times. pytest took a median of 16 minutes per run, while
`ruff`, `mypy`, and the two check scripts took about a second together. Each
extra run also slows every other worktree on the same machine.

The last verify before the PR is the one the PR carries. Between review rounds,
each fix still needs a check, since review rounds keep finding new problems,
but that check doesn't need the full suite.

Only wfctl can make this change. wfctl decides that `implement` is done only
when a verify record matches HEAD, and the repository's command list can't
change that rule. A repository could make its `verify` list light and let CI
run the full suite, which is what #669 proposed. That drops the local full run
before the PR, which this change keeps.

## Direct baseline

The repository makes its own `verify` list light, with `ruff`, `mypy`, and the
tests for the changed files, and leaves the full suite to CI. This needs no
change to wfctl. It removes every local full run, including the one before the
PR, so a branch can open a PR that fails CI on a test the light list skipped.
It also leaves the record and `wfctl status` saying "verified" about a run that
checked less than the repository's full definition of done.

## Owns truth

wfctl records "which kind of run passed, and against which commit?". The agent
can't record it, because a report that a full run passed is a claim nobody can
check. wfctl writes the kind from the list it ran, so a light pass can't be
presented as a full one.

The repository decides "what does a light run check?". wfctl can't decide it,
because wfctl supports any language and has no idea how a repository lays out
its tests. pfms already has a quick mode in its own `pfms check` command, and
wfctl could only guess at what that mode covers.

## Considered

- A separate subcommand, such as `wfctl verify-light`. We didn't choose this
  because both kinds run a declared list and record the result the same way,
  so a second command would repeat the first. `--light` changes only which
  list runs.
- wfctl picks the tests itself, from the files a branch changed. We didn't
  choose this because the mapping from a file to its tests depends on the
  language and the project layout. Each repository already has a tool for it,
  such as pytest-testmon, `vitest --changed`, or pfms's own quick mode.
- Light runs as the default with no repository choice. We didn't choose this
  because wfctl has no light list to run until a repository declares one, and
  a repository whose CI skips tests needs to choose to give up local full runs.
- No notice for a repository that hasn't declared the key. We didn't choose
  this because the repository would keep paying for a full run every round
  without knowing it could choose otherwise.

## Consequences

- wfctl keeps the last light pass and the last full pass apart, so a light run
  never replaces the full pass the PR needs. A record written before this
  change reads as a full pass, since `wfctl verify` ran the full list.
  `design/935-verify-kinds-in-separate-records.md` decides how the two are
  stored.
- `wfctl status` shows which kind passed. Before review is done it names
  `wfctl verify --light` as the next command. After review, a `full-verify`
  substep under `review` names `/full-verify`, a command that runs `wfctl
  verify`.
- `pre-open` and `opening-a-change` say that a full pass comes before the PR.
- Once a PR is open, wfctl stops asking for a full run, as
  `open-pr-ends-local-full-verify` says.

## Log

- 2026-12-02  proposed    — #935, brainstorm level 2
- 2026-12-02  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/light-verify-between-review-rounds-data-flow.svg sha256:c995a8ac7f47
