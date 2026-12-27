Run large light-run test selections on four workers

## Goal

A light run that selects many tests finishes sooner, because it runs them on four workers when that saves time.

## Context

`wfctl verify --light` picks its tests with `.github/scripts/changed_tests.py`. Since #942, the script uses four workers only when it selects the full suite. Every other selection runs on one worker, since starting the workers takes longer than a few test files do.

A selection can be large without being the full suite. For example, a change to a widely tested module selects every test file named for it. On a branch where each fix changes the same slow module, every light run repeats those files on one worker. #949 doesn't help that branch, since its newest change is what selects the slow files.

## Visualization

No drawing: the change is one threshold in one script, and a drawing would repeat the text.

## Scope

In scope:

- Measure how large a selection has to be before four workers save time.
- Use four workers above that size.

Out of scope:

- Which tests a light run selects. #949 covers that.
- The number of workers a full run uses.

Dependencies: none. #949 changes the same script, so whichever merges second has to merge the other's change.

## Decisions and constraints

- The maintainer decided on 2026-12-26 to keep this separate from #949.
- Use four workers rather than one for each CPU, since other worktrees run their tests on the same machine (`AGENTS.md`).
- The work decides whether to measure size by number of files, by number of tests, or by recorded time.

Verified: `changed_tests.py` passes `-n 4` only for the full suite (read on `main`, 2026-12-26).
Verified: the full suite holds about 2,750 seconds of test time and took 763 seconds on four workers (one run on a 6-core machine, 2026-12-26).
Assumed: some selections short of the full suite are large enough to benefit. Not measured. Timing the largest ones on one worker and on four would show it's wrong.

## Acceptance criteria

- [ ] The change records how long selections of at least three sizes take on one worker and on four. Verified by the table in the PR.
- [ ] A selection above the chosen size runs with `-n 4`, and a smaller one doesn't. Verified by a test in `tests/test_changed_tests.py`.
- [ ] If four workers never save time short of the full suite, the issue closes with those measurements and no code change. Verified by the same table.

## References

- #942 made the tests safe to run in parallel and set four workers for the full suite.
- #949 narrows which tests a light run selects.

