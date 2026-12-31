# Test plan: Evaluation of how a personal coding skill is installed, invoked, and trusted

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 87d2b0b64e1a825179ab693a1baa2dd20e3d2455 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds an evaluation, its drawing, and a release note, and changes nothing under `wfctl/`.

These checks still run: the commands `wfctl verify` runs, the checks `main` requires before a merge, and `wfctl arch check` on the evaluation file.

This PR is part of #1504 and doesn't close it. The issue's criteria need the dry run and the first real session, which come later. Each row below says what this PR contributes and what's left.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The developer runs the analysis skill from its guide | — | exemption claimed | none: not delivered here. #1305's run shows it |
| O2 | AC2 | Each inferred preference can be confirmed, changed, rejected, or deferred | — | exemption claimed | none: not delivered here. #1438's runs on made-up history showed it, and #1305's run shows it on real history |
| O3 | AC3 | A standard `SKILL.md` is saved only after its exact text is approved | — | exemption claimed | none: not delivered here. #1305's run shows it |
| O4 | AC4 | The skill works on another machine after a copy by hand | — | exemption claimed | none: not delivered here. Checked by one copy after #1305 |
| O5 | AC5 | The skill can be invoked in a chosen project with the developer's normal settings | — | exemption claimed | none: checked by hand in a throwaway project, evaluation "What we ran". The dry run in the chosen project is left |
| O6 | AC6 | The agent follows the preferences, and the project's rules win a conflict | — | exemption claimed | none: checked by hand, evaluation "What we ran". One session in the chosen project is left |
| O7 | AC7 | A session without the skill behaves as before, and another project isn't affected | — | exemption claimed | none: the trials without the skill are in the evaluation. The dry run is left |
| O8 | AC8 | No skill text, evidence, or path is in a public or synced place | — | exemption claimed | none: no real skill exists yet. The files in this PR were read for private text |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step reads the evaluation |
| P3 presence stands in for the condition | no: no code reads the evaluation |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes. The evaluation says that nothing notices a changed skill, and #1513 covers it |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing ships. The evaluation defers Codex and IBM Bob |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing reads a new value |
| P11 instructions contradict the code | no: the evaluation isn't an agent instruction |

## Escalations

None.

## Assumptions

- The diff touches only the evaluation, its drawing, and the release note. Any other file voids the claim.

## Completion criteria

- `wfctl verify` and the required checks pass.
- The code review group confirms the exemption, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) d78d364ef658ca28b25eceee5ec9226e351ad766 on 2026-12-31T19:01Z

## Open clarifications

None.

## Implementation

Coverage: none: nothing under `wfctl/` changes
