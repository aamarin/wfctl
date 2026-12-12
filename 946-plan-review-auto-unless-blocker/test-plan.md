# Test plan: Plan review waits for a person only for the revision

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #946 | d02e32ad52bc8947798c043f08c6813b9d043cc1 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters when an
attended run stops, so it commits a failing test before the fix, and no
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #946, "What should change" | Attended, a plan with no review yet names `/plan-review` with `auto: true` | unit | planned | C1 |
| O2 | issue #946, "What should change" | Attended, a plan edited after a clean review reads stale and names `/plan-review` with `auto: true` | unit | planned | C2 |
| O3 | issue #946, "What should change" | A review with `N BLOCKER findings open` names `/plan-review` with `auto: false` attended and `auto: true` under auto-approve | unit | reused | C3 |
| O4 | issue #946, "What should change" | Attended, a plan revised against an open BLOCKER reads stale and names `/plan-review` with `auto: true`, since the next run is a review | unit | planned | C4 |
| O5 | issue #946, "What should change" | Attended, a clean review with no scan file names `/plan-review` with `auto: true` | unit | planned | C5 |
| O6 | issue #946, FR-003 stop unchanged | A clean review with its scan file stops before `tasks` when attended, and not under auto-approve | unit | reused | C6 |
| O7 | testing-policy.md, Rules | The tests for O1, O2, O4, and O5 fail before the fix | unit | planned | C1, C2, C4, C5 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_plan_review_continuation.py::test_a_plan_nobody_has_reviewed_names_the_review, with the attended expectation changed to `auto: true` | O1, O7 | yes |
| C2 | new: a clean review followed by a plan edit names `/plan-review` with `auto: true` in both modes | O2, O7 | yes |
| C3 | tests/test_plan_review_continuation.py::test_a_review_with_an_open_blocker_names_the_review_again | O3 | |
| C4 | tests/test_plan_review_continuation.py::test_a_revised_plan_names_the_review_again, with the attended expectation changed to `auto: true` | O4, O7 | yes |
| C5 | new: a clean review with no scan file names `/plan-review` with `auto: true` in both modes | O5, O7 | yes |
| C6 | tests/test_plan_review_continuation.py::test_a_clean_review_stops_before_tasks_unless_the_mode_was_granted | O6 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C3, C4: the reader's row decides the hold, not a match on the annotation's text, so "1 BLOCKER findings open" and a stale reading over a report with an open BLOCKER are both covered |
| P2 silence reads as success | C1: a missing report doesn't read as a clean review |
| P3 presence stands in for the condition | C5: a report with no scan file still names `/plan-review` |
| P4 two components disagree | C3: the `/plan-review` wrapper revises only on `N BLOCKER findings open`, and that is the only reading held for a person |
| P5 gate trusts an input the actor can change | no: the BLOCKER count comes from the review report as before, and the change adds no input |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no command or step changes |
| P8 second host behaves like the first | no: the payload doesn't depend on the host |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: a malformed report already reads as its own annotation, which stays automatic |
| P11 instructions contradict the code | C3: the `/plan-review` wrapper and `speckit-orchestrate` read `auto` from the payload and keep no flag of their own |

## Escalations

None.

## Assumptions

- A pass a repository declares keeps its declared `on_finish` whatever its
  reading. Only the built-in plan review reader holds a single reading for a
  person.

## Completion criteria

- C1, C2, C4, and C5 fail before the fix and pass after it.
- C3 and C6 still pass.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.
