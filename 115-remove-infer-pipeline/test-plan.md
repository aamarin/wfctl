# Test plan: Remove `infer_pipeline`, which nothing calls

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #115 | 6dd111b280fa7752ddf8fba996d11133cabd7497 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/the-underscore-is-the-module-contract.md | 02f94f21f0d22186aee5bb61f0b9644792d0933a |

## Policy

`docs/architecture/testing-policy.md` applies. The change deletes a function
from `wfctl/_pipeline.py` that no command, hook, or skill calls, so it alters
no behavior and the failing-test-first rule has nothing to reproduce. The plan
doesn't claim the exemption, since the change edits runtime code and the
exemption's examples are all docs and comments. It plans at `light` depth
instead and reuses the test that already shows the behavior the deleted
assertion repeated.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the
   release note check, and the import check.
2. The six checks `main` requires before a merge.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #115 | A step that reads `skipped` still lets the pipeline advance past it, and a test still asserts that once the `infer_pipeline` assertion is gone | unit | reused | C1 |
| O2 | issue #115 | No code or test in the repository imports or calls `infer_pipeline` after it's deleted | unit | planned | C2 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_storyctl.py::TestInferPipeline::test_clarify_skipped_when_spec_predates_the_gate | O1 | |
| C2 | the full suite collects and passes, and `ruff` reports no undefined name, after the function is deleted | O2 | |

C1 keeps its first two assertions, `steps[2].state == "skipped"` and
`_current_step_name(steps) != "clarify"`. The second is the one that shows
`skipped` advancing the pipeline, and it's the fact the deleted assertion
restated through `infer_pipeline`'s boolean view.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step or file is read differently |
| P3 presence stands in for the condition | no: no condition changes |
| P4 two components disagree | C1: `_current_step_name` stays the one place that decides `skipped` doesn't block |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing host-specific changes |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses a file |
| P11 instructions contradict the code | C2: no skill or doc names `infer_pipeline` as an entry point, and the current-state view is updated to stop describing it |

## Escalations

None.

## Assumptions

- `wfctl._pipeline` is an internal module, so no tool outside this repository
  imports `infer_pipeline`. Nothing documents it as an entry point.

## Completion criteria

- C1 and C2 pass, and the five `wfctl verify` commands and the six required
  checks pass.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.

## Implementation

Coverage: none: the changed lines under `wfctl/` are a deleted function and one edited comment, so no added line has a branch to cover; decisions read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_storyctl.py::TestInferPipeline::test_clarify_skipped_when_spec_predates_the_gate | reused, changed for O1: dropped the third assertion, `dict(infer_pipeline(...))["clarify"]`; the two assertions above it are unchanged; passes at ca6d55c2 |
| C2 | full suite, `ruff check wfctl/ tests/`, `mypy` | can't fail before: shows the removal left no caller, which is only checkable once the function is gone; `tests/test_storyctl.py` and `tests/test_architecture_view.py` pass, ruff and mypy are clean at ca6d55c2, and `git grep infer_pipeline` finds it only in the proposed record `the-underscore-is-the-module-contract.md` and the current-state view's note that it was removed |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
