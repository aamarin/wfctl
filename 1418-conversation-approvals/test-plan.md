# Test plan: A person approves protected commands at Claude Code's prompt

Route: spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | e2e4176d61290c536fe031123d2f05a6096388cd |
| design.md | 23bfdfc7c4c7ea6c1b3ba5f6785007a69c4ea1b1 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds an architecture record and its drawing, marks the record it replaces as superseded, and adds a release note. It changes nothing under `wfctl/`. #1425 builds the design, and its own plan tests the cases in the record's threat model.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check-accept` on the new record.

This plan was written after the design, when `wfctl pre-open` found that the branch had none.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC8, AC10, AC11 | The record holds the table of what each agent can do, covers each decision in scope, compares a simpler alternative, and divides the work | — | exemption claimed | none: the record holds these, and no code changes |
| O2 | AC1, AC3 | The record says what makes an approval cover one exact action, and when a stale one is refused | — | exemption claimed | none: #1425 builds and tests it. The maintainer accepted two limits, listed in #1418 |
| O3 | AC4 | The agent explains the action, and wfctl doesn't check the wording | — | accepted risk (the maintainer, #1418, "Where each criterion stands") | none: the maintainer accepted the limitation |
| O4 | AC9 | A recommendation never counts as an approval, and it isn't saved | — | accepted risk (the maintainer, #1418, "Where each criterion stands") | none: the maintainer accepted the limitation, and #874 researches saving it |
| O5 | AC2, AC5, AC6 | Each approval stays open until it's answered, after a restart or a compacted conversation | — | escalated | none: see E1 |
| O6 | AC7 | A person can answer from another device | — | escalated | none: see E2 |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check. The record lists the forms #1425 has to test |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: no new code reads the record |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs. The record keeps Bob Shell refused |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: existing checks already parse the record's fields |
| P11 instructions contradict the code | no: the record says its two changes start when #1425 ships |

## Escalations

- E1  This design doesn't keep an approval open until it's answered. Decides: maintainer. Held: the PR says "Part of #1418".
- E2  Nobody has tested approving or rejecting from a phone, or the prompt in auto mode. Decides: maintainer. Held: the PR says "Part of #1418".

## Assumptions

- The diff touches only the two records, the drawing, and the release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.
- The maintainer answers E1 and E2.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

- E1 answered: maintainer deferred to #1239 (reply in the #1418 session, 2027-01-02)
- E2 answered: maintainer deferred to #1534 (reply in the #1418 session, 2027-01-02)

## Implementation

Coverage: none: the change has no code

No case applies, so there is no case evidence and no gap to list.
