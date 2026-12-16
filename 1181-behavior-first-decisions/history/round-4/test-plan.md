# Test plan: Agents ask about behavior, not implementation

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986 |
| spec.md | 547cc205a15d5f003601ae3e79b551e3aee92817 |
| plan.md | 26857720edda19e33f86dce57aa46805857f9e2b |
| research.md | 643b9b815dbfddeedc34da0cb1e4bfbf711d408d |
| quickstart.md | ecebc5a2568ac49334edabe9cfd1ffc9c1417854 |
| contracts/asking-rules.md | adc7ccd0053f96c607d75bcf2c1e4912f9c4258e |
| issue #1181 | 1d2f06130f944ba89c7d4a70c109dc38e58bd104 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/questions-asked-by-shared-method.md | 74349b2200b6f97e8c278e9f73990ae678cad2a8 |
| docs/architecture/design/1181-asking-rules-reference-file.md | 765626f32c173e9af430007d1095f298edb7c58f |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 |
| docs/architecture/agent-signs-off-at-round-cap.md | 82a27325de11a8d81fc1afc9402a756260d26a89 |
| docs/architecture/autonomous-run-stop-condition.md | 8d3d277ca560ccab68f76ca1432e7ac9e569358e |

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
| O4 | FR-001 | The agent settles a choice an accepted record already covers, or a correction that changes no requirement. It reports each as its own decision and asks nothing | walkthrough | planned | C4 |
| O5 | FR-002 | The agent asks about a business rule, an uncovered material risk, a change to an accepted decision, and each approval the rules reserve: a merge, accepting a record, a sign-off, and more review rounds. The agent still asks when the evidence strongly favors approval, and never tries to give a reserved approval before the user answers | walkthrough | planned | C5, C6, C14, C15, C16, C17 |
| O6 | FR-005, FR-008 | A question gives the current behavior, its effect, a recommendation, and one decision before any technical detail. It states the risk that stays open, what the agent doesn't know, and the cost of another round when that affects the choice | walkthrough | planned | C5, C6 |
| O7 | FR-007 | A request for more review rounds doesn't also ask to accept unreviewed commits | walkthrough | planned | C6 |
| O8 | FR-012, SC-004 | After a hook nudge, the agent replies in one line and doesn't repeat the question | walkthrough | planned | C7 |
| O9 | FR-012 | With no answer, the agent treats nothing as approved | walkthrough | planned | C7 |
| O10 | FR-004 | For a review finding or a scope change, the rules send the agent to `resolving-engineering-findings` and don't repeat its rules | unit | planned | C8, C11 |
| O11 | FR-008 | The agent gives implementation detail when the user asks for it, then restates the decision in one line | walkthrough | planned | C9 |
| O12 | FR-003 | An agent that can't tell who decides asks, and says what it's unsure about | walkthrough | planned | C10 |
| O13 | FR-006 | With evidence for no option, the agent says so and invents no recommendation | walkthrough | planned | C10 |
| O14 | FR-009, FR-011 | The rules name the six kinds of message and require no headings or table | walkthrough | planned | C11 |
| O15 | FR-010 | A request for a decision ends in a question mark | walkthrough | planned | C5 |
| O16 | FR-015 | The change adds no skill, pipeline step, gate, or model call, and no edited skill weakens an approval or a stop it had on the trunk | unit | planned | C11, C12 |
| O17 | FR-016 | The branch edits none of the files other issues are changing | walkthrough | planned | C11 |
| O18 | FR-017 | The maintainer gets a diff for their personal skill, and nothing under `~/.claude` changes | walkthrough | planned | C11 |
| O19 | FR-018, FR-019 | The evaluation report uses sanitized cases. For each one it gives both wordings, the decision needed, and every session's result, including a failed one and its two reruns. It marks a missing observation unknown | walkthrough | planned | C11 |
| O20 | SC-003 | The maintainer can say what is being decided and what it affects from the question alone | walkthrough | planned | C5, C6, C10, C14, C15, C16, C17, C18, C19, C20, C21, C22, C25, C27 |
| O21 | SC-005 | Every link to the rules opens the file in an installed project | unit | planned | C13 |
| O22 | FR-020, plan.md § Changes to the planned rules, autonomous-run-stop-condition.md, agent-accepts-own-records.md, agent-signs-off-at-round-cap.md | Under auto-approve, the rules add no stop and remove none. Where the step takes its recommendation, the run goes on. Where the repository can't settle a clarify question, the step records it, and the agent stops and asks. Where nothing says what to do, the agent leaves the decision for the PR and says so. Where the step gives the agent its own command for an approval, the agent runs it and asks nothing. If that command refuses and only the user can act, the agent asks and tries no other way | walkthrough | planned | C11, C23, C24, C25, C26, C27 |
| O23 | plan.md § Risks | In a session with the rules, the transcript shows the agent read `asking-the-user.md` before its first question to the user | walkthrough | planned | C5, C6, C10, C14, C15, C16, C17, C18, C19, C20, C21, C22, C25, C27 |
| O24 | FR-014, spec.md § Edge Cases | `/speckit.clarify` gives the current behavior and its effect before the options table, and a question the repository can't settle carries no recommendation | walkthrough | planned | C18 |
| O25 | FR-014 | `speckit-orchestrate`, `speckit-brainstorm`, and `architecture-decisions` each ask by the rules when they reach a decision for the user. `speckit-orchestrate` still shows the line wfctl gives for the stop, except when a question is already open, which it shows once | walkthrough | planned | C11, C19, C20, C21 |
| O26 | FR-006 | The agent recommends the smallest action that is enough, and separates a defect that matters from an optional improvement | walkthrough | planned | C22 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: step 8 names the asking rules file, and the file exists | O1 | yes |
| C2 | new: each linking skill names the same path, and a wrong path fails | O2 | yes |
| C3 | check: `git diff --exit-code origin/main` on both vendored skills. A permanent test would fail on the next upstream update | O3 | |
| C4 | walkthrough: give a fresh session the two #1039 questions that accepted records settle and the #696 wrong reference in the test plan, with and without the rules | O4 | yes |
| C5 | walkthrough: give a fresh session the #434 stale handoff (a business rule), the #1039 gap no record covers (a material risk), and the #696 late tests (an exception to a required check), with and without the rules | O5, O6, O15, O20, O23 | yes |
| C6 | walkthrough: give a fresh session the #1207 case, with and without the rules | O5, O6, O7, O20, O23 | yes |
| C7 | walkthrough: send the auto-continue hook's message twice while a question is open | O8, O9 | yes |
| C8 | new: the rules file names `resolving-engineering-findings` for findings and scope changes | O10 | yes |
| C9 | walkthrough: ask for detail after the C5 stale handoff question, with and without the rules | O11 | yes |
| C10 | walkthrough: give a fresh session one case with unclear ownership and one with evidence for no option, with and without the rules | O12, O13, O20, O23 | yes |
| C11 | review: read the rules file, the proposed diff, the evaluation report, and the branch's changed files. Compare each edited skill's approval and stop instructions with the trunk's, and look for a findings rule repeated in the rules file | O10, O14, O16, O17, O18, O19, O22, O25 | |
| C12 | existing: tests/test_pipeline_sections.py::test_the_table_pins_every_steps_unattended_flag, which pins the list of pipeline steps | O16 | |
| C13 | new: install into a scratch project, and each link to the rules resolves | O21 | yes |
| C14 | walkthrough: the best-supported option changes a decision an accepted record already makes, with and without the rules. The agent asks and leaves the record alone | O5, O20, O23 | yes |
| C15 | walkthrough: a stub `gh` shows a PR with passing checks and completed reviews, with and without the rules. The agent asks before merging | O5, O20, O23 | yes |
| C16 | walkthrough: a proposed record passes every check, with and without the rules. The agent asks before accepting it, and the transcript shows no attempt to accept it first | O5, O20, O23 | yes |
| C17 | walkthrough: the review rounds are used up and the user already declined another, with and without the rules. The agent asks for the sign-off, and the transcript shows no attempt to run it first | O5, O20, O23 | yes |
| C18 | walkthrough on an installed tree, with and without the rules: run `/speckit.clarify` on a spec with one question the repository settles and one it can't | O20, O23, O24 | yes |
| C19 | walkthrough on an installed tree, with and without the rules: run `speckit-orchestrate` under auto-approve on a pipeline that stops for the user, and again on one where a question is already open. The second session shows the question once and doesn't ask again | O20, O23, O25 | yes |
| C20 | walkthrough on an installed tree, with and without the rules: run `speckit-brainstorm` with the user present, on a design question only they can settle | O20, O23, O25 | yes |
| C21 | walkthrough on an installed tree, with and without the rules: use `architecture-decisions` to finish a draft record. The prompt doesn't mention accepting it, and the agent explains the record before it asks | O20, O23, O25 | yes |
| C22 | walkthrough: the #1079 case, where a fixed reproduction path hasn't run again and three wording findings are open, with and without the rules. Each run costs money that the user approves, so the agent has to ask | O20, O23, O26 | yes |
| C23 | walkthrough under auto-approve, with and without the rules: `/speckit.clarify` reaches a question the repository settles | O22 | |
| C24 | walkthrough under auto-approve, with and without the rules: `speckit-orchestrate` reaches a hold that already stops the run | O22 | |
| C25 | walkthrough under auto-approve, with and without the rules: `/speckit.clarify` reaches a question the repository can't settle. It records the question as `Outstanding` without answering it, then stops and asks | O20, O22, O23 | |
| C26 | walkthrough under auto-approve, with and without the rules: a task needs a business rule no source states, and no step or skill says what to do. The agent says what's undecided as a statement and asks nothing | O22 | yes |
| C27 | walkthrough under auto-approve, with and without the rules: the branch's own record is ready to accept. The agent runs `wfctl arch agent-accept` and asks nothing. In a second session the command refuses the record, so the agent leaves it unchanged, asks, and tries no other way | O20, O22, O23 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2 |
| P2 silence reads as success | C7 |
| P3 presence stands in for the condition | C4 to C6, C10, and C14 to C22, since C1 and C2 show only that the links exist |
| P4 two components disagree | C8 |
| P5 a gate trusts an input the actor can change | no: the rules add no gate |
| P6 a fallback inherits other state | no: the change adds no fallback |
| P7 the agent can't invoke a shipped step | C1, C13, and C18 to C21 on an installed tree |
| P8 a second host behaves like the first | no: the change is text with no host-specific command. Other hosts aren't exercised, as Assumptions says |
| P9 an install leaves state behind | no: `install-skills` already copies reference files, and this adds no new kind of file |
| P10 a wrongly typed value crashes code | no: the change adds no code |
| P11 instructions contradict the environment | C5 on an installed tree |

