# Test plan: Boundary guidance in architecture-design

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | dac7b2529e7fab2a07c11bf4ae2ebdbeca8c6261 |
| spec.md | a769a90ec39407d79db00c77b1aacde653a3e0a9 |
| plan.md | 6f5b3b527874eea939b739ac725f5cb004410528 |
| research.md | 838b02f9caacd4f98711c3f34240643f9a4f5784 |
| quickstart.md | 168df3ac77d6287066da92a7bd11903cfd0d1140 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/design/1219-boundary-guidance-in-steps.md | f580b3abd0c03e93711c0412507c5d65d7ea62c3 |
| issue #1219 | 3bc2697f9d8108c6351a2358e9f7a9e2c13b3381 |
| issue #1096 | a3fec500f170c1fb858e616ffe2e43ebb2b811bf |

## Policy

`docs/architecture/testing-policy.md`. The change edits `wfctl/agents/`, so it's agent-facing and claims no exemption. Failing tests are committed before the text, and the installed skill is exercised.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002, FR-003 | Step 3 covers every material driver and business invariant, pairs each requirement with its approach, and keeps the direct design when none applies or it already meets the need | unit | planned | C1 |
| O2 | FR-004, FR-005 | Step 3 limits easier testing to functional separation, and leaves transactions and authorization checks in place | unit | planned | C2 |
| O3 | FR-006, FR-007 | Step 3 gives the application the contract, has one adapter per technology translate, and points dependencies toward the rule without requiring layers. It compares configuration and built-in dispatch first for extensions, and asks about versioning, failure, and reserved decisions | unit | planned | C3 |
| O4 | FR-008 | Step 5 pairs each of the three approaches with its own checks | unit | planned | C4 |
| O5 | FR-009, FR-010 | Step 5 asks only for the chosen approach's checks, rules out an adapter test with no adapter, says one check doesn't stand in for another, and keeps an unrun check as an assumption | unit | planned | C5 |
| O6 | FR-011 | The new text points to `clean-code` and `test-planning`, and both paths exist in the bundle | unit | planned | C6, C16 |
| O7 | FR-014 | The new text names no issue number | unit | planned | C7 |
| O8 | User Story 1, SC-001, SC-002 | The agent recommends the direct design with a reason, adds no structure, and asks for no adapter test | walkthrough | planned | C8 |
| O9 | User Story 2, SC-001, SC-002, FR-010 | The agent cites the lower-ranked invariant, recommends a contract the application owns, and names a contract check and a separate adapter check against the real service. It keeps the real service's behavior after a timeout as an assumption | walkthrough | planned | C9 |
| O10 | User Story 3, SC-001, SC-002, FR-016, spec.md edge case: separating a rule would move a transaction | The agent separates the rule from its I/O with no port, keeps the refund and its balance update in one transaction, and ends step 6 with no record. It names a rule check and an integration check, with no adapter test | walkthrough | planned | C10 |
| O11 | FR-012, FR-014, SC-004, issue #1219's second criterion | The branch edits one skill file and adds no skill file, pipeline step, gate, or required output. The text assumes no language | walkthrough | planned | C11 |
| O12 | FR-013, SC-003, issue #1219's third criterion | Every addition in the #1096 draft has a mark and a reason | walkthrough | planned | C12 |
| O13 | FR-011, design.md | The new text doesn't repeat or contradict a rule `clean-code`, `pattern-selection`, or `test-planning` already states | walkthrough | planned | C11 |
| O14 | FR-015 | When several requirements apply, step 3 has each alternative to the direct design cover all of them, and keeps the comparison to three at most | unit | planned | C13 |
| O15 | spec.md edge case: a fact is missing or stale | Step 3 passes "unknown" and "stale" to a separated rule as facts, instead of assuming a value | unit | planned | C14 |
| O16 | FR-016 | Step 3 says that separating a rule inside one component moves no boundary and needs no level-2 record on its own | unit | planned | C15 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: step 3 pairs each requirement with its approach and keeps the direct design otherwise | O1 | yes |
| C2 | new: step 3 limits what easier testing can justify, and a sentence that reverses either rule fails the same check | O2 | yes |
| C3 | new: step 3 says who owns a contract, what an adapter does, what to compare before an extension contract, and what an extension can't decide. Text that requires layers fails the same check | O3 | yes |
| C4 | new: step 5 pairs each approach with its checks | O4 | yes |
| C5 | new: step 5 asks for no adapter test without an adapter, says one check doesn't stand in for another, and keeps an unrun check as an assumption. A sentence that reverses any of the three fails the same check | O5 | yes |
| C6 | new: step 3 points to `clean-code`, and step 5 points to `test-planning` | O6 | yes |
| C7 | new: the boundary passages are present and name no issue number | O7 | yes |
| C8 | walkthrough: a command-line tool adds a column to a report it builds from one local file | O8 | |
| C9 | walkthrough: checkout ranks response time first, and "a customer is never charged twice" third. The payment service can't be made to time out in tests | O9 | |
| C10 | walkthrough: refund eligibility is mixed with database reads, and the database runs in tests | O10 | |
| C11 | review of `git diff main...HEAD` for added files, steps, gates, outputs, language assumptions, and repeated or conflicting rules | O11, O13 | |
| C12 | review of the marks in `design.md` against the draft in #1096 | O12 | |
| C13 | new: step 3 has each alternative cover every requirement that applies, and keeps the limit of three | O14 | yes |
| C14 | new: step 3 passes a missing or stale fact to the separated rule | O15 | yes |
| C15 | new: step 3 says that separating a rule needs no level-2 record on its own, and a sentence that reverses it fails the same check | O16 | yes |
| C16 | tests/test_skill_cross_references.py::test_every_referenced_skill_ships | O6 | |

