This plan is for wfctl #735, commit `f397a9d1`, which added a README section
on review and boundaries and updated `docs/reference.md`. It's planned against
wfctl's testing policy as it stands today, with the two files hashed as they
were before the commit.

# Test plan: Say in the README that wfctl reviews each change and checks boundaries

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| README.md | 2ca31df370d72bfe7b15cc687b19a7031cd92861 |
| docs/reference.md | e35e01a2f81798561fda11e1effd3055c59320e4 |
| issue #735 | 8bcde2ae403adfb0164ae75c182f3c72da3672c6 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its
exemption for a change with no runtime or agent-facing effect: it edits
`README.md`, `docs/reference.md`, and a release note, and nothing under
`wfctl/agents/`, which the policy says never qualifies.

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
| P3 presence stands in for the condition | no: nothing reads the README's content |
| P4 two components disagree | no: the README links to `docs/reference.md` for detail rather than repeating it |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses the files |
| P11 instructions contradict the code | no: the README isn't an agent instruction; the code review group reads it against the code |

## Escalations

None.

## Assumptions

- The diff touches only `README.md`, `docs/reference.md`, and the release
  note. A file outside those three voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing
  effect, and the maintainer confirms it at the PR.
- The PR body's Test Details section states the claim.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.

---

Had the change also edited a file under `wfctl/agents/`, such as a skill the
README describes, the policy rules the exemption out. The depth becomes
`light`, and the plan gains an obligation for the edited skill and a
walkthrough case after `install-skills`.
