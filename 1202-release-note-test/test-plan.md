# Test plan: Stop a test from reading a release note the release deletes

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| issue #1202 | 0702f14621883213b6795650ffa1787c0934af71 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption
for a change with no runtime or agent-facing effect: it removes one entry from
a test's list of files and adds a release note. Nothing under `wfctl/` changes.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the
   release note check, and the import check.
2. The six checks `main` requires before a merge.

## Obligations

None.

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: no new check reads a file's presence |
| P4 two components disagree | no: the six copies that stay in the list are still compared with the same phrase |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing host-specific runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing new is parsed |
| P11 instructions contradict the code | no: no agent instruction changes |

## Escalations

None.

## Assumptions

- The diff touches only `tests/test_resolving_findings_skill.py` and the
  release note. Any other file voids the claim.

## Completion criteria

- With `changes/1167.change.md` absent, the existing test fails before the
  edit and passes after it.
- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing
  effect, and the maintainer confirms it at the PR.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

The existing test is the evidence, and the change adds no case. With
`changes/1167.change.md` absent, the test failed at `0ef79c54` with
`FileNotFoundError` (1 failed, 6 passed). It passes at `48245402` with the note
still absent (6 passed).

No gap: the change edits no production code.

Coverage: none, since no line under `wfctl/` changed.