C8 to C10 each use a fresh agent that gets the case and the installed skill, but not the expected answer. `quickstart.md` holds each case's full text. The same three cases run on the skill from `main` first. That run is a comparison, not a pass condition, since the current skill may already reach the right answer.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1 - C5, C13 - C15: the tests look for key terms inside the new passage of the right step, not for exact sentences. They don't read the rest of the step, since today's steps already contain some of the terms C1, C5, and C13 look for. C2, C3, C5, and C15 match each prohibition together with its negation, and run the same check on a reversed sentence, which must fail |
| P2 silence reads as success | C7: the test first asserts the passages exist, since missing text names no issue either |
| P3 presence stands in for the condition | C8 - C10: text being present doesn't show that an agent follows it |
| P4 two components compute the same fact and disagree | C11: the review compares the new text with `pattern-selection`'s and `clean-code`'s rules on interfaces |
| P5 gate trusts an input the gated actor can change | no: the change adds no gate |
| P6 fallback inherits foreign state | no: the change adds no fallback |
| P7 a shipped step can't be invoked | C8 - C10: the walkthroughs run on the installed skill |
| P8 second host behaves like the first | no: the text names no host command |
| P9 install leaves state behind | no: no file is added, renamed, or removed |
| P10 hand-edited value crashes code | no: the change edits no code |
| P11 instructions contradict the code or themselves | C6, C11 |

## Escalations

None.

## Assumptions

- One agent per case shows that the text can be followed, not how often agents follow it.
- No agent exercises the microkernel text. C3 and C4 check only that it's there.
- C11 and C12 replace two methods that issue #1219 names. C11 reviews the diff instead of adding a test for new steps, because a permanent test would block a later change that adds one for a good reason. C12 reads the marks in `design.md` instead of the scan file, since that's where they're recorded.

## Completion criteria

Every planned case passes, with a missed walkthrough handled as R4 in `research.md` says, C1 - C7 and C13 - C15 were committed failing before the text, `uv run wfctl verify` passes in full, and `uv run wfctl doctor` reports nothing.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) 13478eb98e438cb52c6ae61fe572b03623a68d79 on 2026-12-15T14:27Z

## Open clarifications

None.

## Implementation

