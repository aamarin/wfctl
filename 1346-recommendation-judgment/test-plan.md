# Test plan: Check what would make a recommendation wrong

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | c98d02b52ba27ecce5e813b146537205cae0c1fd |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f |
| docs/architecture/findings-resolved-by-shared-method.md | e6d691f52bf4496fadaa8437ec515453cfdd60d2 |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits `wfctl/agents/`, so it's agent-facing and claims no exemption. It commits its failing tests before the guidance that makes them pass, and the author installs the skills and reads what was installed.

The unit tests show that the shipped text holds each instruction. They can't show that an agent follows it.

## Obligations

"Step 3" is item 3 of "Explain the decision" in the asking guide (`start-session/references/asking-the-user.md`). "The failed-correction section" is "When a correction fails after a reassessment" in the convergence page (`resolving-engineering-findings/references/delivery-convergence.md`).

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1346, AC11 | Step 3 tells the agent, before a consequential recommendation, to identify what would make it wrong and to check the most consequential realistic possibility against the available evidence | unit | planned | C1 |
| O2 | issue #1346, AC11 | Step 3 says the check covers claims from a reviewer, a handoff, or another agent, and whether the option fits the accepted decisions | unit | planned | C1 |
| O3 | issue #1346, AC11 and Scope 3 | Step 3 tells the agent to run a check it's authorized to run before it asks. If the check needs approval, the agent says what stays unknown and asks for the smallest check that would settle it | unit | planned | C1 |
| O4 | issue #1346, Scope 3 | If the evidence can't distinguish the alternatives, step 3 says to say so and to recommend the smallest authorized action that can resolve the uncertainty | unit | planned | C1 |
| O5 | issue #1346, AC8 and AC11; Scope 6 | Step 3 says that saving a review round isn't enough reason on its own to accept a known problem, that no further work can be the recommendation, that a routine choice needs no check, and that the check isn't printed | unit | planned | C1, C2 |
| O6 | shared-communication-standard.md, Decision | The guide and the record still carry the same six required items, and the approved sections are unchanged word for word | unit | reused | C3, C4, C15 |
| O7 | issue #1346, Scope 2 and 3, and its comment 8148560388 | The failed-correction section tells the agent to identify whether the limitation is in the implementation, the design, or the evidence. If the evidence can't establish the conclusion, it says that reading it another way doesn't help, and names the four responses | unit | planned | C5 |
| O8 | issue #1346, comment 8148560388, test 3 | The same section allows a different algorithm on the same evidence when that evidence was sufficient, and asks why the change addresses the demonstrated cause and how it will be verified | unit | planned | C6 |
| O9 | issue #1346, Ownership and constraints | The five stop conditions, the reassessment counts, and the required reviews, security checks, and approvals in that section are unchanged | unit | reused | C7, C8, C9 |
| O10 | issue #1346, AC1 | `decision-map.md` names the rule and the caller for each decision point, and the kind of each failure, from the text before the change | walkthrough | planned | C10 |
| O11 | issue #1346, AC1 | The convergence page links to the asking guide before its first section, by the installed path and by a relative path that opens it, so every section that has the agent recommend something reaches it | unit | planned | C11 |
| O12 | testing-policy.md, Rules | In an installed copy, the new text is present, every path it names opens, and it doesn't contradict the text around it | walkthrough | planned | C12 |
| O13 | issue #1346, Evaluation cases | Each of the five distinctions has a case and a control that changes the right answer, built only from what was known at the decision point, with the expected answers in a separate file. The author reads each one against the old and the new text | walkthrough | planned | C13 |
| O14 | issue #1346, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, and AC11 | Agents under test give the expected answers in the replays, and normal deliveries show the result | walkthrough | escalated | waits on E1 |
| O15 | issue #1346, Ownership and constraints | The branch adds no skill, pipeline step, review group, required record, command, or approval | walkthrough | planned | C14 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: step 3 holds each instruction, one parameter per instruction, read only from that step | O1, O2, O3, O4, O5 | yes |
| C2 | new: step 3 holds each limit that keeps the check proportionate, one parameter per limit, read only from that step | O5 | yes |
| C3 | tests/test_asking_rules.py::test_the_record_and_the_guide_carry_the_same_six_required_items | O6 | |
| C4 | tests/test_asking_rules.py::test_the_prioritization_section_is_the_approved_text_and_comes_first and tests/test_asking_rules.py::test_the_coherence_section_is_the_approved_text_and_nothing_repeats_it | O6 | |
| C5 | new: the failed-correction section names the three places a limitation can lie, says what doesn't help when the evidence is insufficient, and names each of the four responses, one parameter per part | O7 | yes |
| C6 | new: the failed-correction section allows a different algorithm on sufficient evidence, and asks for the cause and the verification | O8 | yes |
| C7 | tests/test_delivery_convergence.py::test_any_one_of_five_conditions_stops_the_agent | O9 | |
| C8 | tests/test_delivery_convergence.py::test_the_section_adds_no_attempt_and_removes_no_check | O9 | |
| C9 | tests/test_delivery_convergence.py::test_the_agent_goes_on_alone_only_for_a_small_checkable_fix | O9 | |
| C10 | walkthrough: read each row of `decision-map.md` against the skills at a6a4f46b, and fail it if the rule or the caller isn't there | O10 | |
| C11 | new: the text before the convergence page's first section links to the asking guide by both paths, and the relative one opens the file | O11 | yes |
| C12 | walkthrough: run `uv run wfctl install-skills --agent claude`, start from `start-session` step 6 and from step 1 of the findings skill, and follow the text to both passages. Read each one beside the steps around it, and fail it if two rules give different answers | O12 | |
| C13 | walkthrough: the author applies the old and the new text to every case in `cases.md` by hand, and records the sentence that settles each one. It fails if no sentence settles a case, or if two disagree. This isn't evidence of agent behavior | O13 | |
| C15 | tests/test_asking_rules.py::test_the_guide_states_the_required_information_before_the_defaults, which checks that the guide holds each of the six required items and that the third approved section is unchanged | O6 | |
| C14 | walkthrough: read `git diff --stat` against `origin/main`, and fail it if a file outside the two pages, their tests, and the release note changed | O15 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C2, C5, and C6 collapse whitespace, so a rewrapped line still matches. Each one reads a single step or section, so the same words elsewhere can't pass |
| P2 silence reads as success | C1 and C5: the helper fails if the step or the section is missing |
| P3 presence stands in for the condition | The unit tests show that the text is present, not that an agent follows it. O14 stays open for that reason |
| P4 two components disagree | C3 and C12: the guide against its record, and the new text against the steps around it |
| P5 gate trusts an input the actor can change | no: the change adds no gate |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | C11 and C12: each path opens from where the agent reads it |
| P8 second host behaves like the first | no: the text names no host or shell |
| P9 install leaves state behind | no: no file is added, moved, or removed |
| P10 hand-edited value crashes | no: no code reads a value |
| P11 instructions contradict the code or themselves | C9, C12, and C13 |

