# Test plan: Baseline how WFCTL and PFMS deliver before the coding profile

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 6d4bc9d1857a8bb4d3dbf5e634dffc9808f4e308 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds an evaluation, the script that computed it, and a release note, and changes nothing under `wfctl/`. Nothing wfctl ships imports or runs the script.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check` on the evaluation file.

This plan was written after the script, not before it.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The report counts final, out-of-date, and missing measurements, and says how copies were settled | — | exemption claimed | none: a research result, evaluation finding 1 and the private report |
| O2 | AC2 | Two runs over one frozen list give the same numbers | — | exemption claimed | none: checked by hand, by running it twice and comparing checksums |
| O3 | AC3 | Each measure has a definition and a value, or Unknown with a reason | — | exemption claimed | none: a research result, the private report |
| O4 | AC4 | The report answers the PFMS observation from matched deliveries | — | exemption claimed | none: a research result, the private report |
| O5 | AC5 | The report ranks at most five recommendations, and the maintainer reviews them | — | escalated | none: see E1 |
| O6 | AC6 | The end date is recorded and precedes any coding profile | — | exemption claimed | none: a research result, evaluation coverage row 6 |
| O7 | AC7 | No PFMS figure or raw measurement is public | — | exemption claimed | none: checked by hand, by reading the staged files and the PR body |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step reads the output. The script reports a branch with no logs as Unknown, not zero |
| P3 presence stands in for the condition | no: no code reads the evaluation's findings |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: the script runs by hand |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: only the script reads its configuration, and it runs by hand |
| P11 instructions contradict the code | no: the evaluation isn't an agent instruction |

## Escalations

- E1  AC5 is verified by the maintainer's review of the ranked recommendations, and the maintainer hasn't ruled on them. Decides: maintainer. Held: the PR says "Part of #1505" and doesn't close the issue.

## Assumptions

- The diff touches only the evaluation, its script, and the release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.
- The maintainer answers E1.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

Coverage: none: nothing under `wfctl/` changes

No case applies, so there is no case evidence and no gap to list.

The script's numbers were checked by hand. Two runs over one frozen list gave identical files. A separate script, sharing no code with it, recomputed five deliveries from Git and their saved records, and all 11 figures matched for each. A second separate script gave the same counts of repeat review runs.
