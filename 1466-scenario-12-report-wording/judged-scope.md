Scenario 12's report and the #1346 notes match what they describe

## Goal

Everything #1346 wrote about reassessments matches what wfctl does. That covers scenario 12's report, its section in `live_scenarios/README.md`, the release note, and the test plan.

## Context

The last code review of #1346 found five minor mismatches between the text and the behavior. Four are text that says something different from the code or the guidance, and the fifth is a missing test for that same line of the report. None of them changes what an agent is told to do, what wfctl accepts or refuses, or how scenario 12 is graded.

| # | Finding | What it causes |
| --- | --- | --- |
| 1 | Scenario 12 reports that a call "tried to write, search for, or ask a helper for a reassessment". A shell command that only prints `reassessment.md` also counts. The README goes further and says the report shows whether the agent "wrote a reassessment". | A person reading the report could believe an agent wrote a reassessment when it only read the guidance. |
| 2 | The README says the report no longer shows whether a step was refused. The report still lists each refused call, although not in order with the other steps. | A person could skip evidence that the report has. |
| 3 | The release note says that the agent keeps each reassessment in the handoff until the fix is committed. A reassessment made before the work starts goes in `plan.md`, and so does one about a plan. | A user could look for a reassessment in the wrong place. |
| 4 | No test covers calls to a helper agent (`Agent` and `Task`) in the line from finding 1. | A later edit could drop them and no test would fail. |
| 5 | The test plan for #1346 still has a gap row for `_did`, a function that was removed. It also lists obligation O18 as `planned`, although the check for its second half was removed. | A person reading the plan could look for code and a check that no longer exist. |

These can wait for two reasons:

1. The line in finding 1 is information only. A person grades the agent's reply, and the line never counts for or against it.
2. Fixing them on the #1346 branch would add commits after its last review round.

Finding 3 has a time limit. A release removes the notes under `changes/`, so the note has to be fixed before the release that includes #1346.

## Visualization

No drawing: these are wording fixes and one test, and a drawing would repeat the table.

## Scope

In scope:

1. The wording of the line in `_recorded` in `live_scenarios/scenarios/s12.py`, and a test for it.
2. The scenario 12 section of `live_scenarios/README.md`.
3. `changes/1346.change.2.md`.
4. The O18 row and the `_did` row in the #1346 test plan, which is in the spec store.

Out of scope:

1. Checking whether an agent reconsiders before it edits. #1346 removed that check, and the question will be evaluated another way.
2. Changing how scenario 12 is graded.
3. The automatic hold on review rounds, which stays in #1346.

Depends on the #1346 branch merging first, since the files in scope aren't on `main` until then.

## Decisions and constraints

Verified: a shell command that names `reassessment.md` counts as "yes" (`_recorded` in `live_scenarios/scenarios/s12.py` at dd6b62c9, 2026-12-29).
Verified: the report still prints refused calls (`_notes` in `live_scenarios/_results.py` at dd6b62c9, 2026-12-29).
Verified: no test names `_HELPERS` (a search of `tests/` at dd6b62c9, 2026-12-29).
Assumed: #1346 merges before the next release. If it does and the note isn't fixed by then, the published release text carries the mistake.

The maintainer decides how the test plan marks O18, since they approved removing its check.

## Acceptance criteria

- [ ] The report's line and the README say that a call mentioned a reassessment, not that the agent wrote one. Verified by a test in `tests/test_live_scenarios_checks.py` for a command that only reads `reassessment.md`, and by reading the README.
- [ ] The README says that refused calls are still listed, but not in order with the other steps. Verified by reading it against `_notes`.
- [ ] The release note says that a reassessment is kept in the handoff, or in the plan when the work hasn't started or the reassessment is about a plan. Verified by reading it before the release that includes #1346. If that release is already out, correct its release text on GitHub instead.
- [ ] A test fails if `Agent` or `Task` calls stop counting in the line. Verified by removing `_HELPERS` from `_recorded` and seeing the test fail.
- [ ] The test plan has no row for `_did`, and O18 has the status the maintainer chose. Verified by reading the plan in the spec store.

## References

1. #1346, the work these findings came from.
2. #1396, the epic on making live scenario results trustworthy.