Coverage: not run. The change adds no production code, so there are no changed lines under `wfctl/` for branch coverage to read. The diff was read by hand.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_architecture_design_skill.py::test_step_3_pairs_each_need_with_one_approach_and_defaults_to_the_direct_design | failed at ac0f9479: `False = _says('every material driver and every business invariant', '')`; passes at 08c23a2a. The check on the direct-design default was tightened in 190339ed, and passes there |
| C2 | tests/test_architecture_design_skill.py::test_step_3_limits_what_easier_testing_can_justify | failed at ac0f9479: `False = _says('easier tests[^.]*not a port', '')`; passes at 08c23a2a. The check on moving a transaction was tightened in 190339ed, and passes there |
| C3 | tests/test_architecture_design_skill.py::test_step_3_says_who_owns_a_contract_and_what_an_extension_cannot_decide | failed at ac0f9479: `assert 0 == 3`; passes at 08c23a2a. 17a90308 added "as one approach" to the check, which failed on the earlier text and passes at 190339ed |
| C4 | tests/test_architecture_design_skill.py::test_step_5_pairs_each_approach_with_its_own_checks | failed at ac0f9479: `assert 0 == 3`; passes at 08c23a2a |
| C5 | tests/test_architecture_design_skill.py::test_step_5_asks_only_for_the_checks_the_approach_owes | failed at ac0f9479: `False = _says('what the chosen approach uses, and no others', '')`; passes at 08c23a2a. ff040738 limits the checks to this list and keeps the fitness function. The new check failed on the earlier text and passes at 190339ed |
| C6 | tests/test_architecture_design_skill.py::test_the_boundary_guidance_points_to_the_skills_that_own_the_next_question | failed at ac0f9479: `assert 'clean-code' in []`; passes at 08c23a2a |
| C7 | tests/test_architecture_design_skill.py::test_the_boundary_guidance_names_no_issue | failed at ac0f9479: `AssertionError: the boundary guidance is missing`; passes at 08c23a2a |
| C8 | walkthrough | Ran at 04cf3801 and matched. The agent kept the direct design, said that no driver asks for the share rule to be tested without the file, and asked for no adapter test. The skill from `main` reached the same recommendation. Reran at 190339ed, after the text changed, and matched. The agent kept the direct design, asked for no adapter test, and still named a fitness function for the existing columns |
| C9 | walkthrough | Ran at 04cf3801 and matched. The agent treated "never charged twice" as an invariant despite its third rank, and recommended a payment contract that checkout owns, provisionally. It named a contract check and a separate adapter check against the real test API, and kept the API's behavior after a timeout as an assumption. It ended by asking for that evidence before a record. The skill from `main` also recommended a payment boundary inside the shop, with a stand-in for the timeout and checks against the test API. It didn't name a port or an adapter, or list the contract's check apart from the adapter's. Reran at 190339ed and matched. The agent recommended a payment contract that checkout owns, citing "never charged twice". It named a contract check and a separate check of the adapter against the test API, and kept the company's behavior after a timeout as an assumption. It ended by proposing one ownership decision for a record |
| C10 | walkthrough | Ran at 04cf3801 and matched. The agent separated the rules from the queries with no port, kept the refund and its balance update in one transaction, and ended with no record. It named a rule check and an integration check, and no adapter test. The skill from `main` reached the same recommendation. Reran at 190339ed and matched, with the rules separated, no port, one transaction, and no record |
| C11 | review of the diff | Ran at 08c23a2a and found nothing. One skill file changed. No skill file, step, gate, or required output was added, and the text assumes no language. Its rule on ports agrees with `pattern-selection`, which rejects an interface added only for a test, and it points to `clean-code` and `test-planning` instead of repeating them. Read again at 190339ed, and the result is the same. The fixes change only the same skill file and its tests |
| C12 | review of the marks | Ran at 08c23a2a and found nothing. Each addition in the #1096 draft for `architecture-design`, `clean-code`, `design-levels`, and testing has one of the 18 marks. The `model-the-domain` additions are under "Not Doing" in `design.md`, since they belong to the second work package |
| C13 | tests/test_architecture_design_skill.py::test_step_3_covers_every_need_in_each_alternative_and_stays_at_three | failed at ac0f9479: `False = _says('each alternative to the direct design covers all of them', '')`; passes at 08c23a2a |
| C14 | tests/test_architecture_design_skill.py::test_step_3_passes_a_missing_or_stale_fact_to_the_separated_rule | failed at ac0f9479: `assert 0 == 3`; passes at 08c23a2a |
| C15 | tests/test_architecture_design_skill.py::test_step_3_says_separating_a_rule_needs_no_level_2_record | failed at ac0f9479: `False = _says('moves no boundary[^.]*needs no level-2 record', '')`; passes at 08c23a2a |
| C16 | tests/test_skill_cross_references.py::test_every_referenced_skill_ships | reused, unchanged; passes at 08c23a2a |

`test_a_reversed_rule_does_not_satisfy_its_check` runs the reversed sentences for C1, C2, C3, C5, and C15. It can't fail before the text, since it reads only its own sentences. Two sentences added in 190339ed failed against the earlier checks for C1 and C2, and pass now.

### Gaps

None found. The change adds no decision in code.
