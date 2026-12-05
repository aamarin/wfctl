# Test plan: Turning an approved test plan into tests

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 828368842804c2898623931493c138cced6ff6cd |
| design.md | a270b77b83b65f8cc68e4177f0f40397fee19692 |
| plan.md | f9c0b95044909493b638ae8ede051a0c2f96c838 |
| research.md | 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d |
| data-model.md | 37b1863fea3b27dd2e333bb53d121bba4582ff80 |
| quickstart.md | 4a0a097d5f9920170da1ff0063a45f235478043a |
| contracts/implementation-section.md | fc0cae440e1a75bf94cdc3e99ae45752a686938d |
| issue #872 | ad71aedd601b53cc0e5d170bcc5dc81ed913c6de |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf |
| docs/architecture/implementation-evidence-in-test-plan.md | b74a415b6f957fdfd450f98b7aa252009ac2271e |
| docs/architecture/design/872-test-guidance-split-by-reason-to-change.md | fb48d6aa69be406d819eb85acbef7208fba0702a |
## Policy

`docs/architecture/testing-policy.md` applies. The change is under
`wfctl/agents/`, so it claims no exemption. Each skill it changes also gets a
walkthrough after `uv run wfctl install-skills`, since the suite checks only
that skills ship and cross-reference.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; implementation-evidence-in-test-plan, Consequences | The plan contract lists an eleventh section, `Implementation`, last, after `Open clarifications`, and says the planning agent writes only its pending line on a new plan and the implementing agent fills it in | unit | planned | C1 |
| O2 | FR-002, FR-003, FR-007 | The `Implementation` section links each case to its test with the commit it last passed at, names the failing commit and failure line for each case expected to fail before, and lists each uncovered decision in the changed code with how it was handled, saying so when there is none | unit, walkthrough | planned | C2, C9 |
| O3 | FR-009; implementation-evidence-in-test-plan, Decision | The agent never writes `accepted risk` or calls its tests adequate, and an uncovered decision no source states goes to `Escalations` | unit | planned | C3 |
| O4 | FR-010 | `test-planning/references/implementing-the-plan.md` ships, and the implement wrapper and design passes step 4 both point at it | unit | planned | C4 |
| O5 | FR-011 | `clean-code/references/tests.md` covers level selection, assertions from sources, fixtures and test data, real dependencies before doubles, isolation and determinism, run cadence, and coverage as a diagnostic, and names no wfctl plan term | unit | planned | C5 |
| O6 | FR-004 | A "fails before" case counts only when it failed on an assertion about the behavior, and the guidance says to add a stub when the test would fail on a missing name | unit, walkthrough | planned | C6, C9 |
| O7 | FR-005; testing-policy, Rules | The guidance says to commit each failing test before the code that makes it pass, on both routes | unit | planned | C6 |
| O8 | FR-006 | A reused test the change edits is recorded as changed, with the obligation that states the new expectation, or escalated when none does | unit | planned | C2 |
| O9 | FR-008 | The gap analysis sets no percentage and defers the coverage command to the repository | unit | planned | C7 |
| O10 | FR-012, SC-003 | No pipeline step, wfctl check, or skill is added, and no Spec Kit-derived `SKILL.md` is edited | unit | planned | C8 |
| O11 | FR-013, SC-002 | The examples demonstrate a new behavior, a reproduced regression, and a cross-boundary test, with reused tests and gaps of each disposition | unit | planned | C10 |
| O12 | FR-014 | Each source the guidance cites was checked from here, or the source map says it wasn't | walkthrough | planned | C11 |
| O13 | FR-015 | A follow-up issue exists for a wfctl check that reads the recorded failing commits | walkthrough | planned | C12 |
| O14 | spec, Edge Cases | A `/test-planning` rerun keeps the `Implementation` section, as it keeps `Assessment` | unit | planned | C13 |
| O15 | FR-016 | The gap analysis reads the changed lines, prefers branch coverage, and records which kind it used | unit | planned | C7 |
| O16 | FR-017 | A new case for preserved behavior records why it can't fail before, instead of a failing commit | unit | planned | C6 |
| O17 | FR-018 | Rows are written as each test is committed, and the section is complete before the completion record on the spec route and before design passes step 6 on the no-spec route | unit | planned | C14, C15 |
| O18 | FR-003 | The contract, `test-planning/SKILL.md`, and the implement wrapper give `Fails before` the same meaning: expected to fail on the code before the change | unit | planned | C16 |
| O19 | FR-019 | The reference and contract say to re-record failing commits after a history rewrite and where a squash-merged branch's commits are found | unit | planned | C17 |
| O20 | FR-020 | A sub-feature writes only its own cases' rows and stores before the next wave | unit | planned | C17 |
| O21 | FR-021 | Each example's `Implementation` section says it's illustrative and uses placeholder commit ids | unit | planned | C10 |
| O22 | FR-022 | The craft reference describes the run cadence, and no run step is added | unit | planned | C5, C8 |
| O23 | SC-004 | A recorded failing commit on this branch fails with its recorded line when checked out | walkthrough | planned | C18 |
| O24 | plan-review PR-006 | `/plan-review` adds a missing `Assessment` before `Open clarifications`, not after `Implementation` | unit | planned | C19 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_test_planning_skill.py::test_the_contract_lists_the_ten_sections_in_order, changed for O1: the pinned tuple gains `Implementation` last | O1 | yes |
| C2 | new: the contract's `Implementation` section names the case link, the commit a case last passed at, the failing commit and failure line, changed reused tests, and the gap list | O2, O8 | yes |
| C3 | new: the contract and the new reference both say the implementing agent writes no `accepted risk` and no adequacy verdict, and escalates an unstated outcome | O3 | yes |
| C4 | new: the new reference ships, and the implement wrapper and design passes step 4 name it | O4 | yes |
| C5 | new: `clean-code/references/tests.md` names each craft topic in O5, fixtures, test data, and run cadence included, and contains no `test-plan`, `obligation`, or case id vocabulary | O5, O22 | yes |
| C6 | new: the new reference requires a failing test committed before its fix, rejects a failure on a missing name, and lets a case for preserved behavior say why it can't fail | O6, O7, O16 | yes |
| C7 | new: the new reference names no coverage percentage, points to the repository for the command, reads the changed lines, and asks which kind of coverage was used | O9, O15 | yes |
| C8 | walkthrough: `git diff $(git merge-base origin/main HEAD) --name-only` lists no `wfctl/*.py`, no new skill folder, and no `speckit-*/SKILL.md` other than `speckit-brainstorm` | O10 | |
| C9 | walkthrough: this branch's own implement writes its `Implementation` section; the tests were committed against the contract while the reference was a stub, and the gap analysis and the rest follow the installed reference | O2, O6 | |
| C10 | new: the test-planning examples carry an `Implementation` section marked illustrative, with placeholder ids, for the localized bug and the cross-boundary feature, between them naming a reused, a changed, and a regression case and a gap of each disposition | O11, O21 | yes |
| C11 | walkthrough: check each citation in the craft reference and its source map against the source, recorded in the PR body | O12 | |
| C12 | walkthrough: the follow-up issue's number in the PR body | O13 | |
| C13 | new: the test-planning skill's rules say a rerun never writes or removes `Implementation` | O14 | yes |
| C14 | new: the implement wrapper says to finish `Implementation` before `wfctl step complete implement` | O17 | yes |
| C15 | new: the design passes say to finish the gap analysis and `Implementation` before step 6 hands off | O17 | yes |
| C16 | new: the contract, `test-planning/SKILL.md`, and the implement wrapper each define `Fails before` as expected to fail before the change, and none says regression-only | O18 | yes |
| C17 | new: the reference and contract cover a history rewrite, a squash-merged branch's commits, and a sub-feature's own rows | O19, O20 | yes |
| C18 | walkthrough: check out one recorded failing commit on this branch, run its test, and see the recorded line | O23 | |
| C19 | new: `/plan-review` 5.6 places a missing `Assessment` before `Open clarifications` | O24 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4, C6: the tests read the text the agent follows, and a sentence naming the reference without sending the agent there would pass. C9 checks that an agent follows it |
| P2 silence reads as success | C2: an empty gap list has to say the analysis ran, which the reference states |
| P3 presence stands in for the condition | C6: a recorded failure that came from a missing name is the presence of a failure, not the condition |
| P4 two components disagree | C3, C16: the contract and the reference state the same rule about who writes adequacy, and the contract, skill, and wrapper the same meaning of `Fails before` |
| P5 gate trusts an input the actor can change | no: the change adds no gate, and the follow-up check is filed instead |
| P6 fallback inherits another's state | C19: `/plan-review`'s fallback for a missing `Assessment` lands before `Open clarifications`, not after `Implementation` |
| P7 shipped step can't be invoked | C4: both routes point at a reference that ships |
| P8 second host behaves like the first | no: the guidance runs no command of its own |
| P9 install leaves state behind | no: the change adds one file to an existing skill folder, which `install-skills` already copies |
| P10 hand-edited value crashes | no: wfctl's code doesn't parse the plan |
| P11 instructions contradict the code | C9: the installed guidance is followed on this branch |

