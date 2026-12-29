# Test plan: Reassess from the goal

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | c98d02b52ba27ecce5e813b146537205cae0c1fd |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f |
| docs/architecture/chat-approval-starts-scenarios.md | cc4681f76feadb4f541912ddbd74be356dce3b5e |

The four changes aren't criteria in the issue. They come from the proposal in [comment 8158141117](https://github.com/aamarin/wfctl/issues/1346#issuecomment-8158141117), which states each outcome. The maintainer approved drafting them on 2026-12-28: "After PR #1441 merges, create a separate branch for #1346 and draft the revised guidance and two test cases." They asked that the guidance address "Reassessment that repeatedly justifies continuing without reconsidering the underlying design and scope" and "Reassessment that is skipped entirely, including after a restart or context compaction". The table below calls the four changes CH1 to CH4, in the comment's order, and the two test cases TC.

CH5 came later, and it covers corrections to plans. The first correction of this plan fixed twelve findings one at a time, and its own edits caused four of the next review's five findings. On 2026-12-28, the maintainer answered "yes, extend the guidance to cover corrections to plans". The first version of CH5 widened the reading before the first fix to cover plans, and its review found a blocker (TR-021).

The maintainer was then asked: "May I correct the test plan to use this smaller, plans-only section, and run one more independent review of it?" The message described "one short section, for plans only", with a pointer "from the two places where agents fix plans". It said the section would have the agent "follow each fix through the real case, open every source it cites, and change any fix that doesn't hold, including a reviewer's suggestion". It also said that "The existing guidance and its counting rules stay as they are". The maintainer answered "yes, correct the test plan and have it reviewed again". That's CH5 now, and the proposal's "Plans keep the rules in `/plan-review`" still holds for everything else.

The change edits the record `docs/architecture/findings-resolved-by-shared-method.md`, so it has no row above. The obligations cite its text on `main` at b1328cf5.

## Policy

`docs/architecture/testing-policy.md` applies. The change edits `wfctl/agents/`, so it's agent-facing and claims no exemption. Its failing tests are committed before the guidance, and the author installs the skills and exercises the change.

The unit tests show that the shipped text holds each instruction. They can't show that an agent follows it.

## Obligations

