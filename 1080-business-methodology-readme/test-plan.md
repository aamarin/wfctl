# Test plan: Explain wfctl's business-driven engineering method in the README

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| issue #1080 | a42c0ad8d52023f15a9cf3df972ada8b5bbd96df |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its
exemption for a change with no runtime or agent-facing effect: it edits
`README.md` and `docs/architecture/domain/vision.md`, adds one SVG under
`docs/drawings/`, and adds a release note. It edits nothing under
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
| P3 presence stands in for the condition | no: no test or command reads the README's or the vision page's content, and no architecture view's `covers` line names either file |
| P4 two components disagree | applies to prose only: the README and `vision.md` must agree with each other and with the code, which the code review group and the maintainer read; no test can |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses the files |
| P11 instructions contradict the code | no: neither file is an agent instruction; the code review group reads both against the code |

## Escalations

None.

## Assumptions

- The diff touches only `README.md`, `docs/architecture/domain/vision.md`,
  one new SVG under `docs/drawings/`, and the release note. A file outside
  those voids the claim.
- The SVG renders correctly in light and dark mode only by looking at it, in
  headless Chrome before commit and on GitHub after push, as the drawing
  style says.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing
  effect, and the maintainer confirms it at the PR.
- The new SVG has been rendered and looked at in both themes.
- The PR body's Test Details section states the claim.

## Assessment

Verdict: gaps

- TR-001 (MINOR) The plan says "one new SVG", but the issue allows several drawings or an edit to an existing one.

Reviewed: test-plan.md (planned part) 086ee43e70557106d9a51a7bacc0553305e38809 on 2026-12-09T21:22Z

## Open clarifications

None.

## Implementation

Coverage: none, since the plan claims the exemption and the diff changes no code under `wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |

No cases: the plan claims the exemption. The diff through e01975a3 touches only `README.md`, `docs/architecture/domain/vision.md`, `docs/drawings/readme-method.svg`, and `changes/1080.none.md`, inside the plan's Assumptions. The SVG was rendered in headless Chrome in light and dark mode and looked at before each commit that changed it, 972105ab and e01975a3.

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |

No gaps: the diff changes no line under `wfctl/`.
