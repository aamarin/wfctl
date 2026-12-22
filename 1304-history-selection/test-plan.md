# Test plan: research on collecting a developer's authorized evidence

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 42b5e6815dfd065c712407f36cfdafd68180949b |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md`, under Exemptions: a change with no runtime or agent-facing effect, such as an edit to `docs/` or a release note, needs no additional behavioral test. This change adds a research report and a release note. The code review group checks the claim, and the maintainer confirms it at the PR.

The five commands in `wfctl verify` and the six required checks on the PR still run.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The source list gives the same scope from two working folders | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 1 has the evidence |
| O2 | AC2 | Each permission can be granted or refused alone | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 2 has the evidence |
| O3 | AC3 | An agent's commit in a confirmed period stays unknown until that decision is confirmed | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 3 has the evidence |
| O4 | AC4 | Every item lands in one class, and gaps are reported | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 4 has the evidence |
| O5 | AC5 | Each origin has a rule or an honest unknown, with a reviewed example | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 5 has the evidence |
| O6 | AC6 | A preference traces to its evidence and back, with a rule for withdrawal | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 6 has the evidence |
| O7 | AC7 | Professional and personal evidence stay apart, and the employer's questions are named | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 7 has the evidence |
| O8 | AC8 | No real history was read | walkthrough | exemption claimed | none: no runtime or agent-facing effect. The report's finding 11 has the evidence |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 | no: the change has no code |
| P2 | no: the change has no code |
| P3 | no: the change has no code |
| P4 | no: the change has no code |
| P5 | no: the change has no code |
| P6 | no: the change has no code |
| P7 | no: the change has no code |
| P8 | no: the change has no code |
| P9 | no: the change has no code |
| P10 | no: the change has no code |
| P11 | no: the change has no code |

## Escalations

None.

## Assumptions

- The report was checked with eight throwaway scripts on made-up data. #1304 asks for them to be thrown away, so they aren't cases here.
- The scope amendment on 2026-12-22 moved the unknown-share estimate to #1305 and changed no acceptance criterion, so the obligations stay the same.
- A second amendment on 2026-12-22 says that the procedure is a draft and that #1371 blocks #1305. It changed no acceptance criterion either.
- The maintainer accepted on 2026-12-22 that a research report needs no new automated tests. Every existing check still runs.

## Completion criteria

The code review group and the maintainer accept the exemption claim, and `wfctl verify` passes.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

The report and the release note are written. The change has no code, so there is no test evidence to record.