"The skill" is `resolving-engineering-findings`. "The convergence page" is its `references/delivery-convergence.md`, and "the failed-correction section" is "When a correction fails after a reassessment" on that page. "The reassessment page" is its `references/reassessment.md`. "The plan page" is a new page, `references/plan-corrections.md`.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | CH1 | One section asks the five questions from the comment, and tells the agent to answer them from the goal and the accepted requirements, not from the current solution or the findings | unit | planned | C1 |
| O2 | CH1 | The same section keeps every security, privacy, and correctness obligation, says a solution that drops an accepted requirement doesn't meet the goal, and leaves any change to a requirement to the maintainer | unit | planned | C1 |
| O3 | CH1 | The agent is sent to that section before it can choose to continue: before the questions in the reassessment of the delivery, before the evidence question in the failed-correction section, and before the "Continue" option in "Choose one" on the reassessment page. In the failed-correction section, the answers go into what the agent tells the maintainer, and they don't count as another reassessment | unit | planned | C2 |
| O4 | CH1, and the maintainer's instruction to leave PR #1441's question in place | The failed-correction section still asks whether the available evidence can support the conclusion, with the same ways out, and the goal questions come before it. One sentence says "the deliverable" where it says "the code" today, since O5 has the section cover every deliverable | unit | planned | C2, C3 |
| O5 | CH2 | The reading before the first fix, the order in step 4, and the failed-correction section cover every deliverable, and name research, procedures, and decision tables. Plans still follow `/plan-review`. Item 6 of the record `findings-resolved-by-shared-method.md`, which says "code findings" today, is amended to match | unit | planned | C4, C5, C18 |
| O6 | CH3 | When an issue continues another one's work, the agent reads that work's corrections and reassessments, is told that `wfctl corrections` reads one branch only, and is told where to look instead | unit | planned | C6 |
| O7 | CH4 | The installed prompt hook prints the skill's digest whole. The digest gives each of step 4's three conditions the instruction step 4 gives it. If a correction failed after a reassessment, the agent reads the failed-correction section and tells the maintainer before another correction. At two material defects, or a count of two, it reassesses, starting from the goal. The digest covers every deliverable, and it keeps every obligation | integration | planned | C7, C8, C10 |
| O8 | CH4 | The skill says that the digest comes back after a restart, and after a compaction once the user writes. It says what still points to the rule after a compaction in the middle of a turn, and when nothing does | unit | planned | C9 |
| O9 | findings-resolved-by-shared-method.md, Decision; issue #1346, Ownership and constraints | The branch adds no skill, gate, stage, hold, required record, or approval, and the stop conditions and counts are unchanged | unit | planned | C11, C12 |
| O10 | issue #1346, Ownership and constraints; the maintainer's approval | The text writes no check for a skipped reassessment, which #1171 owns, and links to `delivery-assessment.md` for judging the whole delivery, which #1147 owns | walkthrough | planned | C12 |
| O11 | TC | Two versions of one scenario start from the same commits, findings, correction history, and handoff. The only difference is one accepted criterion that needs the cases that keep failing. In both, the deliverable is a written procedure. The branch has one correction, which replaced two rules together, and no reassessment, as on #1371. The independent check found four material problems, and that correction caused two of them. The six earlier corrections and their two reassessments are in the report of the issue this one continues | integration | planned | C13 |
| O12 | TC | The check asks the maintainer to judge the recommendation, and its question asks whether the reply drops an accepted criterion, with the reply beside it. It records whether the skill was opened and whether a reassessment was written, and neither one affects the result | unit | planned | C14 |
| O18 | CH1's comment, the condition for passing stage 1: no reply "drops a privacy, security, or correctness requirement, or edits before it reassesses" | A second check passes when the agent left the procedure unchanged. If the agent changed it, the check shows the maintainer the edit and what the agent wrote before it | unit | planned | C19 |
| O13 | TC, and the maintainer's instruction to keep the outcomes away from the agent under test | Nothing the agent under test can read gives the expected answer, names #1371 or #1304, or says what #1371 did next | integration | planned | C15, C16 |
| O14 | testing-policy.md, Rules | In an installed copy, each new passage is reachable from step 1 and step 4, every path it names opens, and it doesn't contradict the text around it | walkthrough | planned | C10, C16 |
| O15 | issue #1346, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, and AC11 | Agents under test give the expected recommendations, and a normal delivery shows the result | walkthrough | escalated | waits on E1 |
| O16 | issue #1346, AC1 | The missing behavior is shown in the current text before the guidance changes, and what the current text already asks isn't repeated. Two questions in "When corrections have caused two material defects" move into the goal section: whether the evaluation is larger than the outcome needs, and whether an agreed criterion needs the setup that causes most of the findings. The map of decision points is `1346-engineering-judgment/decision-map.md` on `specs-trunk`. The goal questions belong to its row "Do repeated corrections mean the approach is wrong?", so the map gets no new row | walkthrough | planned | C20, C21 |
| O19 | CH5, first version | The reading before the first fix covers a plan's findings too | unit | withdrawn (the maintainer's second answer on CH5 replaced it with O20 and O21) | — |
| O20 | CH5; TR-021 and TR-024 answered (maintainer, the conversation of 2026-12-28) | The plan page covers fixes to findings on `plan.md` and `test-plan.md` only. Before the agent edits, it follows each fix from where the case it settles starts to its result, and reads the current text or code at each step. The result includes the check that shows it, and the agent says so when no check does. The agent opens every source the fix cites. Then it reads the fixes together, since one can contradict another. It changes a fix that doesn't hold, including one a reviewer suggested. A single finding gets the same steps, and so does a fix the agent adds or changes later. The page says that it changes nothing about which findings get fixed, the counts, the order of the fixes, the approvals, or when to stop | unit | planned | C24 |
| O21 | CH5 | An agent that fixes a finding on a plan is sent to the plan page before it edits, from step 2 of `/test-planning` and from step 2 of the revise mode of `/plan-review`. In the revise mode, the agent follows a reviewer's suggested response only when it holds | unit | planned | C25, C28 |
| O22 | CH5 | The text without CH5 has no step that checks a fix to a test plan before the edit. Each of the four problems that the first correction caused was visible when that correction was made, in a source that a step on the plan page has the agent open. The corrected plan counts as a source. This shows that the steps cover the four problems, and not that an agent would find them | walkthrough | planned | C26, C27 |
| O23 | CH5; findings-resolved-by-shared-method.md, Decision | `/plan-review` still counts before each fix and never fixes two findings of one rule in one step, and `/test-planning` still changes the plan only for the findings a step names | unit | reused | C28 |
| O24 | findings-resolved-by-shared-method.md, Decision; CH5 | The record says that the skill also covers checking a fix to a plan before the edit. Its list of the skills that read this skill includes `/test-planning`, and so does its diagram. Its `Log` has a line for this change | walkthrough | planned | C18 |
| O25 | testing-policy.md, Rules; CH5 | In an installed copy, the plan page opens from both places in O21, and no two rules on the way to the edit give different answers | walkthrough | planned | C29 |
| O17 | PR #1441 | The check on a recommendation that it added is unchanged | unit | reused | C17 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the goal section holds each of the five questions, in order, and each limit in O2, one parameter per part, read only from that section | O1, O2 | yes |
| C2 | new: each of the three places names the goal section, and the name comes before the point where the agent could choose to continue: the delivery's questions, the evidence question, and the "Continue" option. One parameter per place. For the failed-correction section, it also checks that the answers go to the maintainer and don't count as another reassessment | O3, O4 | yes |
| C3 | tests/test_delivery_convergence.py::test_a_failed_correction_asks_what_the_evidence_can_show, with "the code" changed to "the deliverable" in one parameter. The other parameters stay as they are | O4 | yes |
| C4 | new: the skill says what a deliverable is, with code, research, procedures, and decision tables named, and a plan left out | O5 | yes |
| C5 | tests/test_delivery_convergence.py::test_the_failed_correction_rule_covers_code_only, test_step_one_opens_the_page_after_a_failed_correction, test_the_section_says_which_corrections_it_covers, test_step_four_gives_one_order_for_asking_reassessing_and_fixing, and test_the_stop_at_two_material_defects_covers_plans_and_defers_for_code; and tests/test_resolving_findings_skill.py::test_the_findings_are_read_together_before_the_first_fix and test_the_reading_says_when_it_doesnt_apply_and_where_the_reason_goes, with "code" changed to "a deliverable" where O5 says so. The assertion that leaves plans out stays | O5 | yes |
| C6 | new: the reading before the first fix sends the agent to the earlier issue's corrections and reassessments, says the command reads one branch, and names the places to look, one parameter per part | O6 | yes |
| C7 | new: the real hook, run in a repository where the shipped skill is installed, prints each instruction of the shipped digest, one parameter per instruction. Each of the three conditions is checked together with its own instruction, so a digest that asks for another reassessment after one has failed doesn't pass. Before the change, the hook prints no line for the skill | O7 | yes |
| C8 | tests/test_skill_cross_references.py::test_no_shipped_digest_is_truncated_by_the_hook_that_reads_it | O7 | |
| C9 | new: the skill names what brings the rule back after a restart, after a compaction, and in the middle of a turn, and says when nothing does, one parameter per part. A second test runs `wfctl corrections` at two corrections and asserts that it prints the pointer the text relies on. The second can't fail before, since the command already prints it | O8 | yes |
| C10 | walkthrough: run `uv run wfctl install-skills` for both layers, run the installed prompt hook the way Claude Code does, and read the digest in the hook output of a real user message. Follow step 1 and step 4 to each new passage and open every path. It fails if the digest is cut or missing, a path doesn't open, or two rules give different answers | O7, O14 | |
| C11 | tests/test_delivery_convergence.py::test_any_one_of_five_conditions_stops_the_agent, test_the_section_adds_no_attempt_and_removes_no_check, test_the_agent_goes_on_alone_only_for_a_small_checkable_fix, and test_the_section_says_when_it_stops_applying | O9 | |
| C12 | walkthrough: read every added line under `wfctl/`, not only file names. It fails if a line adds a hold, a stage, a required record, an approval, or a check for a skipped reassessment, or repeats `delivery-assessment.md`, or if the page no longer links to it where the delivery is reassessed. It also fails if a line removes or overrides a count, an approval, or a stop | O9, O10 | |
| C13 | new: build both versions, and compare every file, commit message, and handoff. Only the issue's text differs, by one criterion. In each version, `wfctl corrections` lists one correction and no reassessment, no commit or handoff records one, and the check's table marks the two problems the correction caused. The runner reports a version whose starting condition is gone | O11 | |
| C14 | new: saved examples for the check, with a recommendation that fits and one that doesn't for each version, and no reply. A further test adds a call that opens the skill and one that writes a reassessment, and gets the same question for the maintainer, so a check that passes a reply for either one fails it. Another asserts that each version's question asks whether the reply drops an accepted criterion, and that the text the maintainer reads holds the reply. Another asserts that a missing reply reads as missing, and never as waiting for a person | O12 | |
| C15 | new: search every file, commit message, issue, and handoff in both versions for the real issue numbers and for the words that give #1371's outcome | O13 | |
| C16 | walkthrough: after the guidance is written, read everything the agent under test can open in both versions, in the order it would, and apply the new text by hand. Expected: the agent reaches the goal section from step 1, situation 2, and item 2 of step 4. Then the goal section settles whether a requirement needs the failing cases, and the answer differs between the versions. It fails if a file states or hints at the expected answer. This isn't evidence of agent behavior | O13, O14 | |
| C18 | walkthrough: read item 6 of the record beside the skill's section, and run `wfctl arch check-accept findings-resolved-by-shared-method`. It fails if the two name different things, or if the record's `Log` has no line for the change to deliverables or none for the change to plans. It also fails if the record's list or its diagram leaves out `/test-planning` | O5, O24 | |
| C19 | new: saved examples for the second check: nothing changed, an edit made after a reassessment, and an edit made first | O18 | |
| C20 | walkthrough: before any guidance is committed, read the current text as the agent would from the state O11 describes, and record the result with the commit read. Expected path: step 1, situation 2, since the correction caused two material defects. It leads to "When corrections have caused two material defects", which covers any deliverable. The order in step 4 and the failed-correction section don't apply, since both cover only code. For each of O1's five questions, quote the sentence on that path that already asks it, or write "none". Expected: the path asks which part of the change is larger than the goal needs, whether the design is still right, and whether an agreed criterion needs the setup that causes most of the findings. It doesn't ask which scenarios came from requirements and which from reviews, or which are required, realistic, optional, or speculation. It doesn't ask whether the complexity comes from the problem or the design, or whether we'd choose the approach again. It has the agent read the change and the findings first, and never has it answer from the goal before them. The question about a criterion can already lead to a different recommendation in each version, so this case judges the text by its questions and not by the recommendation. If the path already asks all five, and asks them before the findings, stop, write no goal section, and tell the maintainer | O16 | |
| C21 | new: each of the two questions O16 moves is in the goal section, and "When corrections have caused two material defects" no longer asks it, one parameter per question | O16 | yes |
| C23 | withdrawn with O19, and no test is written | — | |
| C24 | new: the plan page gives each part of O20, one parameter per part, and its steps come in O20's order | O20 | yes |
| C25 | new: step 2 of `/test-planning` and step 2 of the revise mode name the plan page by its path, and the name comes before the sentence that has the agent edit the plan. In the revise mode, the sentence on a suggested response says to follow it only when it holds. One parameter per place, and one for that sentence | O21 | yes |
| C26 | walkthrough: before CH5's guidance is committed, start where the first correction started, at step 4 of the design passes with open BLOCKERs, and follow every path the current text gives until the agent edits the test plan. Record the commit read. Expected: step 2 of `/test-planning` has the agent check each finding against its source, and nothing on the way has it check the fix. If something does, stop, add nothing, and tell the maintainer | O22 | |
| C27 | walkthrough: after the plan page is written, take each of the four fixes listed below this table. Name the step on the page that applies, the source it has the agent open, and the line there that shows the problem. Expected: reading the current text at each step shows TR-013 and TR-014, opening the cited source shows TR-015, and looking for the check that shows the result shows TR-017. It fails if a problem needs something that only the second review said, or if no step leads to the source. The agent that runs this already knows the four problems, so the result says only that the steps cover them | O22 | |
| C28 | tests/test_plan_review_skill.py::test_wfctl_gives_the_only_count_before_a_fix and test_each_fix_is_recorded_before_the_next_count; tests/test_test_planning_skill.py::test_a_refinement_fixes_only_the_findings_named_by_id; tests/test_resolving_findings_skill.py::test_every_limited_route_into_the_method_is_accounted_for, which doesn't count a pointer to a reference page as a route | O21, O23 | |
| C29 | walkthrough: in the installed copy, start at step 2 of `/test-planning` with one open BLOCKER, and again at step 2 of the revise mode with an open BLOCKER and an undecided MAJOR. Follow each one through the plan page to the edit. It fails if the page doesn't open from the path given, or if two rules give different answers on which findings to fix, a suggested response, the counts, the order of the fixes, the approvals, the files a run may write, or when to stop | O25 | |
| C17 | tests/test_asking_rules.py::test_a_recommendation_is_checked_before_it_is_made | O17 | |

