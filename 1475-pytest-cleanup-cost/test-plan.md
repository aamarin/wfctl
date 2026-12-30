# Test plan: Find what makes test runs stall, and whether a fix is justified

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | b4919590389994bfa0adc1998379509920fb7fc2 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds a research file, `docs/architecture/scans/1475-evaluation.md`, and a release note, and changes nothing under `wfctl/`.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check` on the evaluation file.

This plan was written after the evaluation, when `wfctl pre-open` found that the branch had none.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The evaluation names the code that does the cleanup, when it runs, and what slows it | — | exemption claimed | none: a research file, findings 1 and 2 |
| O2 | AC2 | The evaluation says what each possible cause contributes | — | exemption claimed | none: a research file, findings 2, 3, and 4 |
| O3 | AC3 | The evaluation reports a controlled experiment that changes only the cleanup | — | exemption claimed | none: a research file, finding 1 |
| O4 | AC4 | The evaluation says how often full and light runs are delayed, in a stated sample | — | exemption claimed | none: a research file, finding 5 |
| O5 | AC5 | The evaluation reports the cleanup's elapsed time, CPU time, and disk activity | — | exemption claimed | none: a research file, finding 5 |
| O6 | AC6 | The evaluation gives timings with one and three worktrees, and one and four workers | — | exemption claimed | none: a research file, finding 4 |
| O7 | AC7 | The evaluation compares the options against the five requirements | — | exemption claimed | none: a research file, finding 7 |
| O8 | AC8 | The evaluation says whether pytest's own settings are enough | — | exemption claimed | none: a research file, finding 6 |
| O9 | AC9 | The evaluation says whether cleanup changed the timings behind #1402's cutoff | — | exemption claimed | none: a research file, finding 8 |
| O10 | AC10 | The maintainer reviews the recommendation and decides what happens to #943 | — | escalated | none: see E1 |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: no code reads the evaluation's findings |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the change adds no file that code parses for a value |
| P11 instructions contradict the code | no: the evaluation isn't an agent instruction |

## Escalations

- E1  The evaluation recommends one pytest setting and superseding #943. AC10 is verified by the maintainer's review, which happens after the PR opens. Decides: maintainer. Held: the PR says "Part of #1475" and doesn't close the issue.

## Assumptions

- The diff touches only the evaluation file and the release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.
- The maintainer answers E1.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

- E1 answered: maintainer: reviewed the findings and the recommendation, and approved the setting as its own change. #943 is narrowed to protecting a failed run's files and stays on hold, instead of being superseded in full as the evaluation recommends (in the #1475 session, 2026-12-30)

## Implementation

Coverage: none: the change has no code

No case applies, so there is no case evidence and no gap to list.
