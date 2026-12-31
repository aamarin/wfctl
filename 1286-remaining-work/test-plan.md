# Test plan: Evaluate how to see what a merged delivery still owes

Route: no-spec
Depth: exemption claim

This plan was written on 2026-12-31, after the evaluation and its reviews. `wfctl pre-open` found it missing.

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | e55add9110f81b2d82cbb382563d8890c0d6f189 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds an evaluation, nine trial files, and a release note, and nothing under `wfctl/agents/`.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1286, AC6 | The evaluation records its coverage, limits, and recommendation for the maintainer to review | unit | exemption claimed | none: a document with no runtime effect, and `wfctl arch check` reads it |
| O2 | issue #1286, AC1, AC2, AC3, AC4, AC5, AC7 | The criteria this branch doesn't finish stay on #1286 | walkthrough | escalated | E1 |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: nothing reads the evaluation's content |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses the files |
| P11 instructions contradict the code | no: the recommended question ships in no skill or command |

## Escalations

- E1  #1286 has 7 criteria. This branch meets AC6, partly meets AC2 and AC5, and leaves AC1, AC3, AC4, and AC7 open. The PR would say "Part of", and the issue would stay open. Decides: maintainer. Held: the issue stays open.

## Assumptions

- The diff touches only `docs/architecture/scans/` and the release note. A file outside those voids the exemption claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms that the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.
- E1 is answered.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

- E1 answered: maintainer: yes to opening the PR with both issues left open (given in the `Wfctl-orch-google` session on 2026-12-31 and passed on to this one)

## Implementation

Coverage: none: the change is documents only

### Case evidence

None. The plan has no cases.

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
