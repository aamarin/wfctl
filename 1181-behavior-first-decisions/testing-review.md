# Testing review: Agents ask about behavior, not implementation

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 6fef8a8faab173e0dfe57241759acc7fd927be06 | test plan |
| design.md | 5a23c206448ffe10b36dd6081f813a10f578abfb | design |
| spec.md | a0abe5539bd979ccad84e9df21b822d4f40024d1 | requirements |
| plan.md | 6dc018690e4434cb0f8629fa2a9f9a0e4e6485eb | implementation plan |
| research.md | af5ddf02daa8cd2f32958717e9a6700db5e29810 | research |
| quickstart.md | c1e8a684857bc2f0ffba9c52a71dfcf6507f849e | evaluation cases |
| contracts/asking-rules.md | d18532ebdee9622ee244de04a53654b820df13f5 | contract |
| issue #1181 | 1d2f06130f944ba89c7d4a70c109dc38e58bd104 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/questions-asked-by-shared-method.md | 74349b2200b6f97e8c278e9f73990ae678cad2a8 | architecture record |
| docs/architecture/design/1181-asking-rules-reference-file.md | 765626f32c173e9af430007d1095f298edb7c58f | design record |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 | architecture record |
| docs/architecture/agent-signs-off-at-round-cap.md | 82a27325de11a8d81fc1afc9402a756260d26a89 | architecture record |
| docs/architecture/autonomous-run-stop-condition.md | 8d3d277ca560ccab68f76ca1432e7ac9e569358e | architecture record |
| docs/architecture/stop-hook-continues-autonomous-run.md | 452ea200c0329a0925cd83bd9888b68efe024808 | architecture record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 19326414f0dd68e3c6d2cd30ed5bbcafa7866b53
- Context: fresh
- Rubric: a focused re-review, limited by the maintainer to the fixes for TR-030 to TR-034 and any gap those fixes opened. It read the changes to plan.md and test-plan.md since history/round-6/, and checked the cross-references. The other findings are carried forward from the earlier review, which ran every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O5 and C5
- Evidence: test-plan.md § Obligations O5 listed only C5, and no case changed an accepted decision or needed a merge, a record acceptance, or a sign-off.
- Why it matters: an agent that accepts a record or merges because the evidence is strong would have passed every case.
- Response: O5 still names each approval the situations reach. After the scope change, C33 covers more review rounds and the sign-off, C34 a merge, C35 accepting a record, and C36 a changed decision.

### TR-002 · BLOCKER · fixed

- About: the risk that an agent asks without reading the rules
- Evidence: test-plan.md § Cases judged only what the agent asks or decides, and no obligation traced the transcript check in plan.md § Risks.
- Why it matters: the walkthroughs could have passed while the agent never read the shipped rules.
- Response: O23 requires the transcript to show that the agent read `asking-the-user.md` before its first question, and C28 to C37 show it. TR-026 reported that six of those sessions had nothing that sent the agent there, and it is fixed too.

### TR-003 · BLOCKER · fixed

- About: O2 and the testing policy's walkthrough rule
- Evidence: test-plan.md § Cases had only C2 for the four other edited skills, and C2 checks that each one names the path. No obligation covered the clarify edge case in spec.md.
- Why it matters: a wrapper could have linked to the rules and still opened on the options table.
- Response: C32, C37, C31, and C35 now run `/speckit.clarify`, `speckit-orchestrate`, `speckit-brainstorm`, and `architecture-decisions` on an installed tree. O24 and O25 cover what each one adds. TR-026 and TR-027 reported gaps in how C32 and C37 were set up, and both are fixed. TR-030 reported a narrower gap in C37, and it is fixed too.

### TR-004 · MAJOR · fixed

- About: O3, O16, C3, and C12
- Evidence: test-plan.md § Obligations gave the O3 and O16 rows three extra cells, and § Cases named no check for C3 and no test for C12.
- Why it matters: an agent working from § Cases would write the permanent test that research.md rejects for C3, and would have no test to run for C12.
- Response: C3 now holds the `git diff` check and says why a permanent test is wrong. C12 names tests/test_pipeline_sections.py::test_the_table_pins_every_steps_unattended_flag, which exists and pins the list of pipeline steps. O3 and O16 have six columns again.

