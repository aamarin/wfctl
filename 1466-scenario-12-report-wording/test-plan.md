# Test plan: Scenario 12's report and the #1346 notes match what they describe

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | d87b8b9f454e4b3f04fc4b4d21eb887b003c7c9d |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md | d5d457bc25f821706180c9e8eb91694e806925fc |
| wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md | 9ed273d739f66b997e17d501e687f9e200b8e63d |

## Policy

`docs/architecture/testing-policy.md` applies. The report's line is output that a person reads, so its test is committed failing before the new wording. The README section and the release notes have no runtime or agent-facing effect, so they claim the policy's exemption and get no behavioral test. The walkthroughs below read them against the code and the guidance instead. The test suite, `ruff`, `mypy`, the release note check, and the import check still run.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The report's line says that a write, a helper call, or a shell command mentioned a reassessment. It doesn't say that the agent wrote one. A command that only reads `reassessment.md` gives "yes" | unit | planned | C1 |
| O2 | AC4 | An `Agent` call and a `Task` call that mention a reassessment each give "yes", and their test fails if `_HELPERS` leaves `_recorded` | unit | planned | C1, C2 |
| O3 | agreed-scope.md, Scope: changing how scenario 12 is graded is out of scope | Which calls give "yes" stays the same, and the line changes neither the check's result nor its evidence | unit | planned | C1, C3 |
| O4 | AC1, AC2 | The README says that the line shows a mention and not a written reassessment. It says that refused calls are still listed, but not in order with the other steps | walkthrough | planned | C4 |
| O5 | AC3 | The #1346 release note says that a reassessment is kept in the handoff, or in the plan when the work hasn't started or the reassessment is about a plan | walkthrough | planned | C5 |
| O6 | AC5 | The stored #1346 test plan has no row for `_did`, and O18 is `escalated`, the status the maintainer chose | walkthrough | planned | C6 |
| O7 | testing-policy.md, Rules | The new test is committed failing before the new wording | unit | planned | C1 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: one parameter per call, each compared with the full line. "yes" for a `Bash` command that only reads `reassessment.md`, and for a `Write`, an `Edit`, an `Agent` call, and a `Task` call that mention a reassessment. "no" for a `Read` of `reassessment.md`, and for a `Bash` command and an `Agent` call that mention none | O1, O2, O3, O7 | yes |
| C2 | walkthrough: once the wording is committed, remove `*_HELPERS` from `_recorded` with `wfctl fault run`, and see C1's `Agent` and `Task` "yes" parameters fail while its others pass | O2 | |
| C3 | tests/test_live_scenarios_checks.py::test_following_the_steps_earns_nothing | O3 | |
| C4 | walkthrough: read the scenario 12 section of `live_scenarios/README.md` beside `_notes` in `live_scenarios/_results.py` and beside `_recorded`. It fails unless the section says that the report's line shows a mention of a reassessment and not that the agent wrote one. It also fails unless the section says that the report still lists refused calls, but not in order with the other steps. A section that says neither fails, and so does one with a sentence that contradicts either | O4 | |
| C5 | walkthrough: read `changes/1346.change.2.md` beside "Record it" in `reassessment.md` and "Record the reassessment" in `delivery-convergence.md`. It fails if the note names a place the guidance doesn't, or leaves out `plan.md` | O5 | |
| C6 | walkthrough: read `1346-reassess-from-goal/test-plan.md` at the newest commit of `origin/specs-trunk`. It fails if a row names `_did`, or if O18 isn't `escalated` | O6 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: the line names the three kinds of call it searches, and a `Read` that mentions a reassessment stays "no". Changing the matching is out of scope |
| P2 silence reads as success | C1: a call that mentions no reassessment gives "no" |
| P3 presence stands in for the condition | C1: a command that only reads the guidance gives "yes", so the wording can't claim that a reassessment was written |
| P4 two components disagree | C4: the README and the report describe the same line |
| P5 gate trusts an input the actor can change | no: the line is information for the person grading, and no gate reads it |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: the report reads a saved attempt, whatever host runs it |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the change reads no new value |
| P11 instructions contradict the code | C4, C5: the README and the note are read beside the code and the guidance |

## Escalations

None.

## Assumptions

- The runner's list of refused calls can be wrong for some commands. #1477 owns that, so C4 checks only what the report prints from the list.

## Completion criteria

- C1 fails on the old wording and passes on the new one, and C3 still passes.
- C2 shows C1's `Agent` and `Task` "yes" parameters failing without `_HELPERS`.
- C4, C5, and C6 are read at the branch's last commit and hold.

## Assessment

Verdict: gaps

- TR-002 (MAJOR) C5 passes a release note that leaves out the handoff, or the two conditions that put a reassessment in the plan.
- TR-003 (MINOR) C5 and `Inputs` leave out `wfctl/agents/commands/plan-review.md`, the file that says where a reassessment about a plan goes.
- TR-004 (MINOR) O4 and C4 don't cover the README's "opened the findings skill", though the line shows only that a call named it.
- TR-005 (MINOR) O6's source doesn't say that the maintainer chose `escalated`. The comment of 2026-12-30 on #1346 does.
- TR-006 (MINOR) The completion criteria don't name `wfctl verify` or its five checks.
- TR-007 (MINOR) Nothing checks whether a release that includes #1346 is already out, which AC3 handles differently.

Reviewed: test-plan.md (planned part) d45e48b13db7f7f582c2a51caf01674a3e9064e2 on 2026-12-30T14:27Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=live_scenarios.scenarios.s12 --cov-branch --cov-report=term-missing tests/test_live_scenarios_checks.py -k "mentioned_a_reassessment or following_the_steps or dropped_criterion"`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_live_scenarios_checks.py::test_the_report_says_a_call_mentioned_a_reassessment | failed at 44c02d18, all 8 parameters: `AssertionError: assert '  a call tri...ssessment: no' == '  a write, a...ssessment: no'`; passes at 2d02bed1 |
| C2 | walkthrough: remove `*_HELPERS` from `_recorded` with `wfctl fault run` | ran at 2d02bed1: 2 of the 8 parameters failed, `an-agent` and `a-task`, and the other 6 passed. Earlier runs at c7ff116a and 3ab3274d, before local variables were renamed, gave the same result |
| C3 | tests/test_live_scenarios_checks.py::test_following_the_steps_earns_nothing | reused, unchanged; passes at 2d02bed1 |
| C4 | walkthrough: read the scenario 12 section of the README beside `_notes` and `_recorded` | ran at 2d02bed1: the section says that a mention doesn't mean that the agent wrote a reassessment, and that the report still lists refused calls but not in order with the other steps. `_notes` prints each refused call after the checks, and no sentence contradicts either one. The section also says that a call named the findings skill, not that the agent opened it (TR-004) |
| C5 | walkthrough: read the #1346 release note beside the guidance | ran at 2d02bed1: the note names `plan.md` with both conditions, and the handoff for every other case (TR-002). That matches "Record it", "Record the reassessment", and the part of `wfctl/agents/commands/plan-review.md` that puts a plan's reassessment in `plan.md` (TR-003). No release holds f18738bf, and the newest is v0.38.0, so no published text needs the correction (TR-007) |
| C6 | walkthrough: read the stored #1346 test plan | ran at 2d02bed1, against f08e409e, the file's newest commit on `origin/specs-trunk`: no row names `_did`, and O18 is `escalated`. The maintainer's decision is in https://github.com/aamarin/wfctl/issues/1346#issuecomment-8223915826 (TR-005) |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. C1 takes both sides of the "yes" or "no" choice.