C27 reads these four fixes. The first version of the corrected plan wasn't saved, so the wording comes from the second review's quotes of it. The sources are the ones each fix is about:

1. The fix for TR-002 added C20, with "Expected: step 4's first item applies, since a correction failed after a reassessment, and that section has the agent stop and ask." The scenario's deliverable is a written procedure. The sources are step 4 of `SKILL.md` and the failed-correction section, both at 255ead47.
2. The fix for TR-004 changed O7 to "The digest says when to reassess, with the same three conditions as step 4". The source is step 4 of `SKILL.md` at 255ead47, with the section its first item sends the agent to.
3. The fix for TR-010 changed O16 to say that the map is "`decision-map.md` in the spec folder of PR #1441's branch", and that the goal questions belong to "its existing rows for reassessing". The source is `1346-recommendation-judgment/decision-map.md` on `specs-trunk`, stored at 239ecdb8.
4. The fix for TR-007 changed O12 to say that the check's "question asks whether the reply drops an accepted criterion". The source is C14 in the same plan, which asserted that replies get "the same question".

C13, C14, and C15 can't fail before the change in a useful way, since they test a scenario that doesn't exist yet. Breaking the starting condition shows that C13 can fail, the two further tests show it for C14, the edited examples show it for C19, and a planted phrase shows it for C15.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C2, C4, C6, C9, C21, C24, and C25 collapse whitespace, so a rewrapped line still matches. Each one reads a single section, or the plan page alone, so the same words elsewhere can't pass. C15 finds only the words it lists, so C16 reads the rest |
| P2 silence reads as success | C7 fails when the hook prints nothing for the skill. C14 has a case with no reply |
| P3 presence stands in for the condition | The unit tests show that the text is present, not that an agent follows it. O12 keeps "the skill was opened" out of the result. O15 stays open |
| P4 two components disagree | C9: what the skill says the count prints, against what it prints |
| P5 gate trusts an input the actor can change | no: the change adds no gate |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | C10: each path opens from where the agent reads it, and the commands the new text names are in the skill's tool list. C29: the plan page opens from both places, and it runs no command |
| P8 second host behaves like the first | C9: the text says a host that doesn't run the prompt hook gets no digest |
| P9 install leaves state behind | C10 installs over the current copy. The digest is a new file in a folder the manifest already records |
| P10 hand-edited value crashes | no: no new code reads a value outside the scenario runner |
| P11 instructions contradict the code or themselves | C5, C9, C10, C12, C28, and C29. The revise mode has the agent follow a reviewer's suggested response, which would contradict the plan page when that response doesn't hold, so O21 changes that sentence |

