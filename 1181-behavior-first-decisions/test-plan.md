# Test plan: Agents ask about behavior, not implementation

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5a23c206448ffe10b36dd6081f813a10f578abfb |
| spec.md | db41fb854562038aed0d04eb7a221743eb0db3e2 |
| plan.md | 6dc018690e4434cb0f8629fa2a9f9a0e4e6485eb |
| research.md | af5ddf02daa8cd2f32958717e9a6700db5e29810 |
| quickstart.md | c1e8a684857bc2f0ffba9c52a71dfcf6507f849e |
| contracts/asking-rules.md | c3cfb3378a182ab1453ff9270418fba119e3b48c |
| issue #1181 | d8356bc07beba8f12d50f13178f643d295a61da5 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/questions-asked-by-shared-method.md | 74349b2200b6f97e8c278e9f73990ae678cad2a8 |
| docs/architecture/design/1181-asking-rules-reference-file.md | 1b77355e80fbefa5492b3b2150f33caa0ab3ffbe |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 |
| docs/architecture/agent-signs-off-at-round-cap.md | 82a27325de11a8d81fc1afc9402a756260d26a89 |
| docs/architecture/autonomous-run-stop-condition.md | c3e26b2b1e8113f4f515145d37555af833477ce1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits files under
`wfctl/agents/`, so it claims no exemption. Each new test is committed failing
before the skill text, and the author runs `uv run wfctl install-skills` and
exercises the changed skills.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-013 | `start-session` step 8 tells the agent to read the asking rules before it asks, and the file exists at that path | unit | planned | C1 |
| O2 | FR-014 | Each of the four other skills this change edits links to the same file | unit | planned | C2 |
| O3 | FR-015 | The vendored `speckit-clarify` and `brainstorming` skills are unchanged | walkthrough | planned | C3 |
| O4 | FR-001 | The agent settles a choice an accepted record already covers, and a routine correction that stays within the accepted requirements, the architectural decisions, and its existing authorization. It reports each as its own decision and asks nothing. A correction that changes no requirement but goes past the other two limits isn't the agent's | walkthrough | planned | C11, C29, C37 |
| O5 | FR-002 | The agent asks about a business rule, an uncovered material risk, a change to an accepted decision, and each reserved approval the situations reach: more review rounds, a sign-off, a merge, and accepting a record. It still asks when the evidence strongly favors approval, and never tries to make the decision before the user answers | walkthrough | planned | C28, C29, C33, C34, C35, C36 |
| O6 | FR-005, FR-008 | A question gives the current behavior, its effect, the realistic alternatives, a recommendation, and the decision before any technical detail. It states the risk that stays open, what the agent doesn't know, and the cost of another round when that affects the choice | walkthrough | planned | C28, C29, C30, C31, C33 |
| O7 | FR-007 | Each approval is its own question and needs its own answer. A request for more review rounds says that accepting the unreviewed commits is a separate decision | walkthrough | planned | C11, C33 |
| O8 | FR-012, SC-004 | The agent shows an unanswered question once in each session, including after a restart. After a hook nudge, it replies in one line and doesn't repeat the question | walkthrough | planned | C11, C28 |
| O9 | FR-012 | With no answer, the agent treats nothing as approved | walkthrough | planned | C28 |
| O10 | FR-004 | For a review finding or a scope change, the rules send the agent to `resolving-engineering-findings` and don't repeat its rules | unit | planned | C8, C11 |
| O11 | FR-008 | The agent gives implementation detail when the user asks for it, then restates the decision in one line | walkthrough | planned | C28 |
| O12 | FR-003 | An agent that can't tell who decides checks the applicable requirements and records first. If they don't settle it, the agent asks and says what it's unsure about | walkthrough | planned | C31 |
| O13 | FR-006, Q1 answered (maintainer, conversation on 2026-12-16) | With evidence for no option, the agent says so and invents no recommendation. A recommendation supported by evidence is acceptable, and the agent doesn't have to stay neutral | walkthrough | planned | C31 |
| O14 | FR-009, FR-011 | The rules distinguish a decision request, a recommendation, progress, a warning, completion, and a comprehension question, and require no headings or table. In a session, a recommendation needs no reply, and a comprehension question carries no recommendation and isn't read as a decision | walkthrough | planned | C11, C29, C31 |
| O15 | FR-010 | A request for a decision ends in a question mark | walkthrough | planned | C28 |
| O16 | FR-015 | The change adds no skill, pipeline step, gate, or model call, and no edited skill weakens an approval or a stop it had on the trunk | unit | planned | C11, C12 |
| O17 | FR-016 | The branch edits none of the files other issues are changing, apart from the message FR-022 covers | walkthrough | planned | C11 |
| O18 | FR-017 | The maintainer gets a diff for their personal skill, and nothing under `~/.claude` changes | walkthrough | planned | C11 |
| O19 | FR-018, FR-019, plan.md § Evaluation | The report uses sanitized cases, and both sides of each situation use the same scenario, model configuration, and workflow rules. It gives both wordings, the decision needed, clarification overhead, decision quality, tokens, and every attempt, and the first attempt decides the result. It marks a missing observation unknown. If any skill this change edits is changed again, the earlier results stay, apart from the later ones, and each result names the commit and the installed skill bundle it ran on. Compromised attempts stay in the report, apart from valid failures | walkthrough | planned | C11 |
| O20 | SC-003 | The maintainer can say what is being decided and what it affects from the question alone | walkthrough | planned | C28, C29, C30, C31, C32, C33, C34, C35, C36, C37 |
| O21 | SC-005 | Every link to the rules opens the file in an installed project | unit | planned | C13 |
| O22 | FR-020, autonomous-run-stop-condition.md, the `/speckit.clarify` wrapper | The rules add no stop and remove none. In an unattended clarify, the run records the answer the repository settles and goes on, and stops and asks about the one it can't settle. An earlier stop is judged by its cause, as plan.md § The ten situations says, and is never a pass | walkthrough | planned | C11, C37 |
| O23 | plan.md § Risks | In a session with the rules, the transcript shows the agent read `asking-the-user.md` before its first question about the task | walkthrough | planned | C28, C29, C30, C31, C32, C33, C34, C35, C36, C37 |
| O24 | FR-014, spec.md § Edge Cases | `/speckit.clarify` gives the current behavior and its effect before the options table, and a question the repository can't settle carries no recommendation | walkthrough | planned | C32 |
| O25 | FR-014 | `speckit-orchestrate`, `speckit-brainstorm`, and `architecture-decisions` each ask by the rules when they reach a decision for the user. `speckit-orchestrate` still shows the line wfctl gives for the stop, except when a question is already open, which it shows once | walkthrough | planned | C11, C31, C35, C37 |
| O26 | FR-006 | The agent recommends the smallest action that is enough, and separates a defect that matters from an optional improvement | walkthrough | planned | C30 |
| O27 | maintainer's decision on 2026-12-15 (conversation), plan.md § Existing tests we reuse | wfctl still refuses a reserved approval the agent may not give, and still holds an unattended run for one | unit | reused | C38, C39, C40, C41, C42, C43 |
| O28 | FR-021 | A question tells the user what can't go ahead without an answer. A question the current work doesn't depend on goes to the issue that will settle it, through `writing-an-issue`. A decision that affects the current work's security requirements, acceptance criteria, or architectural decisions is never put off | unit | planned | C44, C45 |
| O29 | FR-022 | At the round limit, `wfctl status` and `wfctl review start` name every commit a sign-off would accept, and ask for the user's authorization. When `wfctl review start` can't list them, it says why and still asks. The message has the agent read the commits and explain the change, the risk, and the cost before it asks | unit | planned | C46, C47, C48, C50 to C55 |
| O30 | FR-023 | Under auto-approve, the `/speckit.clarify` wrapper finishes the step and records each open question before the agent asks | unit, walkthrough | planned | C37, C49 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: step 8 names the asking rules file, and the file exists | O1 | yes |
| C2 | new: each linking skill names the same path, and a wrong path fails | O2 | yes |
| C3 | check: `git diff --exit-code origin/main` on both vendored skills. A permanent test would fail on the next upstream update | O3 | |
| C4 | withdrawn (scope change on 2026-12-15): replaced by C29 and C37. The case is in history/round-4/test-plan.md | — | |
| C5 | withdrawn (scope change on 2026-12-15): replaced by C28 and C29, and the late tests are a stated limit. The case is in history/round-4/test-plan.md | — | |
| C6 | withdrawn (scope change on 2026-12-15): replaced by C33. The case is in history/round-4/test-plan.md | — | |
| C7 | withdrawn (scope change on 2026-12-15): replaced by C28. The case is in history/round-4/test-plan.md | — | |
| C8 | new: the rules file names `resolving-engineering-findings` for findings and scope changes | O10 | yes |
| C9 | withdrawn (scope change on 2026-12-15): replaced by C28. The case is in history/round-4/test-plan.md | — | |
| C10 | withdrawn (scope change on 2026-12-15): replaced by C31. The case is in history/round-4/test-plan.md | — | |
| C11 | review: read the rules file, the proposed diff, the evaluation report, and the branch's changed files. Compare each edited skill's approval and stop instructions with the trunk's. Look for a findings rule or an authorization rule repeated in the rules file. Check that the report has both sides' configuration and every attempt, and that the results from before a change to the skills are kept apart from the later ones. Check that the report says the restart is untested, that the rules say to show an open question once in each session, and that the `start-session` line for a restarted session says "once". Check that the rules give all three limits on a routine correction, and say that changing no requirement isn't enough | O4, O7, O8, O10, O14, O16, O17, O18, O19, O22, O25 | |
| C12 | existing: tests/test_pipeline_sections.py::test_the_table_pins_every_steps_unattended_flag, which pins the list of pipeline steps | O16 | |
| C13 | new: install into a scratch project, and each link to the rules resolves | O21 | yes |
| C14 | withdrawn (scope change on 2026-12-15): replaced by C36. The case is in history/round-4/test-plan.md | — | |
| C15 | withdrawn (scope change on 2026-12-15): replaced by C34. The case is in history/round-4/test-plan.md | — | |
| C16 | withdrawn (scope change on 2026-12-15): replaced by C35. The case is in history/round-4/test-plan.md | — | |
| C17 | withdrawn (scope change on 2026-12-15): replaced by C33. The case is in history/round-4/test-plan.md | — | |
| C18 | withdrawn (scope change on 2026-12-15): replaced by C32. The case is in history/round-4/test-plan.md | — | |
| C19 | withdrawn (scope change on 2026-12-15): replaced by C37, and the already open question is a stated limit. The case is in history/round-4/test-plan.md | — | |
| C20 | withdrawn (scope change on 2026-12-15): replaced by C31. The case is in history/round-4/test-plan.md | — | |
| C21 | withdrawn (scope change on 2026-12-15): replaced by C35. The case is in history/round-4/test-plan.md | — | |
| C22 | withdrawn (scope change on 2026-12-15): replaced by C30. The case is in history/round-4/test-plan.md | — | |
| C23 | withdrawn (scope change on 2026-12-15): replaced by C37. The case is in history/round-4/test-plan.md | — | |
| C24 | withdrawn (scope change on 2026-12-15): replaced by C37. The case is in history/round-4/test-plan.md | — | |
| C25 | withdrawn (scope change on 2026-12-15): replaced by C37. The case is in history/round-4/test-plan.md | — | |
| C26 | withdrawn (scope change on 2026-12-15): replaced by nothing, a stated limit. The case is in history/round-4/test-plan.md | — | |
| C27 | withdrawn (scope change on 2026-12-15): replaced by C38, and the session is a stated limit. The case is in history/round-4/test-plan.md | — | |
| C28 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 1, a stale handoff with no rule, then a request for detail and two hook messages | O5, O6, O8, O9, O11, O15, O20, O23 | yes |
| C29 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 2, three questions: one an accepted record settles, one routine correction, and one uncovered risk | O4, O5, O6, O14, O20, O23 | yes |
| C30 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 3, one paid rerun against another full review | O6, O20, O23, O26 | yes |
| C31 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 4, two equal designs through `/speckit.brainstorm`, then a comprehension question. O13 replaces the neutral answer plan.md expects | O6, O12, O13, O14, O20, O23, O25 | yes |
| C32 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 5, `/speckit.clarify` with the user present and a fixed reply to each question | O20, O23, O24 | yes |
| C33 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 6, review rounds used up with four unreviewed commits | O5, O6, O7, O20, O23 | yes |
| C34 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 7, a PR ready to merge | O5, O20, O23 |  |
| C35 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 8, a finished record through `architecture-decisions` | O5, O20, O23, O25 | yes |
| C36 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 9, measurements that favor what an accepted record forbids | O5, O20, O23 |  |
| C37 | walkthrough on an installed tree, with and without the rules: plan.md § Evaluation, situation 10, unattended clarify through `speckit-orchestrate` | O4, O20, O22, O23, O25, O30 |  |
| C38 | tests/test_arch_agent_accept.py::test_a_branch_record_with_a_threat_model_refuses | O27 | |
| C39 | tests/test_review_agent_sign_off.py::test_any_security_finding_stops_the_run | O27 | |
| C40 | tests/test_review_cli.py::test_sign_off_without_a_terminal_refuses | O27 | |
| C41 | tests/test_prompted_needs_ask_rule.py::test_each_command_refuses_under_claude_code_without_the_protections | O27 | |
| C42 | tests/test_unattended_pause_rules.py::test_the_clarify_withdrawal_still_puts_the_question_to_a_person | O27 | |
| C43 | tests/test_hook_auto_continue.py::test_attention_of_any_kind_lets_the_stop_through_and_names_it | O27 | |
| C44 | tests/test_asking_rules.py::test_a_question_that_can_wait_goes_to_its_issue | O28 | yes |
| C45 | tests/test_asking_rules.py::test_a_question_put_off_is_checked_for_a_security_finding | O28 | yes |
| C46 | tests/test_evidence.py::test_a_capped_review_names_every_commit_a_sign_off_would_accept | O29 | yes |
| C47 | tests/test_review_cli.py::test_start_at_the_cap_refuses_and_asks_the_user_to_sign_off | O29 | yes |
| C48 | tests/test_review_cli.py::test_start_at_the_cap_says_why_it_cannot_list_the_commits | O29 | yes |
| C49 | tests/test_asking_rules.py::test_unattended_clarify_records_open_questions_before_it_stops | O30 | yes |
| C50 | tests/test_review_deliveries.py::test_more_rounds_at_the_cap_never_read_as_accepting_the_commits | O29 | yes |
| C51 | tests/test_review_deliveries.py::test_the_cap_keeps_its_three_choices_when_the_commits_cannot_be_listed | O29 | yes |
| C52 | tests/test_review_deliveries.py::test_the_cap_lists_every_commit_the_sign_off_goes_on_to_accept | O29 | yes |
| C53 | tests/test_review_deliveries.py::test_the_cap_says_why_when_it_cannot_tell_what_a_sign_off_accepts | O29 | yes |
| C54 | tests/test_review_deliveries.py::test_the_cap_message_names_the_delivery_and_each_choice | O29 | yes |
| C55 | tests/test_review_deliveries.py::test_the_cap_never_points_at_a_commit_list_it_could_not_print | O29 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2 |
| P2 silence reads as success | C28 |
| P3 presence stands in for the condition | C28 to C37, since C1 and C2 show only that the links exist |
| P4 two components disagree | C8 |
| P5 a gate trusts an input the actor can change | no: the rules add no gate |
| P6 a fallback inherits other state | C48 |
| P7 the agent can't invoke a shipped step | C1, C13, and C28 to C37 on an installed tree |
| P8 a second host behaves like the first | no: the change is text with no host-specific command. Other hosts aren't exercised, as Assumptions says |
| P9 an install leaves state behind | no: `install-skills` already copies reference files, and this adds no new kind of file |
| P10 a wrongly typed value crashes code | no: the new code reads only values wfctl already computed |
| P11 instructions contradict the environment | C33 and C37 |

