# Test plan: Keep outstanding work listed when a plan cell can't show it's finished

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 73faba239d26f990e4d4faa993de3dfe6205d213 |
| issue #1331 | 756c8b234960b7bad5c5a328e0a6c80ad4388236 |
| issue #1327 | c31b3572756d56fd49e428361953a83b62529c1a |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/plan-covers-agreed-criteria.md | f2b9345d91c6a9ed260115682db377eb21f6b391 |
| docs/architecture/walkthrough-evidence-goes-stale.md | 22afff2259bca34957972dfc7a2d10be7f3fd23f |
| wfctl/agents/skills/test-planning/references/plan-contract.md | 798ae8c51ce18cff3510f6c8d3cabff9d295c260 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each case marked `yes` under `Fails before` is committed failing before the
code that makes it pass. No exemption is claimed.

The maintainer put #1329, #1331, and #1327 in one PR on 2026-12-20 (#1278
comment 7880548020). `agreed-scope.md` holds #1329, the branch's issue, and
the plan reads the other two as `issue #1331` and `issue #1327`.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | agreed-scope.md, AC1 | `planned pending`, `reused pending`, and `exemption claimed pending` are reported as covering nothing, and the criterion they name is reported as having no obligation | unit | planned | C1 |
| O2 | plan-covers-agreed-criteria.md, Decision 1; plan-contract.md | `planned` with a case, `reused`, `exemption claimed`, a bolded `planned`, and a complete `accepted risk (<person>, <where>)` still cover their criterion | unit | reused | C2, C3, C15 |
| O3 | issue #1331, Acceptance criteria | A walkthrough case that shows `O1, O2`, where O1 is `accepted risk (<person>, <where>)` and O2 has no row in `Obligations`, stays listed as not run | unit | planned | C4 |
| O4 | walkthrough-evidence-goes-stale.md, Decision; plan-contract.md | An unrun walkthrough drops off when every obligation it shows is a complete `accepted risk` or `withdrawn`, including when it shows more than one | unit | planned | C5, C6 |
| O5 | issue #1327, Acceptance criteria | `O1–O3` with an en dash in `Shows` reads as O1, O2, and O3, so an open O2 keeps the walkthrough listed | unit | planned | C7 |
| O6 | issue #1327, Context 2 | A hyphen range in `Shows` still reads in full, written `O1-O3` or `O1 - O3` | unit | planned | C8 |
| O7 | issue #1327, Acceptance criteria; plan-contract.md ("Neither check accepts either one written another way") | The coverage check reports a `withdrawn` disposition not written as `withdrawn (<reason>)`, such as `withdrawn`, `withdrawn ()`, or `withdrawn pending`, rather than reading it as a withdrawal, including when it names a criterion the scope no longer has | unit | planned | C9, C16 |
| O8 | issue #1327, Acceptance criteria | A complete `withdrawn (x).` prints its reason once, as `withdrawn (x)` | unit | planned | C10 |
| O9 | plan-contract.md; plan-covers-agreed-criteria.md | A complete `withdrawn (<reason>)`, bolded or capitalized, is still named with its reason, covers nothing, and may name a removed criterion | unit | reused | C11, C12, C13, C14 |
| O10 | testing-policy.md, Rules | Each test reproducing a defect fails before its fix | unit | planned | C1, C4, C7, C9, C10, C16 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_coverage.py, `planned pending`, `reused pending`, and `exemption claimed pending`, each with a case listed, are reported as covering nothing | O1, O10 | yes |
| C2 | tests/test_coverage.py::test_every_disposition_the_contract_lists_covers | O2 | |
| C3 | tests/test_coverage.py::test_a_fully_covered_plan_prints_one_count_line | O2 | |
| C4 | new: tests/test_walkthrough.py, a walkthrough showing `O1, O2`, with O1 an accepted risk and no O2 row, stays listed; the same with O2's row under a mistyped ID | O3, O10 | yes |
| C5 | tests/test_walkthrough.py::test_a_person_closing_the_obligation_closes_the_walkthrough | O4 | |
| C6 | new: tests/test_walkthrough.py, a walkthrough showing `O1, O2`, one a complete accepted risk and one a complete withdrawal, drops off | O4 | |
| C7 | new: tests/test_walkthrough.py, `O1–O3` with O2 planned keeps the walkthrough listed | O5, O10 | yes |
| C8 | new: tests/test_walkthrough.py, `O1-O3` and `O1 - O3` with O2 planned keep the walkthrough listed | O6 | |
| C9 | new: tests/test_coverage.py, `withdrawn`, `withdrawn ()`, and `withdrawn pending` naming AC1 are reported as covering nothing | O7, O10 | yes |
| C10 | new: tests/test_coverage.py, `withdrawn (merged into O2).` prints `withdrawn (merged into O2)` | O8, O10 | yes |
| C11 | tests/test_coverage.py::test_a_withdrawn_obligation_covers_nothing_and_is_named_with_its_reason | O9 | |
| C12 | tests/test_coverage.py::test_a_bolded_withdrawn_gives_its_reason_without_the_word | O9 | |
| C13 | tests/test_coverage.py::test_a_capitalized_disposition_covers_nothing | O9 | |
| C14 | tests/test_coverage.py::test_a_withdrawn_obligation_may_name_a_criterion_that_was_removed | O9 | |
| C15 | tests/test_coverage.py::test_a_complete_accepted_risk_covers_its_criterion | O2 | |
| C16 | new: tests/test_coverage.py, a bare `withdrawn` naming AC9, which the scope doesn't have, is reported as naming AC9 | O7, O10 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C7, C9, and C16 for forms read too loosely; C2, C8, C10, C12, and C13 for valid forms that must keep matching |
| P2 silence reads as success | C4: a missing obligation row read as nothing left to close |
| P3 presence stands in for the condition | C1: a cell starting with the right word stood in for the disposition |
| P4 two components disagree | C9 beside tests/test_walkthrough.py::test_an_incomplete_closing_disposition_keeps_the_walkthrough_listed: both checks read `withdrawn` through the `closes` function once the fix lands |
| P5 gate trusts an input the actor can change | no: the plan is the agent's file before and after, and the change only narrows what reads as finished |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step, command, or skill text changes |
| P8 second host behaves like the first | no: Python string handling only, with no shell or host involved |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C9: `withdrawn ()` and a bare `withdrawn` are malformed values that must be reported, not crash |
| P11 instructions contradict the code | no: the fix brings the code in line with `plan-contract.md`, which doesn't change |

