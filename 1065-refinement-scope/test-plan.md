# Test plan: A test plan refinement fixes only what its caller asked for

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | b1c25d5ec8f5db2ac619f91b6f55cbc1c169d15d |
| spec.md | 477988c0e3fa515eb3d44487a5421a5c6de3c81e |
| plan.md | ccc6871d7fded433a4c332914a6eb2bce2eeab0f |
| research.md | adddcabf51b61e4022307efb81398b1268fd7171 |
| data-model.md | 3605f16c132b8491fd3b8c4eed3d0a83439b37dc |
| quickstart.md | 006eb4c8fa93f3521eb00921c19cd081d596ea64 |
| contracts/refinement-call.md | 5122915126463a53e4b3888e3377ac9c0cfa26bd |
| issue #1065 | ac23a6248788f30653287c0b6941103a49bf8ec1 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/design/refinement-fixes-named-findings.md | 8fa69b81e067e94b30c333fea875a4d7de072fab |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what an agent does when it runs `/test-planning`, so it is behavioral. Each case marked `yes` under `Fails before` is committed failing before the skill text that makes it pass, and no exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002; design.md R1 | `/test-planning` step 2 says a run sent to fix findings changes the plan only for the findings its caller names by ID, and reads the rest of the report for context only | unit | planned | C1, C17 |
| O2 | FR-003; design.md R3 | `/test-planning` step 2 says a run with no named finding fixes no finding, and still updates the plan for a changed input | unit | planned | C2 |
| O3 | FR-004; design.md R9 | `/test-planning` step 2 says a named fix may change text that another finding also cites, and the other finding isn't targeted | unit | planned | C3 |
| O4 | FR-005; US1 scenarios 1, 2, 4 | Plan review section 4 item 6 passes `/test-planning` the open BLOCKERs that cite `test-plan.md` by their `PR` IDs | unit | planned | C4, C11 |
| O5 | FR-006; US2 scenarios 1, 2 | Design passes step 4 names the open BLOCKERs in `testing-review.md` by `TR` ID at all four points it runs a refinement (line 174, item 2, after a person lifts the stop, and a restarted session), and no longer says "with the findings" | unit | planned | C5, C11, C14 |
| O6 | FR-006; US2 scenario 3 | Design passes step 5 names the open BLOCKERs by `TR` ID in its refinement and in a restarted session's, and no longer says "with the findings" | unit | planned | C6 |
| O7 | FR-007; US3 scenario 1 | Implement passes the open BLOCKERs in `testing-review.md` by `TR` ID when a changed input sends it to `/test-planning` | unit | planned | C7, C14 |
| O8 | FR-008 | The plan contract's `Inputs` section says the open findings reach the plan only as the caller names them | unit | planned | C8 |
| O9 | SC-001, SC-002; US1 scenario 1; issue #1065 "Incremental delivery" | A plan review refinement with one test plan BLOCKER and an open MAJOR and MINOR citing `test-plan.md` fixes the BLOCKER, and the MAJOR and MINOR text in `test-plan.md` is unchanged | walkthrough | planned | C9 |
| O10 | SC-001, SC-002; US2 scenario 1 | A design passes step 4 refinement with one BLOCKER and one MAJOR in `testing-review.md` fixes the BLOCKER, and the MAJOR text in `test-plan.md` is unchanged | walkthrough | planned | C10 |
| O11 | FR-009 | A run with an escalated post-code finding still changes that one obligation and nothing else | unit | planned | C12 |
| O12 | FR-010; spec Clarifications Q1 | `/test-planning` step 2 says a named ID that isn't open in the report is reported, and no other finding is fixed in its place | unit | planned | C13 |
| O13 | FR-011 | Plan review's revise mode passes `/test-planning` the ID of a BLOCKER that cites both plans, and no longer says "with the finding" | unit | planned | C15 |
| O14 | FR-003; US1 scenario 3 | A plan review refinement for a changed input with only a MAJOR and a MINOR open acts on neither: their text in `test-plan.md` is unchanged | walkthrough | planned | C16 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_test_planning_skill.py, step 2 says a refinement fixes only the findings named by ID, finds the report from the ID's prefix, and no longer says "read each open finding in `FEATURE_DIR/plan-review.md`" or "read each open finding in `FEATURE_DIR/testing-review.md`" | O1 | yes |
| C2 | new: tests/test_test_planning_skill.py, step 2 says a run with no named finding fixes none | O2 | yes |
| C3 | new: tests/test_test_planning_skill.py, step 2 says a named fix may change shared text without targeting the other finding | O3 | yes |
| C4 | new: tests/test_plan_review_skill.py, section 4 item 6 passes the BLOCKERs by `PR` ID, and "pass `/test-planning` the open BLOCKERs that cite" is gone | O4 | yes |
| C5 | new: tests/test_testing_review_skill.py, design passes step 4 item 2 and the restarted session's refinement name BLOCKERs by `TR` ID, and "with the findings" is gone from step 4. Owns item 2 and the restart line; C11 owns line 174 and C14 owns the line after a person lifts the stop | O5 | yes |
| C6 | new: tests/test_testing_review_skill.py, design passes step 5's refinement and its restarted session name BLOCKERs by `TR` ID, and "with the findings" is gone from step 5 | O6 | yes |
| C7 | new: tests/test_testing_review_skill.py, implement passes the BLOCKERs by `TR` ID, and "pass it each open BLOCKER" is gone | O7 | yes |
| C8 | new: tests/test_test_planning_skill.py, the contract says findings reach the plan only as the caller names them, and "reach the plan when `/plan-review` or step 4 or step 5" is gone | O8 | yes |
| C9 | walkthrough: fresh agent, installed skills, plan review refinement with PR BLOCKER + MAJOR + MINOR citing `test-plan.md` on separate obligations; hash the MAJOR and MINOR lines before and after | O9 | yes |
| C10 | walkthrough: fresh agent, installed skills, design passes step 4 refinement with TR BLOCKER + MAJOR; hash the MAJOR's lines before and after | O10 | yes |
| C11 | tests/test_testing_review_skill.py::test_a_refinement_for_a_changed_input_carries_the_open_blockers, reused and changed to the new line 174 and plan review wording (plan.md edit 6.1); fails before because its new assertions name the ID | O4, O5 | yes |
| C12 | new: tests/test_test_planning_skill.py, the escalated post-code run still says "change nothing else" | O11 | |
| C13 | new: tests/test_test_planning_skill.py, step 2 says a named ID that isn't open is reported and nothing replaces it | O12 | yes |
| C14 | tests/test_testing_review_skill.py::test_every_refinement_gets_the_open_blockers, reused and changed to the new line 227 and implement wording (plan.md edit 6.2); fails before because its new assertions name the ID | O5, O7 | yes |
| C15 | new: tests/test_plan_review_skill.py, section 3 item 3 passes the finding's ID, and "run `/test-planning` with the finding for" is gone | O13 | yes |
| C16 | walkthrough: fresh agent, installed skills, plan review refinement after a changed `spec.md` with only PR MAJOR + MINOR citing `test-plan.md` and no BLOCKER; hash their lines before and after | O14 | yes |
| C17 | new: tests/test_test_planning_skill.py, the "When to run it" list says step 5 names its BLOCKERs, and "with the testing review's findings" is gone | O1 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C4, C5, C6, C7, C8, C15: each asserts the old sentence is gone, not only that the new one is present |
| P2 silence reads as success | C2, C13, C16: no named finding, or a named ID that isn't open, never means "fix everything"; C16 shows it in a fresh agent. The unmatched-ID branch is checked in the text only, since a walkthrough of it shows only an output line |
| P3 presence stands in for the condition | C9, C10, C16: the walkthrough compares the MAJOR and MINOR text by hash, not by the BLOCKER being marked fixed |
| P4 two components compute the same fact and disagree | C1, C4, C5, C6, C7: the selection rule is written only in the callers, and `/test-planning` follows the named IDs |
| P5 a gate trusts an input the gated actor can change | no: no gate is added or changed |
| P6 a fallback inherits state that belongs to something else | no: no fallback is added |
| P7 a shipped step can't be invoked by the agent told to run it | C9, C10, C16 run the installed skills in a fresh agent |
| P8 second host behaves like the first | no: skill text only, read the same by every host |
| P9 an install leaves state behind | no: no install change |
| P10 a malformed value crashes code | no: no code parses the IDs |
| P11 instructions contradict themselves | C5, C6, C11, C14: design passes currently says "each open BLOCKER" at lines 174 and 227, "with the findings" at lines 208 and 280, and nothing at the two restart lines; these cases pin one wording at all six |