## Escalations

- E1  Replaying the cases with agents is a paid run, and showing the result in
      normal deliveries takes ten requests after the merge. Decides:
      maintainer. Held: the plan claims no improvement in agent behavior, and
      AC2 to AC11 stay open on #1346.

## Assumptions

- The two passages are the only guidance text that changes. The link in the convergence page's opening is part of the second one.
- No other active branch edits either page. This was checked against the open PRs on 2026-12-28.

## Completion criteria

- C1, C2, C5, C6, and C11 fail before the guidance changes and pass after it.
- The reused tests pass with no edit.
- Each walkthrough has run and is recorded.
- The PR body says that no improvement in agent behavior has been demonstrated.

## Assessment

Verdict: gaps

- TR-002 (MAJOR) C13 gives no expected result for the old text, so AC1's "demonstrate the missing behavior" isn't shown.
- TR-004 (MAJOR) C14 reads only file names, so a new hold, required record, or approval written into either page would pass.
- TR-005 (MINOR) O7 and O8 cite a comment that says it authorizes no implementation, and the plan doesn't say where its wording was approved.
- TR-006 (MINOR) The sources O11 and O13 name don't state their outcomes.
- TR-007 (MINOR) O2 leaves out the agent's own claims, which AC11 names.
- TR-008 (MINOR) The plan doesn't say why Scope 1, 4, 5, 7, 8, and 9 and the last clause of Scope 3 have no obligation.
- TR-009 (MINOR) The completion criteria name no checks, such as a full `wfctl verify`.
- TR-010 (MAJOR) C10 doesn't check the older map it now relies on, which predates PR #1393, and can't notice a decision point that neither map lists.
- TR-011 (MINOR) The map's merge row says the guide is reached, but the link it cites names sign-off, round, and template questions only.

Reviewed: test-plan.md (planned part) 21c9155726531fdc51514b122a17993bcb8985e6 on 2026-12-28T12:46Z

## Open clarifications