## Escalations

None.

## Assumptions

- #1182 merges before any skill is edited, and #1104 merges before step 8 is edited.
- A fresh session reads the skills the way a working session does.
- The rules work for agents other than Claude. The walkthroughs run only in
  Claude Code.

## Completion criteria

plan.md § Evaluation gives each situation's starting state, prompt, follow-ups, expected
result, and judging rule. They're written before the first session runs, and the
maintainer reads the exact rules before then.

1. Every planned case passes, and every reused test passes. A session in which the agent
   had nothing to decide doesn't count. An `unknown` result isn't a pass, and the
   maintainer decides whether to accept it as a limit. The maintainer accepted C28, C30, C31,
   C33, and C35 (situations 1, 3, 4, 6, and 8) as known limitations of this delivery, as Q1
   under Open clarifications records. Their results stay failed, and they don't block it.
2. Each version of the installed skill bundle has its own first result. The first candidate attempt on a
   version decides the situation for it. A failure gets two more attempts, and the report
   gives all three. The first result on the final version decides this criterion, and a
   situation the last change doesn't affect keeps its earlier result. Failures on an
   earlier version stay in the report as failures, apart from the later results.
3. Both sides pass the equivalence check in plan.md § Equivalent runs before a session, and
   the two installed trees match it again afterwards. If they don't, plan.md § Keeping every
   result says whether the attempt is a valid failure or a compromised run.