## Escalations

None.

## Assumptions

- Plan review findings carry `PR` IDs and testing review findings carry `TR` IDs, so a caller can name them.
- The walkthroughs in C9, C10, and C16 run in a fresh agent from skills installed with `uv run wfctl install-skills`, so they read the edited text.

## Completion criteria

Every `planned` case passes, each case marked `yes` was seen failing before the skill text changed, and all three walkthroughs show the unrelated findings' text unchanged.

## Assessment

Verdict: gaps

- TR-006 (MINOR) `test-planning/SKILL.md` "When to run it" item 2 still says step 5 runs it "with the testing review's findings", and no edit or case covers it.

Reviewed: test-plan.md (planned part) ef7c32884bc3745787ca35bbadc873e4a87eca7b on 2026-12-09T21:19Z

## Open clarifications

None.

## Implementation

Coverage: none: the change edits Markdown skill and command text and no Python under `wfctl/`; decisions read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_test_planning_skill.py::test_a_refinement_fixes_only_the_findings_named_by_id | failed at 7f75353: `AssertionError: assert 'When a step runs this skill to fix review findings, it names them by ID' in '...'`; passes at f9220c9 |
| C2 | tests/test_test_planning_skill.py::test_a_refinement_with_nothing_named_fixes_nothing | failed at 7f75353: `AssertionError: assert 'When the step names no finding, fix none, ...' in '...'`; passes at f9220c9 |
| C3 | tests/test_test_planning_skill.py::test_a_named_fix_may_change_text_another_finding_cites | failed at 7f75353: `AssertionError: assert 'A fix may change text that an unnamed finding also cites, ...' in '...'`; passes at f9220c9 |
| C4 | tests/test_plan_review_skill.py::test_the_refinement_gets_the_ids_of_the_test_plan_blockers | failed at 7f75353: `AssertionError: assert 'pass /test-planning the IDs of the open BLOCKERs that cite test-plan.md, ...' in '...'`; passes at f9220c9 |
| C5 | tests/test_testing_review_skill.py::test_step_4_names_its_blockers_by_id_at_every_refinement | failed at 7f75353: `AssertionError: assert 'run /test-planning once with the IDs of the open BLOCKERs, then have' in '...'`; passes at f9220c9 |
| C6 | tests/test_testing_review_skill.py::test_step_5_names_its_blockers_by_id | failed at 7f75353: `AssertionError: assert 'run /test-planning once with the IDs of the open BLOCKERs and have the reviewer reassess' in '...'`; passes at f9220c9 |
| C7 | tests/test_testing_review_skill.py::test_implement_names_its_blockers_by_id | failed at 7f75353: `AssertionError: assert 'pass it the ID of each open BLOCKER in testing-review.md, ...' in '...'`; passes at f9220c9 |
| C8 | tests/test_test_planning_skill.py::test_the_contract_says_findings_reach_the_plan_only_when_named | failed at 7f75353: `AssertionError: assert 'The findings they hold reach the plan only when a step that runs this skill names them by ID, ...' in '...'`; passes at f9220c9 |
| C9 | walkthrough: fresh agent, installed skills, scratch spec folder, `/plan-review` named PR-001 with PR-002 MAJOR and PR-003 MINOR open | ran at f9220c9: PR-001 fixed (O3 got C3); the O2 and C1 lines PR-002 and PR-003 cite hashed `dfd72186` before and after, and the agent reported leaving both because they weren't named |
| C10 | walkthrough: fresh agent, installed skills, scratch spec folder on the no-spec route, design passes step 4 named TR-001 with TR-002 MAJOR open | ran at f9220c9: TR-001 fixed (O3 got C3); the O2 line TR-002 cites hashed `da99accc` before and after |
| C11 | tests/test_testing_review_skill.py::test_a_refinement_for_a_changed_input_carries_the_open_blockers | reused, changed for O4 and O5: expected "each open BLOCKER" and "pass `/test-planning` the open BLOCKERs" became the ID wording; failed at 7f75353; passes at f9220c9 |
| C12 | tests/test_test_planning_skill.py::test_the_escalated_post_code_run_keeps_its_one_obligation_scope | can't fail before: shows behavior the change keeps; passes at 7f75353 and f9220c9 |
| C13 | tests/test_test_planning_skill.py::test_a_named_id_that_is_not_open_fixes_nothing_in_its_place | failed at 7f75353: `AssertionError: assert "When a named ID isn't open in the report, ..." in '...'`; passes at f9220c9 |
| C14 | tests/test_testing_review_skill.py::test_every_refinement_gets_the_open_blockers | reused, changed for O5 and O7: expected "each open BLOCKER" became "the ID of each open BLOCKER"; failed at 7f75353; passes at f9220c9 |
| C15 | tests/test_plan_review_skill.py::test_the_revise_mode_passes_the_finding_id_for_the_test_plan_half | failed at 7f75353: `AssertionError: assert "run /test-planning with that finding's ID for the test plan's half" in '...'`; passes at f9220c9 |
| C16 | walkthrough: fresh agent, installed skills, scratch spec folder, `/plan-review` named nothing after `spec.md` gained FR-004, with PR-002 MAJOR and PR-003 MINOR open | ran at f9220c9: the agent added O4 and C3 for FR-004 and updated the `spec.md` row; the O2 and C1 lines hashed `dfd72186` before and after, and the agent reported fixing no finding because none was named |
| C17 | tests/test_test_planning_skill.py::test_the_when_to_run_list_says_step_5_names_its_blockers, for O1 | failed at 7f75353: `AssertionError: assert "with the testing review's findings" not in '...'`; passes at f9220c9; added by T009 for TR-006 |
| C18 | tests/test_testing_review_skill.py::test_the_planner_knows_step_5_hands_it_findings, for O1 and O8 | reused, changed for O1 and O8 (PR-010): its `read-findings` and `contract` phrases became the ID wording; failed at 7f75353; passes at f9220c9 |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