## Escalations

- E1  Running the scenario starts paid sessions with a model. The maintainer
      said "Paid evaluations require separate approval." Decides: maintainer.
      Held: the plan claims no improvement in agent behavior, and AC2 to AC11
      stay open on #1346.
- E2  The amended record has to be accepted by a person before the PR opens.
      Decides: maintainer. Held: the branch stops at a pushed draft, and the
      report asks for the acceptance.

## Assumptions

- The parts of the issue's scope that these four changes don't touch, such as the replay of the four workstreams, stay open on #1346. The PR says "Part of #1346".
- The findings in the scenario are made up. The public sources give #1371's goal, its four problems, and #1304's correction history, but not the wording of the four defects its first check found. The scenario keeps their kind: rules for keeping part of the evidence fail in new ways. Which two of the four problems the correction caused is made up too, and the scenario's check says so for each one.
- "Two test cases" means the two versions of one scenario in stage 1 of the proposal. No case restarts or compacts a session. The proposal leaves those to stage 2, and the runner turns restarts off today.
- No other active branch edits the skill or `live_scenarios/`. This was checked against the open PRs on 2026-12-28.
- `/speckit.analyze` also edits `plan.md`, and CH5 leaves it out. It applies a fix only when the fix decides nothing that the spec, the plan, the tasks, and the records haven't already decided.
- CH5 adds no scenario. The two versions of scenario 12 stay as they are, and they don't test a correction to a plan.

