# Test plan: Delete the test that reads a deleted release note

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 322365cc330b2b4b7d15acbf658906a9852a3df7 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its
exemption for a change with no runtime or agent-facing effect. It deletes one
test function from `tests/test_asking_rules.py` and adds a release note. It
edits nothing under `wfctl/`, including `wfctl/agents/`, which the policy
says never qualifies.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the
   release note check, and the import check.
2. The six checks `main` requires before a merge.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | agreed-scope.md, AC1 | No test depends on a release note that a release deletes | integration | exemption claimed | none: a search of the tests, and a run of `tests/test_asking_rules.py` with `changes/1181.change.md` removed, show it |
| O2 | agreed-scope.md, AC2 | `release/v0.35.0`, updated from `main`, passes its checks | integration | exemption claimed | none: CI on the release PR shows it after this change merges |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change removes a text check and adds none |
| P2 silence reads as success | no: the change reads no step or file |
| P3 presence stands in for the condition | no: the change adds no presence check |
| P4 two components disagree | no: the change touches one test function |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: no host-specific code changes |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the change parses no value |
| P11 instructions contradict the code | no: no instruction changes |

## Escalations

None.

## Assumptions

- The diff touches only `tests/test_asking_rules.py` and
  `changes/1386.none.md`. A file outside those two voids the claim.
- CI on `release/v0.35.0` failed only this test, as the issue says. A second
  failure there would need its own fix.

## Completion criteria

- No test reads a numbered note in this repository's own `changes/` folder.
- With `changes/1181.change.md` removed, `tests/test_asking_rules.py` fails
  before the deletion and passes after it. The note is then restored.
- The README test beside the deleted test stays.
- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing
  effect, and the maintainer confirms it at the PR.
- The PR body's section on validation states the claim and says that the
  release PR's CI confirms O2 after the merge.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) The plan puts the exemption claim in the PR body and leaves out the commit message, where testing-policy.md also requires it.

Reviewed: test-plan.md (planned part) 93c47e72ffe1c401efbc598d993eb0bcd568f324 on 2026-12-24T12:30Z

## Open clarifications

None.

## Implementation

Coverage: none: the change removes a test and edits no code under `wfctl/`

### Case evidence

The plan has no cases. These checks show O1, at 1bb8c8a7:

1. With `changes/1181.change.md` removed, `tests/test_asking_rules.py` had 1
   failure and 90 passes before the deletion. The failure was
   `FileNotFoundError` in the deleted test. It has 90 passes and no failure
   after the deletion. The note was restored after each run.
2. A search of `tests/` for `changes/` paths and numbered note names found no
   other test that reads this repository's own notes. The other matches write
   their notes in a temporary repository or only name one in a string.

O2 waits for CI on the release PR after this change merges. The commit message
states the exemption claim, which is what TR-001 asked for.

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