## Escalations

None.

## Assumptions

- An em dash range (`O1—O3`) reads the same as an en dash. No source names
  it, so no case asserts it.
- No source states the walkthrough's `unverified` and `next` lines for an
  obligation with no row, so C4 asserts only that the case stays listed.
- `wfctl pre-open` reads the same results through `coverage_problems` and
  `stale_walkthroughs`, so tests/test_pre_open.py keeps covering the wiring
  and needs no new case.

## Completion criteria

- C1, C4, C7, C9, C10, and C16 fail on the code before the fix, are committed
  failing, and pass after it.
- C6 and C8 pass, and C2, C3, C5, and C11 - C15 still pass.
- `uv run pytest -q tests/test_coverage.py tests/test_walkthrough.py tests/test_pre_open.py`
  and a full `uv run wfctl verify` are green.

## Assessment

Verdict: gaps

- TR-002 (MAJOR) P4 doesn't check that the walkthrough check reads `withdrawn (x).` as complete, the way C10 does.
- TR-003 (MINOR) C4 doesn't cover a `Shows` cell naming only obligations with no row.
- TR-004 (MINOR) C8's `O1 - O3` half duplicates an existing walkthrough test.
- TR-005 (MINOR) C9 should assert the problem line, since AC1 is uncovered before and after the fix.
- TR-006 (MINOR) Policy says the change alters behavior, and exceptions/spec.md says no behavior change.