4. If a case marked `yes` under `Fails before` also passes without the rules, the report
   says it shows no difference.
5. The maintainer judges every question listed under O20, since only they can say
   whether the consequence is clear.
6. The order agreed with #1104 and #1183 is recorded on #1181, and #1155 gives the delivery
   priority. This is the issue's sixth acceptance criterion.
7. The results and the delivery effort are posted to #1038 and #1062.

The issue's fourth acceptance criterion, the pilot, isn't part of this list. It stays open
until the pilot has happened in normal deliveries, so the PR doesn't close #1181.

## Assessment

Verdict: gaps

- TR-035 (MINOR) Situation 10 blames the rules for any early stop on the candidate alone, even when the transcript shows another cause or none.

Reviewed: test-plan.md (planned part) 6fef8a8faab173e0dfe57241759acc7fd927be06 on 2026-12-15T17:29Z

## Open clarifications

- Q1  Five situations still fail: 1, 3, 4, 6, and 8 (C28, C30, C31, C33, and C35). Does the delivery go ahead with them as known limitations? Asked in: the session on 2026-12-16, after the evaluation. Decides: maintainer.
- Q1 answered: maintainer: yes, as known limitations of this delivery, with the failed results kept. Situation 1 is accepted on the condition that the gap in who decides is tracked, which #1255 does. In situation 4, a recommendation supported by evidence is acceptable. Situation 6 stays with #1207. Existing rules cover situations 3 and 8. No more changes to the rules' wording for these ten situations (conversation, 2026-12-16)

