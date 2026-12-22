# Test plan: Evaluate how agents explain engineering decisions across runtimes

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 28a03619f718280f81e4a0e3981c1bc5ab466180 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It edits `docs/architecture/scans/1267-evaluation.md` and adds the release note `changes/1267.none.1.md`, and it changes nothing under `wfctl/agents/`, which the policy says never qualifies.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.

## Obligations

Each acceptance criterion is a research result, not a behavior a test can observe. The evaluation scan is where each one is delivered, and finding 56 gives each criterion's final status.

The issue lists eight criteria, and the agreed scope carries seven. The extra one is the issue's first criterion, the four-cell comparison of the 200-character limit and the Stop hook. It was added to the issue after the scope was agreed, and the maintainer declined it as a scope change on 2026-12-20, so it has no obligation below. Finding 56 still reports it, in row 1, as decided without the comparison, with causation unresolved. The obligations below follow the agreed scope's numbering, so AC1 to AC7 here are rows 2 to 8 of finding 56.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The scan holds a sanitized case table (finding 1; finding 56, row 2) | none | exemption claimed | |
| O2 | AC2 | The scan compares first replies by host and approach and keeps human and automated judgments apart (finding 56, row 3, partially evaluated) | none | exemption claimed | |
| O3 | AC3 | The scan reports the #1175 comparison for the pending and recorded states (finding 56, row 4, not evaluated, since the #1175 runs were scored for review-limit facts only) | none | exemption claimed | |
| O4 | AC4 | The scan compares original and displayed answers and names unavailable capabilities (finding 56, row 5) | none | exemption claimed | |
| O5 | AC5 | The scan keeps cost and latency apart by phase, with the limits of the measurements (finding 56, row 6, partially evaluated) | none | exemption claimed | |
| O6 | AC6 | The scan is committed at `docs/architecture/scans/1267-evaluation.md` with a verdict, coverage rows, alternatives, and a recommendation (finding 56, row 7) | none | exemption claimed | |
| O7 | AC7 | The scan evaluates approval clarity apart from explanation quality (finding 56, row 8, failed. On 2026-12-21 the corrective work moved to #1181 and the regression coverage to #1245, and the criterion stays failed) | none | exemption claimed | |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: nothing reads the scan's content to decide a step, apart from its Verdict and coverage row shape, which the code review checked |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses the files |
| P11 instructions contradict the code | no: the scan isn't an agent instruction, and the code review group checked its claims against the code |

## Escalations

None.

## Assumptions

- The diff changes only the scan and the release note. A file outside those two voids the claim.
- An exemption covers whether a test is needed, not whether a criterion is met. Criteria AC2 and AC5 are partially evaluated, AC3 isn't evaluated, and AC7 failed, as finding 56 says, and the PR body names each one.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's validation section states the claim.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
