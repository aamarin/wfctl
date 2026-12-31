# Test plan: Baseline how WFCTL and PFMS deliver before the coding profile

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 6d4bc9d1857a8bb4d3dbf5e634dffc9808f4e308 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds an evaluation, the script that computed it, regression tests for that script, and a release note, and changes nothing under `wfctl/`. Nothing wfctl ships imports or runs the script.

The plan goes deeper than the claim for the counting errors found on the PR (O8, O9, and O10). Codex found two of them, and the review groups found the rest in the first correction. The maintainer asked for lightweight regression tests on made-up records, later extended to every record type the script reads, and said a comprehensive suite for this script isn't required.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check` on the evaluation file.

This plan was written after the script, not before it. C1 to C4 were committed failing before their fixes. C5 holds behavior the fixes had to keep, so it passed from the start.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The report counts final, out-of-date, and missing measurements, and says how copies were settled | — | exemption claimed | none: a research result, evaluation finding 1 and the private report |
| O2 | AC2 | Two runs over one frozen list give the same numbers | — | exemption claimed | none: checked by hand, by running it twice and comparing checksums |
| O3 | AC3 | Each measure has a definition and a value, or Unknown with a reason | — | exemption claimed | none: a research result, the private report |
| O4 | AC4 | The report answers the PFMS observation from matched deliveries | — | exemption claimed | none: a research result, the private report |
| O5 | AC5, E1 answered (maintainer, agent session on 2026-12-31) | The report ranks at most five recommendations, and the maintainer reviews them | — | exemption claimed | none: a research result. The maintainer accepted all five in a revised order, which the private report records |
| O6 | AC6 | The end date is recorded and precedes any coding profile | — | exemption claimed | none: a research result, evaluation coverage row 6 |
| O7 | AC7 | No PFMS figure or raw measurement is public | — | exemption claimed | none: checked by hand, by reading the staged files and the PR body |
| O8 | AC3, the maintainer's request on 2026-12-31 | The script's own counts leave out work from outside a delivery's enrollment, as wfctl's summary does. Review runs, findings, and commits still count over the whole branch, as they do there | unit | planned | C1, C3, C5 |
| O9 | AC3, the maintainer's request on 2026-12-31 | A commit counts even when `main` was merged right after it | unit | planned | C2 |
| O10 | AC3, security review of the O8 fix | Auto-approve granted before the enrollment, and not turned off, counts as on in it | unit | planned | C4 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_1505_baseline.py::test_work_outside_the_enrollment_is_left_out_of_every_figure | O8 | yes |
| C2 | tests/test_1505_baseline.py::test_a_commit_that_main_was_merged_onto_still_counts | O9 | yes |
| C3 | tests/test_1505_baseline.py::test_a_panel_run_outside_the_enrollment_moves_no_review_time | O8 | yes |
| C4 | tests/test_1505_baseline.py::test_auto_approve_granted_before_the_enrollment_is_still_on_in_it | O10 | yes |
| C5 | tests/test_1505_baseline.py::test_runs_findings_and_commits_count_over_the_whole_branch | O8 | no: it holds behavior the fixes had to keep |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check |
| P2 silence reads as success | no: no step reads the output. The script reports a branch with no logs as Unknown, not zero |
| P3 presence stands in for the condition | no: no code reads the evaluation's findings |
| P4 two components disagree | C1, C2, C3, and C5: the script disagreed with wfctl's summary and with its commit records |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: the script runs by hand |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: only the script reads its configuration, and it runs by hand |
| P11 instructions contradict the code | no: the evaluation isn't an agent instruction |

## Escalations

- E1  AC5 is verified by the maintainer's review of the ranked recommendations, and the maintainer hasn't ruled on them. Decides: maintainer. Held: the PR says "Part of #1505" and doesn't close the issue.

## Assumptions

- The diff touches only the evaluation, its script, the script's test file, and the release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.
- C1 to C5 pass.
- The maintainer answers E1.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

- E1 answered: maintainer: accepted all five recommendations, in a revised order the private report records. Accepting them doesn't authorize the work they describe (agent session on 2026-12-31)

## Implementation

Coverage: none: no coverage tool; decisions read from the diff, since nothing under `wfctl/` changes

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_1505_baseline.py::test_work_outside_the_enrollment_is_left_out_of_every_figure | failed at d227a8c0: `AssertionError: assert {'coordinator opus': 1110} == {'coordinator opus': 10}`; passes at 2ba24351 |
| C2 | tests/test_1505_baseline.py::test_a_commit_that_main_was_merged_onto_still_counts | failed at d227a8c0: `assert 1 == 2`; passes at 2ba24351 |
| C3 | tests/test_1505_baseline.py::test_a_panel_run_outside_the_enrollment_moves_no_review_time | failed at 6d63dccd: `assert (-4.0, 9.0, 1.0) == (1, 1, 4)`; passes at 39bb5cc7 |
| C4 | tests/test_1505_baseline.py::test_auto_approve_granted_before_the_enrollment_is_still_on_in_it | the earlier-grant case failed at 9ed84d9a and passes at 2e31ef03. The case with two events in one second failed at 6d63dccd: `assert True is False`; passes at 39bb5cc7 |
| C5 | tests/test_1505_baseline.py::test_runs_findings_and_commits_count_over_the_whole_branch | passes at 6d63dccd, before the fix, and at 39bb5cc7 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | docs/architecture/scans/1505-baseline.py, a call, prompt, or event with no time | no test: wfctl stores a time on each of these, and `summarize` leaves out one without it in the same way |
| G2 | docs/architecture/scans/1505-baseline.py, a review run with no start time | no test: the script leaves its end time out of the review clock. None of the frozen inputs has one |

The script's numbers were checked by hand. Two runs over one frozen list gave identical files. A separate script, sharing no code with it, recomputed five deliveries from Git and their saved records, and all 11 figures matched for each. A second separate script gave the same counts of repeat review runs.

After the last fix, the script ran twice more over the same frozen inputs and gave identical files. The three published totals didn't change, and the five recomputed deliveries still match.

Taking calls, prompts, events, or review runs out of the enrollment filter, one at a time on a scratch copy at 39bb5cc7, fails C1 or C3 each time.
