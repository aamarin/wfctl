# Test plan: Evaluate the Parable shell parser for the worktree guard

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | fafd581ae25ae0b0dae4f9fd2604a94d19b1233e |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds a research file, `docs/architecture/scans/1128-evaluation.md`, and a release note, and changes nothing under `wfctl/`.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check` on the evaluation file.

This plan was written after the evaluation, when `wfctl pre-open` found that the branch had none.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The issue records the direction the maintainer chose | — | exemption claimed | none: the issue holds the direction, and no code changes |
| O2 | issue #1128, additional criterion 1 | The evaluation file records the comparison of both revisions and the actual results | — | exemption claimed | none: a research file, checked by `wfctl arch check` and both review groups |
| O3 | AC2, AC3, and issue #1128, additional criteria 2 - 7 | Each criterion is met by the guard change or by its follow-up issues | — | escalated | none: see E1 |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check. The evaluation measures this failure in today's guard |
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

- E1  This stage was approved for research only, so eight of the issue's criteria aren't met yet. AC2 and additional criterion 7 need follow-up issues. AC3 and additional criteria 2 - 6 need the guard change, though the evaluation gives early evidence for some of them. Decides: maintainer, who confirms that they stay open in #1128 when the evaluation merges. Held: the PR says "Part of #1128" and doesn't close the issue.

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

- E1 answered: maintainer: keep #1128 open and preserve all unmet acceptance criteria, with the PR as "Part of #1128" (reply in the #1128 session, 2026-12-30)

## Implementation

Coverage: none: the change has no code

No case applies, so there is no case evidence and no gap to list.