- E1 answered: maintainer deferred to #1346 (issue #1346, "Changes since filing", 2026-12-28: the replays that haven't run stay open, and the PR can merge before they run)

## Implementation

Coverage: none: the change edits guidance text and no code, so decisions were read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_asking_rules.py::test_a_recommendation_is_checked_before_it_is_made | failed at 637f4b13: `AssertionError: assert "Before you recommend a consequential action, identify what would make your recommendation wrong" in ...`, and the same for nine more of its 11 parameters. The parameter "What you recommend, and why" can't fail before, since the step keeps those words; passes at 0d5c80f2. The code review added two parameters, for a check that needs approval and for a choice no check can settle. Both failed at f9a66eaa and pass at 0d5c80f2. The second review reworded the last one to name whatever is missing. It failed at a3fb316c and passes at 0d5c80f2. O4 doesn't list these two answers, since the planned part was fixed before the reviews |
| C2 | tests/test_asking_rules.py::test_checking_a_recommendation_stays_in_proportion | failed at 637f4b13: `AssertionError` on all three limits, such as `"A routine choice needs none of this"`; passes at 0d5c80f2. The third limit now also asks for the result of a check the agent ran. It failed at f9a66eaa and passes at 0d5c80f2. The second review added two limits, that a check has to be worth its cost and what to do when it isn't, and asked for the result in one sentence. All three failed at a3fb316c and pass at 0d5c80f2. O5 still says the check isn't printed, which now means the checklist and not the result |
| C3 | tests/test_asking_rules.py::test_the_record_and_the_guide_carry_the_same_six_required_items | reused, unchanged; passes at 0d5c80f2 |
| C4 | tests/test_asking_rules.py::test_the_prioritization_section_is_the_approved_text_and_comes_first and tests/test_asking_rules.py::test_the_coherence_section_is_the_approved_text_and_nothing_repeats_it | reused, unchanged; passes at 0d5c80f2 |
| C5 | tests/test_delivery_convergence.py::test_a_failed_correction_asks_what_the_evidence_can_show | failed at 637f4b13: `AssertionError` on all seven parts, such as `"narrowing the claim"`; passes at 0d5c80f2 |
| C6 | tests/test_delivery_convergence.py::test_a_different_algorithm_can_use_the_same_evidence | failed at 637f4b13: `AssertionError: assert "why the change addresses the demonstrated cause, which check you'll run" in ...`; passes at 0d5c80f2 |
| C7 | tests/test_delivery_convergence.py::test_any_one_of_five_conditions_stops_the_agent | reused, unchanged; passes at 0d5c80f2 |
| C8 | tests/test_delivery_convergence.py::test_the_section_adds_no_attempt_and_removes_no_check | reused, unchanged; passes at 0d5c80f2 |
| C9 | tests/test_delivery_convergence.py::test_the_agent_goes_on_alone_only_for_a_small_checkable_fix | reused, unchanged; passes at 0d5c80f2 |
| C10 | walkthrough | ran at 0d5c80f2: read each row of `decision-map.md` against a6a4f46b, and listed the issue's decision points in `offline-check.md` with the map that holds each one. Every point has a row. This covers TR-010 |
| C11 | tests/test_delivery_convergence.py::test_every_recommendation_on_the_convergence_page_reaches_the_guide | failed at 637f4b13: `AssertionError: assert 'Before you recommend or ask for anything on this page, read ...' in ...`; passes at 0d5c80f2 |
| C12 | walkthrough | ran at 0d5c80f2: installed with `uv run wfctl install-skills --agent claude`. The installed copies match the source, both paths open, and `uv run wfctl doctor` reports the skills as current. Read beside the steps around them, neither passage gives a second answer. Limit 4 in step 2 of the findings skill lets review cost count for a finding that isn't material, and step 3 says only that a saved round isn't enough on its own |
| C13 | walkthrough | ran at 0d5c80f2: `offline-check.md` records what the old and the new text give for all 15 situations. The new text settles each one. The old text left three unsettled and seven settled in part. This covers TR-002. It isn't evidence of agent behavior. The code review showed that this walkthrough passed at c6736d88 although two rules disagreed on R1a, so it missed what the case says should fail it. R1b was added then. R1c was added after the second code review |
| C14 | walkthrough | ran at 0d5c80f2: read the file list and the text diff of both pages from the merge base. Only the two pages, their two test files, and the release note changed, and the text adds no hold, record, or approval. This covers TR-004 |
| C15 | tests/test_asking_rules.py::test_the_guide_states_the_required_information_before_the_defaults | reused, unchanged; passes at 0d5c80f2 |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