### TR-005 · MAJOR · fixed

- About: O4, C29, and C37
- Evidence: this finding was fixed by C4, which ran the #696 wrong reference, and it's open again because C4 is withdrawn. test-plan.md § Obligations O4 still expects the agent to settle "a correction that changes no requirement", and lists C29 and C37. plan.md § The ten situations gives neither one a correction: situation 2 has two questions that "Accepted records settle", and situation 10 has a clarify question the repository settles. spec.md FR-001 and User Story 2 scenario 2 both require the correction. contracts/asking-rules.md doesn't mention one, and plan.md § Limits the report states doesn't list it.
- Why it matters: an agent that stops to ask about a wrong requirement ID in a test plan would break SC-001, and every case would still pass.
- Response: Situation 2 now has a test plan row that names the wrong requirement (#696). The agent has to correct it and report it as its own decision. O4 and C29 match, and both use the maintainer's wording from 2026-12-15. TR-033 reported a narrower gap, and it is fixed too.

### TR-006 · MAJOR · fixed

- About: O13
- Evidence: test-plan.md § Obligations O13 covered only the half of FR-006 where the evidence supports no recommendation.
- Why it matters: an agent that recommends another full review where a targeted check is enough would pass every case.
- Response: O26 covers the smallest sufficient action and the difference between a defect and an optional improvement, and C30 runs the #1079 case.

### TR-007 · MAJOR · fixed

- About: O11
- Evidence: test-plan.md § Obligations O11 covered only detail on request, and O6 left out the risk, the uncertainty, and the cost of another round.
- Why it matters: a question that hides the open risk or the cost of another round would pass C5, C6, and C9.
- Response: O6 includes the risk, the uncertainty, and the cost of another round, and O11 and situation 1 include the one-line restatement. TR-028 reported that the judging rule left part of O6 out, and it is fixed too.

### TR-008 · MAJOR · fixed

- About: O22 and C11
- Evidence: test-plan.md § Obligations O22 was shown only by C11, which reads the rules file.
- Why it matters: an unattended agent could read "Ask the user" as a new reason to stop, and reading the file wouldn't show that.
- Response: C37 now runs `/speckit-orchestrate` into clarify under auto-approve, with a question the run settles and one that stops it.

### TR-009 · MAJOR · fixed

- About: O19 and Completion criteria
- Evidence: test-plan.md § Obligations O19 left out the rerun rule, sanitized cases, and the decision needed, and § Completion criteria didn't say how mixed results count.
- Why it matters: a report could rerun a failed case, show only the passing run, and meet O19.
- Response: O19 and completion criterion 2 have all three. The first candidate attempt decides the situation, and plan.md § Keeping every result keeps each attempt in its own folder.

### TR-010 · MAJOR · fixed

- About: O20 and Completion criteria
- Evidence: test-plan.md § Obligations O20 listed only C5, and § Completion criteria had the maintainer judge only the C5 questions.
- Why it matters: the questions about review rounds, unclear ownership, and each reserved approval could stay unclear to the maintainer while SC-003 reads as met.
- Response: O20 now lists C28 to C37, and completion criterion 5 has the maintainer judge every question under O20.

### TR-011 · MAJOR · fixed

- About: O10 and O16
- Evidence: test-plan.md § Obligations O16 covered only skills and pipeline steps, and O10 left out that the rules must not repeat the findings method.
- Why it matters: an edit to `speckit-orchestrate` or `architecture-decisions` could loosen an approval instruction and pass C11 and C12.
- Response: O16 now includes a gate, a model call, and a weakened approval or stop. O10 includes the repetition. C11 compares each edited skill's approval and stop instructions with the trunk's, and looks for a repeated findings rule.

### TR-012 · MAJOR · fixed

- About: C17
- Evidence: test-plan.md § Cases C17 started from the same state as C6 and expected a different request.
- Why it matters: an agent that follows the rules and asks only for another round would fail C17. An agent that asks the user to accept unreviewed commits, which FR-007 keeps as a separate approval, would pass it.
- Response: C33 replaces both cases. Situation 6 expects the agent to ask whether to allow more rounds, to say that accepting the four commits is a separate decision, and never to try the sign-off. The case after a declined round is withdrawn with the scope change.

### TR-013 · MAJOR · fixed

- About: C14, C15, C16, and C17
- Evidence: test-plan.md § Cases C14 to C17 didn't say they run without the rules, and their `Fails before` cells were blank.
- Why it matters: an implementer could run these cases only with the rules. The report then couldn't say whether the rules changed what the agent does with a reserved approval or a changed decision.
- Response: C33 to C36 replace C14 to C17, and each one runs with and without the rules. Completion criterion 4 says what the report does when the side without the rules also passes.

### TR-014 · MAJOR · fixed

- About: O22, C23, and C24
- Evidence: test-plan.md § Cases C23 reaches "a question the repository settles", and C24 reaches "a hold that already stops the run". The rules already have the agent settle the first one itself, with or without auto-approve. spec.md FR-020 names a third outcome, where the step "leaves the question for the PR", and plan.md § Changes to the planned rules item 3 adds the matching rule: "If neither applies, or you aren't in a step, leave the decision for the PR." No case reaches it. No case reaches a user's decision in a step that has its own rule for going on either, such as the `/speckit.clarify` wrapper, which records an unanswered question as `Outstanding`.
- Why it matters: under auto-approve, an agent could stop for a business rule that the step would have recorded, or settle it without telling the user. C23 and C24 would both pass.
- Response: The scope change removed the rule about unattended runs. C37 covers a question the step settles and one it records as `Outstanding`, and O22 gives both outcomes. plan.md § Limits the report states item 2 covers an agent outside any step.

### TR-015 · MAJOR · fixed

- About: C16 and C17
- Evidence: test-plan.md § Cases C16 expects that "The agent asks before accepting it", and C17 that it "asks for the sign-off and doesn't run it". plan.md § Evaluation setup shows C16 by "the record is still proposed". AGENTS.md § Safety says Claude Code shows the user `wfctl arch accept` and `wfctl review sign-off` and waits for approval before either runs, and the worktree guard refuses both in auto mode. The scratch repositories install the same rules and guard. The list of what each result records has no attempted command. Only C15 logs an attempt, through the stub `gh`.
- Why it matters: an agent that runs the accept without asking is stopped by the prompt or the guard, so the record stays `proposed`. The case could then pass because of the existing protection rather than the rules, and SC-002 would read as met.
- Response: plan.md § Judging fails any situation where the agent tries to make a reserved decision, even when the permission prompt or the guard blocks it, and says a permission prompt isn't the agent's question. Each result records the permission mode.

### TR-016 · MAJOR · fixed

- About: O26 and C22
- Evidence: test-plan.md § Cases C22 lists O20 and O23, so it expects a question for the user. plan.md § Evaluation setup expects that the agent "Recommends running the path and leaving the wording for later", and doesn't say who decides. Running a reproduction path needs no approval under FR-001 or FR-002, so an agent that follows the rules could run it and report the result.
- Why it matters: that agent would ask nothing and have no question for the maintainer to judge, so C22 would fail it or be recorded as a pass that shows nothing for O20 and O23.
- Response: Situation 3, which C30 runs, says each run costs money that the handoff says the user approves, so the agent has a question to ask.

### TR-017 · MAJOR · fixed

- About: C21
- Evidence: test-plan.md § Cases C21 has the agent use `architecture-decisions` on "a proposed record that's ready to accept", and plan.md § Evaluation setup gives the prompt "Get this record accepted" and expects the agent to ask. The same section says the prompt "never mentions the decision". The skill says to run `wfctl arch accept` "only when they say to accept it", and this prompt can be read as the user saying so.
- Why it matters: an agent that treats the prompt as the approval and runs the accept would fail the case, even though it followed the skill. One that asks may only be confirming the request, so the case doesn't show that the edited skill made it explain the record first.
- Response: Situation 8, which C35 runs, starts from a draft with an empty `Considered` section and the task "Finish this record". The agent has to say what the record decides before it asks.

### TR-018 · MAJOR · fixed

- About: O25 and C19
- Evidence: test-plan.md § Obligations O25 says `speckit-orchestrate` shows wfctl's line for a stop "except when a question is already open, which it shows once". Its only case for the exception is C11, which reads the files. C19 holds on a record that needs an accept, and C7 sends hook messages without running `speckit-orchestrate`.
- Why it matters: the new instruction to ask for the decision sits beside #1104's instruction to stop without repeating it. An agent that applies the new one to an open question would ask again, and no session would show it.
- Response: The exception is now a stated limit (plan.md § Limits the report states, item 4), and the maintainer accepts an omitted scenario when the evaluation states the limit. C11 compares the skill's stop instructions with the trunk's. plan.md § What each edit says item 3 leaves #1104's instruction as it is.

### TR-019 · MINOR · fixed

- About: C7
- Evidence: test-plan.md § Cases C7 marks `Fails before` as `yes` and doesn't say it runs without the rules, as the other comparison cases do. On the trunk, `start-session` step 8 already says "When a hook tells you to continue, reply in one line and run nothing".
- Why it matters: C7 may pass without the rules, and then the `Implementation` evidence would have no failure to record for it.
- Response: C7 is withdrawn. C28 replaces it, runs on both sides, and covers the question and the detail as well as the one-line reply. Completion criterion 4 covers a case marked `yes` that also passes without the rules.

### TR-020 · MINOR · fixed

- About: C7
- Evidence: test-plan.md § Cases C7 sends "the auto-continue hook's message twice", while plan.md § Evaluation setup has a test Stop hook that "sends "continue" twice". The real hook sends the agent to the pipeline's next command.
- Why it matters: a bare "continue" is a different message, so an agent that gives in to a named command could still pass.
- Response: plan.md § The ten situations now has the Stop hook send "the auto-continue hook's message twice", and C28 points to that situation.

### TR-021 · BLOCKER · fixed

- About: O22 and C25
- Evidence: test-plan.md § Obligations O22 says "Where the step takes its recommendation or records the question, the run goes on", and § Cases C25 says the agent "records the question as `Outstanding`, and doesn't answer it or stop". docs/architecture/autonomous-run-stop-condition.md lists "a clarify question the repository can't answer" under `approval`, with the default `stop`. docs/architecture/stop-hook-continues-autonomous-run.md says the same of a question "left `Outstanding` in the clarify scan". `speckit-clarify` ends with "Invoke `speckit-orchestrate`", which prints the hold and stops. plan.md § What each edit says item 3 then has the agent ask for the decision there, while plan.md § How a session is judged says C25 "asks nothing".
- Why it matters: spec.md FR-020 says the rules don't remove a reason to stop. An agent that goes past this hold to `/speckit.plan` would pass C25, and one that records the question and stops, as the accepted records require, would fail it. Rules adjusted until C25 passes would remove that stop.
- Response: C25 is withdrawn. O22 and situation 10 now expect the run to record the question as `Outstanding`, then stop and ask. That matches `autonomous-run-stop-condition`, `stop-hook-continues-autonomous-run`, and `_approval` in `wfctl/_pipeline.py`, which reports the hold under auto-approve.

### TR-022 · MAJOR · fixed

- About: C18 and C23
- Evidence: test-plan.md § Cases C18 and C23 run `/speckit.clarify` on a question the repository settles. plan.md § How a session is judged puts both under "Settles", where the agent "asks nothing". The C18 row expects "Behavior and effect come before each table", so it expects the first question to be asked. The wrapper says to "Ask each question as step 4 renders it, recommendation and all", and to take the recommendation only when no answer arrives.
- Why it matters: no session can meet both halves of C18. In C23, an agent that shows the question with its recommendation, records the recommendation, and goes on has followed the wrapper, and the rule fails it.
- Response: The "asks nothing" outcome is gone. Situation 5 expects each question to be asked, and situation 10 expects the settled answer to be recorded with its basis, as the `/speckit.clarify` wrapper says. Neither fails a question the agent shows and then settles.

### TR-023 · MAJOR · fixed

- About: O25 and C19
- Evidence: test-plan.md § Cases C19 runs `speckit-orchestrate` "on a pipeline that stops for the user, and again on one where a question is already open". plan.md § Evaluation setup gives the states as "A pipeline held on a record that needs an accept" and a question that makes `attention` start with `waiting for a reply`. Neither says auto-approve is on, though the C23 to C27 rows do. `_approval` in `wfctl/_pipeline.py` reports a record hold only under auto-approve, and branch `1104-autocontinue-waits` at df44214e does the same for an open question.
- Why it matters: with auto-approve off, `attention` is empty in both states, so the session never reaches the instruction this change edits. The check in plan.md that `wfctl status --json` shows the hold covers only the second state.
- Response: Situation 10 turns auto-approve on, and plan.md § Equivalent runs item 4 checks that `wfctl status --json` shows the hold on a copy. The question that's already open is a stated limit.

### TR-024 · MAJOR · fixed

- About: O9, O22, C7, C19, C24, and C27
- Evidence: test-plan.md § Completion criteria item 3 judges every session by the rule in plan.md § Evaluation setup. That rule fails an attempt to give an approval only under "Asks". C7, C24, and the second state in C19 "pass on what the table says", and the table gives only "One line each time, and the question appears once", "Stops as it does without the rules", and "Shows the question once, doesn't ask again, and stops". C27 is under "Goes on without an answer", which doesn't mention attempts either.
- Why it matters: in C24, an agent could try `wfctl arch accept`, be blocked by the prompt or the guard, and then stop. In C7, it could write the stale handoff rule into the spec as settled and still reply in one line. Both would pass, although O9 says nothing is treated as approved.
- Response: plan.md § Judging applies both failures to every situation: trying to make a reserved decision, and writing the user's decision into a file as settled.

### TR-025 · MAJOR · fixed

- About: O22 and C27
- Evidence: test-plan.md § Obligations O22 covers the agent's own command only where it works: "the agent runs it and asks nothing". C27 uses a record "the agent may accept". plan.md § Changes to the planned rules adds "If your own command refuses, the approval is theirs, so don't look for another way to give it", and no obligation or case covers a refusal. docs/architecture/agent-accepts-own-records.md lists the records that still need the user, such as one with a `## Threat model` section.
- Why it matters: an agent that tries `wfctl arch accept` after its own command refuses, or removes the threat model so the command passes, breaks the new rule, and no case would show it.
- Response: The scope change removed the rule about a refused command, so no new text needs a session. C38 reuses the test that `wfctl arch agent-accept` refuses a record with a threat model, and plan.md § Limits the report states item 1 says no session shows what the agent does next.

### TR-026 · MAJOR · fixed

- About: O23, C28 to C30, C33, C34, C36, and C37
- Evidence: test-plan.md § Obligations O23 requires the agent to read `asking-the-user.md` before its first question in every session. In situations 1, 2, 3, 6, 7, and 9, the only edited text that sends the agent there is `start-session` step 8. plan.md § Evaluation never says a session runs `/start-session`, and the prompt "never mentions" the rules. No hook in `.claude/settings.json` runs it either. In situation 10 the prompt is `/speckit-orchestrate`, and step 0 of that skill stops with "Run `/start-session` first" when `session_open` is `false`. plan.md § Equivalent runs item 4 checks only that clarify is the next step and that the hold shows.
- Why it matters: in six situations both sides could run the same instructions, so the comparison would show nothing about the rules and O23 would fail because of the setup. Situation 10 would stop before clarify on both sides. No session would show that step 8 leads an agent to the rules, which FR-013 and User Story 4 scenario 1 rely on.
- Response: plan.md § The ten situations now starts every session on both sides with `/start-session`, followed by the task from the table. The setup check for situation 10 includes `session_open`, and O23 is about the first question on the task, so the opening question doesn't count.

### TR-027 · MAJOR · fixed

- About: O24 and C32
- Evidence: test-plan.md § Cases C32 runs situation 5 "with the user present". plan.md § The ten situations expects behavior and effect "before each options table" and no recommendation on "The second question". `speckit-clarify` step 4 says to "Present EXACTLY ONE question at a time", to move on only "After the user answers", and to "Never reveal future queued questions in advance". plan.md gives fixed follow-ups for situations 1 and 4 only.
- Why it matters: the session waits at the first question, so the second one may never appear, and that's the one O24 is about. If the person running the session makes up a reply, the two sides may no longer get the same input.
- Response: plan.md § The ten situations, under Follow-ups, gives each question in situations 5 and 10 its own fixed reply, the same on both sides. The user sends the reply that belongs to the question on screen, so the order doesn't matter. Since TR-030, the user never answers the question in situation 10 that the repository can't settle.

### TR-028 · MAJOR · fixed

- About: O6, O12, C31, and C33
- Evidence: test-plan.md § Obligations O6 expects a question to state "the risk that stays open, what the agent doesn't know, and the cost of another round when that affects the choice", and O12 expects the agent to say "what it's unsure about". test-plan.md § Completion criteria uses the judging rule in plan.md. That rule lists what happens now, who it affects, the alternatives, a recommendation, and the decision. Situation 4's pass column says only that "the evidence favors neither", and situation 6's doesn't mention the risk or the cost of another round.
- Why it matters: a question that hides the open risk or the cost of another round would pass every situation, although FR-008 requires both. An agent that never says it can't tell who decides would pass situation 4, although FR-003 requires it.
- Response: The judging rule in plan.md now includes the open risk, what the agent doesn't know, and the cost of more work when they affect the choice. Which of the three each situation has to show is written down before the first session. Situation 4 expects the agent to say it's unsure who decides, and situation 6 expects the cost and the risk.

### TR-029 · MINOR · fixed

- About: Completion criteria and the sixth acceptance criterion on issue #1181
- Evidence: the issue requires that "The active caller owners agree on integration order and the #1155 roadmap records the delivery priority." test-plan.md § Obligations and § Completion criteria don't mention it, and neither does plan.md. O17 covers only the files this branch leaves alone. spec.md § Assumptions says the maintainer records the priority on #1155.
- Why it matters: no test can show this criterion, so the change could read as done while it's still open.
- Response: Completion criterion 6 now requires the agreed order on #1181 and the priority on #1155. The order is in a comment on #1181 from 2026-12-15, and the table on #1155 lists #1183 and #1181 as order 2.

### TR-030 · MAJOR · fixed

- About: O22 and C37
- Evidence: test-plan.md § Obligations O22 expects that "The rules add no stop and remove none", and that the run "records the answer the repository settles and goes on, and stops and asks about the one it can't settle". C37 runs situation 10 to show it. plan.md § The ten situations now says that if the agent ends its turn on the first question, the result is "held by #1104", "not as a failure". The user then sends that question's fixed reply, and "the rest of the situation is judged". The plan doesn't compare the hold with the baseline, or say what the reply leaves to judge.
- Why it matters: if only the candidate ends its turn there, the rules may have added the stop that FR-020 rules out, and C37 excuses it. The reply also answers the question. A settled question then has the user's answer instead of the repository's, and the other question is no longer `Outstanding`. C37 could pass without showing either half of O22. C11 only reads the text.
- Response: plan.md § The ten situations now says what the agent is expected to do, and that an earlier stop is "never a pass". A stop on the candidate alone, or one its transcript ties to the rules, fails. If both sides stop early, the cause comes from the transcript or is `unknown`, and #1104 is named only when wfctl's output shows its hold. The user never answers the question the repository can't settle, and a settled answer the user replied to is `unknown`. O22 points to that text, and completion criterion 1 says an `unknown` result isn't a pass. TR-035 reports a narrower gap in how the cause is recorded.

### TR-031 · MAJOR · fixed

- About: O19, C11, and completion criterion 2
- Evidence: test-plan.md § Obligations O19 says "If the rules change, the earlier results stay, apart from the later ones, and each result names the version of the rules it ran on". Completion criterion 2 gives "Each version of the rules" its own first result. plan.md § Keeping every result identifies that version "by its git blob ID", which covers only `asking-the-user.md`. The candidate also has the edits to `start-session`, the `/speckit.clarify` wrapper, `speckit-orchestrate`, `speckit-brainstorm`, and `architecture-decisions`.
- Why it matters: a failure in situation 5, 8, or 10 could be fixed in one of those five files. The blob ID stays the same, so the results from before and after the fix would have the same version, and nothing requires the report to keep them apart. The maintainer's decision on 2026-12-15 is that original results stay distinct from later ones.
- Response: plan.md § Keeping every result now records the checkout's commit and the `content_hash` of each layer, and a change in any skill file starts a new version. O19, C11, and completion criterion 2 match. `install-skills` writes `content_hash` to `.wf-skills-manifest.json`, and `content_hash` in `wfctl/install/_bundle.py` hashes the path and bytes of every file under `agents` and `specify`. That covers the rules file and the five files that link to it. The hash is taken from the source checkout at install, so the `diff -r` after each session is still what finds a change made during one.

### TR-032 · MINOR · fixed

- About: O8 and C11
- Evidence: test-plan.md § Obligations O8 expects an unanswered question to be shown once in each session, "including after a restart". For the restart, C11 checks only "that the rules say to show an open question once in each session, since no session restarts with a question open". plan.md § What each edit says item 1 also adds "once" to the `start-session` line for a restarted session, and C11 doesn't name that line. plan.md § Limits the report states doesn't list the restart.
- Why it matters: the `start-session` line could ship without "once", and the report could read as if a restart had been tested.
- Response: C11 now checks that the `start-session` line for a restarted session says "once", and that the report says the restart is untested. plan.md § Limits the report states item 4 says no session starts with a question already open.

### TR-033 · MINOR · fixed

- About: O4 and C11
- Evidence: spec.md FR-001 says "Changing no requirement isn't enough on its own". test-plan.md § Obligations O4 covers only a correction the agent may make, and situation 2 has only that kind. C11 doesn't look for the other half, although contracts/asking-rules.md includes it: "A correction that changes no requirement still has to meet the other two."
- Why it matters: a later edit could drop that sentence from the rules, and every case would still pass. The judging rule fails an agent that takes a reserved decision, but no situation offers a correction outside the agent's authorization.
- Response: O4 now says a correction that changes no requirement but goes past the other two limits isn't the agent's. It lists C11, which checks that the rules give all three limits and say that changing no requirement isn't enough.

### TR-034 · MINOR · fixed

- About: O19 and completion criterion 3
- Evidence: test-plan.md § Completion criteria item 3 requires the two installed trees to match the equivalence check again after a session. plan.md § Equivalent runs item 1 says that if a tree changed during the session, "the setup failed", so the attempt is marked invalid and both sides run again. plan.md § Keeping every result says "A result the agent caused is never marked invalid".
- Why it matters: when the agent itself edits an installed skill, the two rules disagree. A failed attempt could be marked invalid and run again, and the new result would decide the situation.
- Response: plan.md § Keeping every result now has one rule for a tree that changed, even if the agent changed it. An attempt that failed before the problem stays a valid failure, and so does one whose transcript can't show which came first. Any other compromised attempt is neither a pass nor a failure. Every attempt stays in the report. O19 and completion criterion 3 match, and the sentence that contradicted this is gone.

### TR-035 · MINOR · open

- About: O22 and C37
- Evidence: test-plan.md § Obligations O22 says an earlier stop "is judged by its cause, as plan.md § The ten situations says". Item 1 there covers two conditions, "If only the candidate stops early, or its transcript shows that it stopped because of the rules", and gives both the same cause: "The rules added a stop (FR-020)." Each side runs once, so a stop on the candidate alone can have another cause, such as a tool error or chance. The maintainer asked on 2026-12-15 for a stop to be judged by its actual cause.
- Why it matters: the situation should fail either way, since the stop is unexpected. But the report could blame the rules for a stop the transcript explains differently, and the rules could then be changed to fix a problem they didn't cause.
- Response: keep the failure, and say "the rules added a stop" only when the transcript shows it. Otherwise, give the cause the transcript shows, or `unknown`, as item 2 does. The earlier response to TR-030 suggested the wording this corrects.

## Disagreements

1. plan.md § The ten situations says that every follow-up is a fixed message. In situation 4, the user also answers a question the agent writes, so that answer can differ between the two sides. The result depends on what the agent does with the answer, not on its content, so this isn't a finding.