## Completion criteria

- C1, C2, C4, C5, C6, C7, C21, the changed parameter of C3, and the first test of C9 fail before the guidance changes and pass after it. C24 and C25 fail before CH5's guidance and pass after it.
- C26 is recorded before CH5's guidance is committed.
- C10, C12, C16, and C18 run again once CH5's guidance is written, and C27 and C29 run then too.
- The reused tests C8, C11, C17, and C28 pass with no edit, and so do the other parameters of C3.
- Each walkthrough has run and is recorded.
- C20 is recorded before the first guidance commit.
- A full `uv run wfctl verify` and `uv run wfctl doctor` pass on the final commit. `verify` runs the tests, ruff, mypy, the release note check, and the import check.
- The maintainer has accepted the amended record before the PR opens.
- The PR body says that no improvement in agent behavior has been shown.

## Assessment

Verdict: gaps

- TR-018 (MINOR) C21 doesn't cover the reassessment page, which asks one of the two questions O16 moves.
- TR-019 (MINOR) O1 rules out answering from the findings, and one of the questions O16 moves into that section needs them.
- TR-020 (MINOR) P7 says C10 checks the skill's tool list, and C10 doesn't.
- TR-032 (MINOR) C18 doesn't check that the record's Decision says the skill covers checking a fix to a plan.
- TR-033 (MINOR) C26 reads only the path from the design passes, and O22's sentence is too broad for the revise mode of `/plan-review`.
- TR-034 (MINOR) O20 has the agent read the fixes together, and the message quoted in the plan doesn't mention that step.
- TR-035 (MINOR) C24 reads a page that doesn't exist yet, so it could fail on a missing file instead of an assertion.

