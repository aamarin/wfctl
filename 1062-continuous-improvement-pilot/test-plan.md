# Test plan: Assess whether our evidence can judge the methodology enhancements

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 27122a570544888d31b9365777659f6c6876ce09 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect: it edits `docs/architecture/scans/1062-evaluation.md` and a release note, and nothing under `wfctl/agents/`.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.

## Obligations

Each criterion in #1062 is about evidence or a person's decision, so no test on this branch can show it. The PR body says which ones are met and which are still open. An exemption here doesn't mean the criterion is met.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The maintainer accepts the pilot scope and the worktrees | walkthrough | exemption claimed | none: this change has no behavior to test |
| O2 | AC2 | A current and a new worktree can both use the convention | walkthrough | exemption claimed | none: this change has no behavior to test |
| O3 | AC3 | A sample recovers method identity, trigger, reviewer context, and feedback links | walkthrough | exemption claimed | none: this change has no behavior to test |
| O4 | AC4 | The retrospective reruns from frozen evidence | walkthrough | exemption claimed | none: this change has no behavior to test |
| O5 | AC5 | A second retrospective is independently challenged | walkthrough | exemption claimed | none: this change has no behavior to test |
| O6 | AC6 | No change to review caps, approval authority, or private evidence exposure | walkthrough | exemption claimed | none: this change has no behavior to test |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: nothing reads the scan's content |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses the files |
| P11 instructions contradict the code | no: the scan isn't an agent instruction |

## Escalations

None.

## Assumptions

- The diff touches only the scan and the release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- A commit message and the PR body's Validation section state the claim.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) 83fc5b33fce96271f8008ef84b00a7b4fbfe52bc on 2026-12-24T01:14Z

## Open clarifications

None.

## Implementation

Coverage: none: the change edits a document, so there is no changed code to read

### Case evidence

None. The change claims the testing policy's exemption, stated in commit a6c4be86.

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