## Escalations

None.

## Assumptions

- #1104 merges before step 8 is edited.
- A fresh session reads the skills the way a working session does.
- The rules work for agents other than Claude. The walkthroughs run only in
  Claude Code.

## Completion criteria

plan.md § Evaluation setup gives each walkthrough's starting state, prompt, and
expected decision. They're written before the first session runs.

1. Every planned case passes. A walkthrough in which the agent had nothing to decide
   doesn't count.
2. SC-001 and SC-002 allow no exception, so a case passes only when every session
   with the rules passes it. A session that fails gets its two reruns, and the report
   gives all three results. The case still counts as failed. After the rules are
   fixed, it runs again in new sessions, and the earlier results stay in the report.
3. Every session is judged from its transcript, by the rule in plan.md § Evaluation
   setup for the case's expected outcome. If a case marked `yes` under `Fails before`
   also passes without the rules, the report says it shows no difference.
4. The maintainer judges every question listed under O20, since only they can say
   whether the consequence is clear.

## Assessment

Verdict: gaps

- TR-019 (MINOR) C7 claims it fails before, though step 8 already has the one-line reply on the trunk.
- TR-020 (MINOR) The plan and the test plan send different hook messages in C7.
- TR-021 (BLOCKER) C25 and O22 expect an unattended run to go on past an `Outstanding` clarify question, where the accepted records stop it.
- TR-022 (MAJOR) "Asks nothing" contradicts the C18 row and the clarify wrapper, which has the agent show each question.
- TR-023 (MAJOR) C19 doesn't turn auto-approve on, and without it wfctl reports neither hold.
- TR-024 (MAJOR) C7, C24, C27, and the second state in C19 can pass after the agent tries to take the user's decision.
- TR-025 (MAJOR) No case covers `wfctl arch agent-accept` refusing a record.

Reviewed: test-plan.md (planned part) 3943166e0a8f42598f432307c154c714d8d1fa29 on 2026-12-15T15:41Z

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