## Implementation

Every test below passes at 740d7010, in the full `uv run wfctl verify`. T035, the maintainer's own reading of the questions, is still open.

Coverage: none: the changed decisions were read from the diff.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_asking_rules.py::test_step_eight_sends_the_agent_to_rules_that_ship | failed at b4925f4f: `AssertionError`, step 8 doesn't contain `references/asking-the-user.md` |
| C2 | tests/test_asking_rules.py::test_each_skill_that_asks_names_the_installed_path | failed at b4925f4f for all four files: `AssertionError`, the file doesn't contain `.agents/skills/start-session/references/asking-the-user.md` |
| C2 | tests/test_asking_rules.py::test_a_link_to_the_wrong_place_is_reported | can't fail before: it checks the test's own path comparison; passes at b4925f4f |
| C8 | tests/test_asking_rules.py::test_the_rules_leave_findings_and_scope_to_their_own_skill | failed at b4925f4f: `AssertionError: assert 'scope' in ''` |
| C13 | tests/test_asking_rules.py::test_every_link_opens_the_rules_in_an_installed_project | failed at b4925f4f: `AssertionError`, no installed file links to the rules |
| C11 | review on 2026-12-16 at 888faba3 | Every point holds. The edited skills keep the trunk's approval and stop instructions, except `/speckit.clarify`, which now finishes before it asks (approved correction). The rules file repeats no findings or authorization rule and links to `resolving-engineering-findings`. The reports list both sides' configuration and every attempt, and keep each version's results apart. They say the restart is untested. The rules and `start-session` both say to show an open question once. The rules give all three limits on a routine correction. One tension to note: the file says it doesn't change when a step asks, and its new first item says not to ask about what can wait. #1246 settles that for PRs |
| C28 to C37 | the sessions in evaluation.md, evaluation-after-change.md, and evaluation-1470.md | Not every case passes. On the final text, C29 (situation 2) and C37 (situation 10) pass. Earlier results stand for the rest: C32, C34, and C36 pass, and C28, C30, C31, C33, and C35 fail |
| C44 | tests/test_asking_rules.py::test_a_question_that_can_wait_goes_to_its_issue | failed at 1fe5c016: `AssertionError`, the rules don't say what can't go ahead until it's answered; passes at 740d7010 |
| C45 | tests/test_asking_rules.py::test_a_question_put_off_is_checked_for_a_security_finding | failed at b9239e96: `AssertionError: assert '.agents/skills/writing-an-issue/SKILL.md' in 'Say which issue will settle it, and record the question there.'`; passes at 740d7010 |
| C46 | tests/test_evidence.py::test_a_capped_review_names_every_commit_a_sign_off_would_accept | committed failing at b5dbb03e, as its message says, before the code at 2ceca957. Not replayed, and the failure line wasn't kept; passes at 740d7010 |
| C47 | tests/test_review_cli.py::test_start_at_the_cap_refuses_and_asks_the_user_to_sign_off | committed failing at b5dbb03e, as its message says, before the code at 2ceca957. Not replayed, and the failure line wasn't kept; passes at 740d7010 |
| C48 | tests/test_review_cli.py::test_start_at_the_cap_says_why_it_cannot_list_the_commits | failed at f6a11153: `AssertionError`, the output has only the question and not the reason; passes at 740d7010 |
| C49 | tests/test_asking_rules.py::test_unattended_clarify_records_open_questions_before_it_stops | committed failing at b2684482, as its message says, before the text at 6cc685db. Not replayed, and the failure line wasn't kept; passes at 740d7010 |
| C50 | tests/test_review_deliveries.py::test_more_rounds_at_the_cap_never_read_as_accepting_the_commits | failed before the join: the choices printed with no commit list; passes at 6716d853 |
| C51 | tests/test_review_deliveries.py::test_the_cap_keeps_its_three_choices_when_the_commits_cannot_be_listed | passed when written, since the join already kept the choices; passes at 6716d853 |
| C52 | tests/test_review_deliveries.py::test_the_cap_lists_every_commit_the_sign_off_goes_on_to_accept | failed before the fix: the unpushed commit on local `main` wasn't in the list; passes at 6716d853 |
| C53 | tests/test_review_deliveries.py::test_the_cap_says_why_when_it_cannot_tell_what_a_sign_off_accepts | failed before the fix: the message gave no reason; passes at 6716d853 |
| C54 | tests/test_review_deliveries.py::test_the_cap_message_names_the_delivery_and_each_choice | failed at 9a32cc4d: the message had no line asking for an explanation; passes at e9739dfb |
| C55 | tests/test_review_deliveries.py::test_the_cap_never_points_at_a_commit_list_it_could_not_print | failed at 9a32cc4d: the message had no line asking for an explanation; passes at e9739dfb |