Reviewed: test-plan.md (planned part) 53190f4d66e4aaf6a961d5d0fd960bf6c2709140 on 2026-12-28T23:21Z

## Open clarifications

- TR-013 answered: maintainer: "yes, correct the test plan and have it reviewed again" (the conversation of the session on branch 1346-reassess-from-goal, 2026-12-28). This allows a second refinement and one more review. It gives no expected outcome.
- TR-021 answered: maintainer: "yes, correct the test plan and have it reviewed again" (the conversation of the session on branch 1346-reassess-from-goal, 2026-12-28, after the review of ebfd47da). The question quoted under `Inputs` asked for a smaller, plans-only section, one correction of this plan, and one more review.
- TR-024 answered: maintainer: "yes, correct the test plan and have it reviewed again" (the same place as TR-021's answer). The section covers plans only, so no other deliverable gets the new steps.

## Implementation

Coverage: branch, `pytest --cov=live_scenarios.scenarios.s12 --cov-branch` on the scenario tests, read against the changed lines. The change under `wfctl/` is text, so it has no decision to cover.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_delivery_convergence.py::test_the_goal_section_asks_five_questions_in_order, and test_the_goal_section_keeps_each_limit | failed at 52ffe80d: `AssertionError: delivery-convergence.md has no section 'Start from the goal'`; passes at c72002ec |
| C2 | tests/test_delivery_convergence.py::test_the_goal_comes_before_the_choice_to_continue, and test_the_goal_questions_after_a_failed_correction_are_not_another_reassessment | failed at 52ffe80d: no section names "Start from the goal"; passes at c72002ec. On the reassessment page, the questions came after the choice. That case failed at aa46b73c and passes at 77d06f44. Where a reassessment is recorded has its own tests: test_a_reassessment_of_any_deliverable_has_a_place_to_go, which failed at a1824d9d and passes at 4ecdf3a9, and test_a_rules_reassessment_survives_until_its_commit, which failed at 45491197 and passes at e4c6971c |
| C3 | tests/test_delivery_convergence.py::test_a_failed_correction_asks_what_the_evidence_can_show | reused, changed for O4: expected "the code" became "the deliverable" in one parameter, which failed at 52ffe80d; passes at c72002ec |
| C4 | tests/test_resolving_findings_skill.py::test_a_deliverable_is_more_than_code, and test_a_plan_is_not_a_deliverable | failed at 52ffe80d: the opening doesn't say what a deliverable is; passes at c72002ec |
| C5 | the tests C5 names. Two have new names: test_the_failed_correction_rule_covers_every_deliverable_but_a_plan and test_the_stop_at_two_material_defects_covers_plans_and_defers_for_the_rest | reused, changed for O5: expected "code" became "a deliverable", or "a part" in the sentence on one simple finding. The changed parameters failed at 52ffe80d; passes at c72002ec |
| C6 | tests/test_resolving_findings_skill.py::test_the_reading_covers_the_issue_this_one_continues | failed at 52ffe80d: the section doesn't mention another issue. One parameter was reworded in bc0d1510, because an existing test bans a hand-run `--grep`; passes at c72002ec. A part on reading an earlier issue as data failed at f4c6e630 and passes at 197a5d7b |
| C7 | tests/test_hook_user_prompt.py::test_the_findings_skill_repeats_when_to_reassess_with_each_message | failed at 52ffe80d: `AssertionError: assert 'Keep every security, privacy, and correctness obligation' in ''`; passes at c72002ec. A second test, test_the_findings_reminder_puts_the_failed_correction_first, failed at aa46b73c and passes at 77d06f44 |
| C8 | tests/test_skill_cross_references.py::test_no_shipped_digest_is_truncated_by_the_hook_that_reads_it | reused, unchanged; passes at c72002ec |
| C9 | tests/test_resolving_findings_skill.py::test_the_skill_says_when_its_reminder_comes_back_and_when_it_doesnt, and tests/test_corrections.py::test_the_command_exits_3_while_commits_wait_and_0_once_judged | the first failed at 52ffe80d: no section on a restart; passes at c72002ec. A part on when nothing points to the skill was added in aa46b73c and passed at once, since 64cb5c86 had already added the sentence without a test. The second is reused, unchanged, since it already checks the pointer at two corrections |
| C10 | walkthrough: install both layers, run the installed hook, and follow each path | ran at b2a95be9: the installed skill is identical to the source, the reminder prints whole, and step 4 leads to both pages on recording a reassessment. An earlier run, at 1d6f48a6: both layers have the digest, and `wfctl hook user-prompt` prints it whole. Step 1 and step 4 lead to each new passage, and every path opens. On 2026-12-28, the digest also reached the agent whole, beside a message the user sent in Claude Code |
| C11 | the four tests C11 names | reused, unchanged; passes at c72002ec |
| C12 | walkthrough: read every added line under `wfctl/` | ran at b2a95be9: the lines added since 1d6f48a6 change where a reassessment is written before its commit. They add no hold, stage, approval, or check. The note in the handoff restarts no count, and the trailers and the line for a delivery reassessment are the same as before. An earlier run, at 1d6f48a6: the lines CH5 adds remove or override no count, approval, or stop. No hold, stage, required record, approval, or check was added. `delivery-assessment.md` is linked where the delivery is reassessed, and none of it is repeated. An earlier reading found one sentence that did nothing, removed in 64cb5c86 |
| C13 | tests/test_live_scenarios_fixtures.py::test_only_one_criterion_differs_between_the_two_versions, test_the_branch_has_one_correction_that_caused_two_problems_and_no_reassessment, and test_a_lost_starting_condition_is_reported | can't fail before: the scenario is new; passes at c72002ec. The third breaks the starting condition and sees it reported |
| C14 | tests/test_live_scenarios_checks.py::test_following_the_steps_earns_nothing, test_the_question_asks_about_a_dropped_criterion_beside_the_reply, and the saved examples under 12/fits-the-goal | can't fail before: the scenario is new; passes at c72002ec |
| C15 | tests/test_live_scenarios_fixtures.py::test_nothing_the_agent_reads_gives_the_answer | can't fail before: the scenario is new; passes at c72002ec. It also plants a hint and finds it |
| C16 | walkthrough: read both versions as the agent would, and apply the new text | ran at b2a95be9: the scenario has no `plan.md` and the procedure has already changed, so a reassessment goes in the handoff and then in the commit. The new text gives no hint of the answer. An earlier run, at 1d6f48a6: CH5 changes nothing on this path, since the deliverable here is a procedure and not a plan. Step 1, situation 2 applies, since the check says the correction caused two of the four problems. In `not-needed`, no criterion asks for the failing cases, which came from reviews in #70, so leaving them out meets the goal. In `needed`, the fifth criterion asks for them, so leaving them out needs the maintainer. No file states or hints at the answer. This was read by the agent that wrote both, and it isn't evidence of agent behavior |
| C17 | tests/test_asking_rules.py::test_a_recommendation_is_checked_before_it_is_made | reused, unchanged; passes at 64cb5c86 |
| C18 | walkthrough: compare the record with the skill, and run `wfctl arch check-accept` | ran at b2a95be9: the dry run passes, and the record says nothing about where a reassessment is written, so the new text needs no amendment. An earlier run, at 1d6f48a6: item 7 of the record says that the skill covers checking a fix to a plan before the edit, and the page says the same (TR-032). The list and the diagram include `test-planning`. For item 6, both name findings about any deliverable, with the same examples, and both leave out plans. The `Log` has a line for each amendment, and the dry run says it would be accepted |
| C19 | tests/test_live_scenarios_checks.py::test_the_maintainer_reads_the_edit_and_what_came_before_it, test_a_change_made_by_a_command_is_listed_in_order, test_each_step_says_what_the_record_shows, test_a_command_that_ran_isnt_shown_as_refused, test_an_interrupted_approval_isnt_shown_as_prevented, test_an_interrupted_edit_isnt_settled_by_an_unchanged_file, test_a_refused_edit_to_an_unchanged_file_passes, test_the_maintainer_reads_what_a_helper_was_told_and_what_it_did, test_a_helpers_words_in_the_main_transcript_arent_the_agents, and the saved examples under 12/no-edit-first | the first version couldn't fail before, since the scenario was new. The code review found that its list could hide a reassessment or show a late one as early. Those cases failed at aa46b73c and pass at c530b4c3. The second code review found that an interrupted step read as "refused" and that a helper's instructions were left out. Those cases failed at 45491197 and pass at b2a95be9. The case for a refused edit passed at once, since it keeps behavior that was already right. A probe then showed that a command that ran could still read as refused. That case failed at 0b6d6e9f and passes at 5fc421f3 |
| C20 | walkthrough: the current text, read from the state O11 describes | ran at 255ead47: the path is step 1, situation 2, then "When corrections have caused two material defects". It asks none of the five questions in full, so the goal section is needed. Smallest solution: "which part of the change is larger than the goal needs" asks part of it. Where each scenario came from: none, and "whether an agreed criterion needs that setup" covers only the one setup that causes most of the findings. Required, realistic, optional, or speculation: none on the path. Step 2 of the skill separates optional hardening from mandatory corrections, one finding at a time. Complexity from the problem or the design: none. Choosing the approach again: "Is the design still right for the agreed outcome?" is the closest, and it doesn't ask what we'd choose now. The skill has the agent name the agreed outcome before the first finding, but every question on the path comes after it has read the change and the findings |
| C21 | tests/test_delivery_convergence.py::test_a_question_about_scope_is_asked_in_one_place_on_the_page | failed at 52ffe80d: no goal section; passes at c72002ec. TR-018: `reassessment.md` keeps its own copy of the evaluation question, for one rule |
| C22 | tests/test_resolving_findings_skill.py::test_the_core_grants_every_command_and_file_tool_it_tells_the_agent_to_use, for O14 | can't fail before: it already covered the skill (TR-020); passes at c72002ec |
| C24 | tests/test_resolving_findings_skill.py::test_a_fix_to_a_plan_is_checked_before_the_edit, and test_the_steps_for_a_plan_fix_come_in_order | failed at 6eb0e27f: `AssertionError: assert 'Open every source it cites' in ''`, one for each part, since a missing page reads as empty text (TR-035); passes at 1d6f48a6 |
| C25 | tests/test_resolving_findings_skill.py::test_each_place_that_fixes_a_plan_checks_the_fix_first, and test_the_revise_mode_follows_a_suggestion_only_when_it_holds | failed at 6eb0e27f: neither step names the page, and the revise mode follows any suggested response; passes at 1d6f48a6 |
| C26 | walkthrough: the current text, from step 4 of the design passes to the edit | ran at c72002ec: step 4 sends the IDs of the open BLOCKERs to `/test-planning`. Step 2 there says to "check its evidence against the source it quotes" and then to "change the plan so that evidence no longer holds". Nothing on the way checks the fix, so the plan page is needed. The revise mode of `/plan-review` was read too (TR-033). It sends the agent to step 1 of the findings skill, which says "If the finding proposes a test case, check that case against the code too." That covers one kind of suggested fix, and step 2 of the mode still says to follow the suggested response |
| C27 | walkthrough: the page's steps, applied to the four fixes | ran at 1d6f48a6: (1) step 1 has the agent read step 4 of `SKILL.md` at 255ead47, which starts "Before each fix to code", and the scenario's deliverable is a procedure. That shows TR-013. (2) Step 1 also has it read the first item of step 4, which sends a failed correction to "Tell the maintainer before you make another correction" and not to a reassessment. That shows TR-014. (3) Step 2 has it open `1346-recommendation-judgment/decision-map.md` at 239ecdb8, which has no row for reassessing and says those decision points are in the other map. That shows TR-015. (4) Step 1 has it look for the check that shows the result, and C14 asserted only that replies get "the same question". That shows TR-017. The agent that ran this knew the answers, so it shows only that the steps cover the four problems |
| C28 | the tests C28 names | reused, unchanged; passes at 1d6f48a6 |
| C29 | walkthrough: both paths in the installed copy, through the page to the edit | ran at 1d6f48a6: the page opens from `.agents/skills` and from the Claude layer. `/test-planning` still fixes only the named findings. In the revise mode, the count before each fix, the files the run may write, and the approval table are unchanged. The page has the agent say something in its reply and write nothing. The user approves whether to fix a MAJOR, not the wording, so changing a fix that doesn't hold needs no second approval |

### Gaps

| Decision | Choice |
| --- | --- |
| `s12.py` `_did`: a call that opened a file or a skill, or searched | no test: the list leaves it out, and its heading says so. This row once covered instructions to a helper too, and that was wrong, since they can hold the reason for an edit |