## Escalations

None.

## Assumptions

- The post-code testing reviewer (#879) reads `Implementation` as designed. Its
  contract is not written yet.

## Completion criteria

- Every case marked as a test passes in `uv run pytest -q`, and C8 holds.
- C9 has run on the installed skill, and its result is in the PR body's Test
  Details.

## Assessment

gaps

- PR-016: Nothing says what a commit after the completion record does to the `Implementation` section, and this branch's own section shows the gap: it names none of the five tests `897a2516` committed failing.
- PR-017: The three rules the CodeRabbit fixes added to the shipped guidance aren't in the spec, the feature's contract, or the test plan, which has no obligation or case for any of them.

Reviewed: plan.md f9c0b95044909493b638ae8ede051a0c2f96c838 on 2026-12-05T13:55Z

## Open clarifications

None.

## Implementation

Coverage: none applies: the branch changes no Python under `wfctl/` (C8), so no coverage tool reports on it. The decisions were read from the diff of the Markdown guidance by hand.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_test_planning_skill.py::test_the_contract_lists_the_eleven_sections_in_order | reused, changed for O1: the pinned tuple gains `Implementation` last; failed at 71b013c6: `assert ('Inputs', …) == ('Inputs', …)`; passes at 44e1403e |
| C2 | tests/test_test_planning_skill.py::test_the_contract_says_what_each_implementation_row_records | failed at 71b013c6: `AssertionError: the contract has no Implementation section`; passes at 44e1403e |
| C3 | tests/test_test_planning_skill.py::test_the_implementing_agent_never_grades_its_own_tests | failed at 71b013c6: `assert 'never writes `accepted risk`' in '# Implementing the test plan'`; passes at 44e1403e |
| C4 | tests/test_test_planning_skill.py::test_the_reference_ships_and_both_routes_point_at_it | failed at 71b013c6: `assert 'references/implementing-the-plan.md' in …`; passes at 44e1403e |
| C5 | tests/test_clean_code_tests_reference.py::test_the_reference_covers_each_craft_topic, ::test_the_reference_uses_no_wfctl_plan_vocabulary, ::test_the_reference_names_no_plan_ids | failed at 71b013c6: `AssertionError: ## Choosing the level`; the vocabulary tests pass before and after, as guards; passes at 44e1403e |
| C6 | tests/test_test_planning_skill.py::test_the_reference_asks_for_a_failure_about_the_behavior | failed at 71b013c6: `assert 'before the code that makes it pass' in '# Implementing the test plan'`; passes at 44e1403e |
| C7 | tests/test_test_planning_skill.py::test_the_reference_analyzes_gaps_without_a_percentage | failed at 71b013c6: `assert 'changed lines' in '# Implementing the test plan'`; passes at 44e1403e |
| C8 | walkthrough: `git diff --name-only` against the merge base | ran at 44e1403e: no `wfctl/*.py`, no new skill folder, no Spec Kit-derived `SKILL.md`. Changed from a test to a walkthrough, since a test reading the branch's diff depends on how much history the checkout has |
| C9 | walkthrough: this branch's own Implementation section | ran at 44e1403e: the tests were written against the contract while the reference was a stub (19ba1e18), then the installed reference was followed for the gap analysis and this section |
| C11 | walkthrough: check each citation | ran at 44e1403e: the four *Software Engineering at Google* chapters and the Gherkin reference were read online; the four books are marked not checked in `clean-code/references/source-map.md` |
| C12 | walkthrough: the follow-up issue's number in the PR body | ran at 44e1403e: filed as #961, which the PR body names |
| C18 | walkthrough: check out a recorded failing commit | ran at 44e1403e: `git switch --detach 71b013c6` and C6's test failed with `assert 'before the code that makes it pass' in '# Implementing the test plan'`, the recorded line |
| C10 | tests/test_test_planning_skill.py::test_an_example_marks_its_evidence_as_illustrative, ::test_the_examples_show_every_kind_of_evidence_between_them | failed at 71b013c6: `AssertionError: localized-bug.md has no Implementation section`; passes at 44e1403e |
| C13 | tests/test_test_planning_skill.py::test_a_rerun_of_test_planning_keeps_the_implementation_section | failed at 71b013c6: `assert 'never writes or removes `Implementation`' in …`; passes at 44e1403e |
| C14, C15 | tests/test_test_planning_skill.py::test_both_routes_finish_the_section_before_they_hand_on | failed at 71b013c6: `assert 'finish the plan's `Implementation` section before running …' in …`; passes at 44e1403e |
| C16 | tests/test_test_planning_skill.py::test_fails_before_means_expected_to_fail_before_the_change | failed at 71b013c6: `assert 'expected to fail on the code before the change' in …`; passes at 44e1403e |
| C17 | tests/test_test_planning_skill.py::test_the_contract_keeps_the_evidence_true_through_a_rewrite_and_a_split | failed at 71b013c6: `AssertionError: the contract has no Implementation section`; passes at 44e1403e |
| C19 | tests/test_test_planning_skill.py::test_plan_review_adds_a_missing_assessment_before_open_clarifications | failed at 71b013c6: `assert 'add it at the end when the heading is missing' not in …`; passes at 44e1403e |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | `implementing-the-plan.md`, the rule to write a case at a higher level when its planned level can't show the behavior | no test: the rule needs judgment about a behavior, so only a walkthrough or the post-code reviewer can check it was followed |
| G2 | `design-passes/SKILL.md`, the new Verification item for the `Implementation` section | no test: a checklist line restating step 5, which C14 and C15's test covers |
| G3 | `clean-code/SKILL.md`, the routing row's new wording for `tests.md` | no test: the link target is checked by the existing cross-reference tests, and the wording is a label |