Reviewed: test-plan.md (planned part) 7397f3c34774cacb7540131bc4cad5136ee91079 on 2026-12-20T04:47Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl.evidence --cov-branch --cov-report=term-missing tests/test_coverage.py tests/test_walkthrough.py`, read against `git diff -U0 origin/main -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_coverage.py::test_a_covering_word_followed_by_more_words_covers_nothing | failed at f289f9ee: `AssertionError: assert '✓ acceptance...the test plan' == '✗ acceptance...overs nothing'` for each of the three words; passes at 8b8220f2 |
| C2 | tests/test_coverage.py::test_every_disposition_the_contract_lists_covers | reused, unchanged; passes at 8b8220f2 |
| C3 | tests/test_coverage.py::test_a_fully_covered_plan_prints_one_count_line | reused, unchanged; passes at 8b8220f2 |
| C4 | tests/test_walkthrough.py::test_an_obligation_with_no_row_keeps_the_walkthrough_listed | failed at f289f9ee: `AssertionError: assert [] == ['C4 walkthrough not run']` for `no-row` and `mistyped-id`; passes at 8b8220f2 |
| C5 | tests/test_walkthrough.py::test_a_person_closing_the_obligation_closes_the_walkthrough | reused, unchanged; passes at 8b8220f2 |
| C6 | tests/test_walkthrough.py::test_a_walkthrough_closes_when_every_obligation_it_shows_closes | can't fail before: shows behavior the change keeps. A second parameter, `withdrawn (merged into O1).`, shows the walkthrough check reads a full stop after the reason as C10 does (TR-002); passes at f289f9ee and 8b8220f2 |
| C7 | tests/test_walkthrough.py::test_an_obligation_range_reads_as_every_obligation_in_it[en-dash] | failed at f289f9ee: `AssertionError: assert [] == ['C4 walkthrough not run']`; passes at 8b8220f2. An `em-dash` parameter added at cb730403 for code review finding c1/2 pins the em dash the plan left as an assumption; it came after its code, so it can't fail before; passes at cb730403 |
| C8 | tests/test_walkthrough.py::test_an_obligation_range_reads_as_every_obligation_in_it[hyphen] | can't fail before: shows behavior the change keeps. The `O1 - O3` form is tests/test_walkthrough.py::test_an_obligation_range_in_shows_keeps_an_open_obligation_open, reused, unchanged (TR-004); passes at 8b8220f2 |
| C9 | tests/test_coverage.py::test_an_incomplete_withdrawn_is_reported_rather_than_read_as_a_withdrawal | failed at f289f9ee: `AssertionError: assert False` on the `O7 has the disposition` line for each of the three forms; it asserts the problem line, not only the uncovered count (TR-005); passes at 8b8220f2 |
| C10 | tests/test_coverage.py::test_a_withdrawn_reason_ending_in_a_full_stop_prints_once | failed at f289f9ee: `AssertionError` with the line ending `withdrawn (merged into O2).)`; passes at 8b8220f2 |
| C11 | tests/test_coverage.py::test_a_withdrawn_obligation_covers_nothing_and_is_named_with_its_reason | reused, unchanged; passes at 8b8220f2 |
| C12 | tests/test_coverage.py::test_a_bolded_withdrawn_gives_its_reason_without_the_word | reused, unchanged; passes at 8b8220f2 |
| C13 | tests/test_coverage.py::test_a_capitalized_disposition_covers_nothing | reused, unchanged; passes at 8b8220f2 |
| C14 | tests/test_coverage.py::test_a_withdrawn_obligation_may_name_a_criterion_that_was_removed | reused, unchanged; passes at 8b8220f2 |
| C15 | tests/test_coverage.py::test_a_complete_accepted_risk_covers_its_criterion | reused, unchanged; passes at 8b8220f2 |
| C16 | tests/test_coverage.py::test_an_incomplete_withdrawn_naming_a_removed_criterion_is_reported | failed at f289f9ee: `AssertionError: assert '✓ acceptance...the test plan' == '✗ acceptance...as 6 criteria'`; passes at 8b8220f2 |
| C18 | tests/test_walkthrough.py::test_a_walkthrough_showing_only_obligations_with_no_row_stays_listed, for O3 | can't fail before: the old code already kept a case with no found obligation listed, and this guards the empty-list path the new check adds (TR-003); passes at f289f9ee and 8b8220f2 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/evidence/_coverage.py, `_reason`, the `else plain` side when `_REASON` doesn't match | no test: unreachable, since `_reason` runs only after `closes` matched the whole `withdrawn (<reason>)` form, which `_REASON` also matches; the fallback is there for the type checker |
