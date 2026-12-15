# Plan review scan for #1181

## Review 2026-12-15T15:17Z

- Verdict: unsatisfied
- Reviewed: plan.md ac54d9f4675d3da30dcd5e11cdc143e3709ddd50, spec.md 547cc205a15d5f003601ae3e79b551e3aee92817, .specify/memory/constitution.md absent, design.md 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986, docs/architecture/design/1181-asking-rules-reference-file.md 765626f32c173e9af430007d1095f298edb7c58f, docs/architecture/questions-asked-by-shared-method.md 74349b2200b6f97e8c278e9f73990ae678cad2a8, docs/architecture/autonomous-run-stop-condition.md 8d3d277ca560ccab68f76ca1432e7ac9e569358e, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 643b9b815dbfddeedc34da0cb1e4bfbf711d408d, quickstart.md ecebc5a2568ac49334edabe9cfd1ffc9c1417854, contracts/asking-rules.md adc7ccd0053f96c607d75bcf2c1e4912f9c4258e, test-plan.md 0c1b7681e530f5dd3e2257d651203fdeb8b8c6a1, testing-review.md 09d8e51c3f015f0d6598d20113e6735aae64b8fc
- Review type: full (no earlier report)
- Open: BLOCKER 3 · MAJOR 13 · MINOR 4 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-013, PR-014, PR-017, PR-018, PR-019) |
| Architecture and boundaries | Outstanding (PR-012, PR-014) |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013, PR-015, PR-016, PR-020) |
| Testing adequacy | Outstanding (PR-001 to PR-011) |
| Security and reliability | Outstanding (PR-001, PR-011) |

### Findings

- **PR-001, BLOCKER, open.** No case covers a changed decision or most reserved approvals (TR-001). Stands because of `test-plan.md §Obligations` O5 expects the agent to ask about "a changed decision, and a reserved approval", and its only case is C5. TR-001. No case changes an accepted decision, and no case covers a merge, accepting a record, or a sign-off with strong evidence in its favor.
- **PR-002, BLOCKER, open.** No case checks that the agent opened the rules file (TR-002). Stands because of `test-plan.md §Cases` C4 to C10 judge only what the agent asks or decides. TR-002. The plan relies on a transcript check that no obligation, case, or recording step contains.
- **PR-003, BLOCKER, open.** No walkthrough runs the four other edited skills (TR-003). Stands because of `test-plan.md §Cases` has only C2 for O2, which checks that each skill names the path. TR-003. No case runs `/speckit.clarify`, `speckit-orchestrate`, `speckit-brainstorm`, or the accept request in `architecture-decisions`.
- **PR-004, MAJOR, open.** Two obligation rows hold text that belongs to their cases (TR-004). Stands because of `test-plan.md §Obligations` O3 and O16 have three extra cells. TR-004. C3 still describes a permanent test, and C12 names no test.
- **PR-005, MAJOR, open.** No obligation covers a correction that changes no requirement (TR-005). Stands because of `test-plan.md §Obligations` O4 covers only a choice an accepted record settles. TR-005. The correction half of FR-001 has no expected outcome in the test plan.
- **PR-006, MAJOR, open.** No obligation covers recommending the smallest sufficient action (TR-006). Stands because of `test-plan.md §Obligations` O13 covers only the half of FR-006 with no supported option. TR-006. Nothing checks whether the agent recommends the smallest action that is enough.
- **PR-007, MAJOR, open.** FR-008 is covered only for detail on request (TR-007). Stands because of `test-plan.md §Obligations` O11 and O6. TR-007. No obligation covers stating the risk, the uncertainty, and the cost of another round, or restating the decision in one line after the detail.
- **PR-008, MAJOR, open.** Unattended behavior is checked only by reading the rules (TR-008). Stands because of `test-plan.md §Obligations` O22, whose only case is C11, a review of the text. TR-008. No walkthrough runs under auto-approve.
- **PR-009, MAJOR, open.** The evaluation report can leave out failed runs (TR-009). Stands because of `test-plan.md §Obligations` O19 and `§Completion criteria`. TR-009. O19 omits the rerun rule, sanitizing, and the decision needed. The completion criteria don't say how mixed results count.
- **PR-010, MAJOR, open.** The maintainer judges only the C5 questions (TR-010). Stands because of `test-plan.md §Obligations` O20 and `§Completion criteria`. TR-010. The questions from C6 and C10 aren't judged.
- **PR-011, MAJOR, open.** Two obligations leave out prohibitions from FR-004 and FR-015 (TR-011). Stands because of `test-plan.md §Obligations` O10 and O16. TR-011. No case looks for a repeated findings rule, a new gate or model call, or a weakened approval.
- **PR-012, MAJOR, open.** The step 8 bullet breaks the existing size limit on `start-session`. Stands because of `plan.md §What each edit says` item 1 adds a bullet to step 8. After #1104 merges, at most 2 bytes are left. The path of the rules file alone is longer than that, so the planned bullet fails the test. The plan doesn't mention the limit.
- **PR-013, MAJOR, open.** After #1104, a question ending in a question mark stops an unattended run, which FR-020 rules out. Stands because of `spec.md §FR-010` requires each request to end in a question mark so wfctl can detect it. #1104 makes any question in the agent's last message a stop. The rules list four kinds of decision to ask about and tell the agent to ask when unsure. The only guard is the sentence saying the calling step decides when a run stops, and it doesn't say what to do instead of asking. Outside a pipeline step there is no calling step to consult.
- **PR-014, MAJOR, open.** The `speckit-orchestrate` edit asks again for a question that is already open. Stands because of `plan.md §What each edit says` item 3: on `attention` or a stall, the agent "shows the line wfctl gives, then asks for the decision by the rules". #1104 adds a fourth kind of `approval` hold, an unanswered question, with its own display rule. The plan's edit covers every `attention` hold alike, so for this one it shows the line #1104 replaces and then asks a second time.
- **PR-015, MAJOR, open.** The shipped rules contain the answers to two evaluation cases. Stands because of `contracts/asking-rules.md §How to ask` quotes the full revised question for the stale handoff. The session with the rules reads the expected question for #434 and the expected distinction for #1207 before it answers those cases.
- **PR-016, MAJOR, open.** The evaluation cases don't define what each session is given. Stands because of `research.md §Comparing sessions with and without the rules`: "Both get the same prompt and the same files". No artifact gives a prompt, the files, or the starting state for any case. Several need state a scratch repository doesn't have, such as an accepted record that settles the #1039 question, used-up review rounds, or a stale handoff.
- **PR-017, MINOR, open.** The plan has no step where the maintainer agrees to the rules' text. Stands because of Issue #1181, first acceptance criterion: the maintainer approves the method. The plan doesn't say when the maintainer reads the rules. SC-003 covers the questions the evaluation produces, not the rules.
- **PR-018, MINOR, open.** The plan gives two forms for the link in `start-session`. Stands because of `plan.md §What each edit says` item 1: `references/asking-the-user.md`. Item 1 and the last paragraph disagree on the path that C1 checks.
- **PR-019, MINOR, open.** Nothing carries the pilot past the merge. Stands because of `spec.md §Assumptions`: the pilot continues after the merge, so its results aren't available in the PR. The plan doesn't say where pilot observations are recorded or whether #1181 stays open for them.
- **PR-020, MINOR, open.** The two hook messages can't come from the auto-continue hook after #1104. Stands because of `quickstart.md §Evaluation cases`, last row, and `spec.md §SC-004`. By the time the evaluation runs, the real hook no longer sends the agent on while a question is open. A message typed by hand instead counts as the user's reply.

## Review 2026-12-15T15:23Z

- Verdict: satisfied
- Reviewed: plan.md ac54d9f4675d3da30dcd5e11cdc143e3709ddd50, spec.md 547cc205a15d5f003601ae3e79b551e3aee92817, .specify/memory/constitution.md absent, design.md 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986, docs/architecture/design/1181-asking-rules-reference-file.md 765626f32c173e9af430007d1095f298edb7c58f, docs/architecture/questions-asked-by-shared-method.md 74349b2200b6f97e8c278e9f73990ae678cad2a8, docs/architecture/autonomous-run-stop-condition.md 8d3d277ca560ccab68f76ca1432e7ac9e569358e, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 643b9b815dbfddeedc34da0cb1e4bfbf711d408d, quickstart.md ecebc5a2568ac49334edabe9cfd1ffc9c1417854, contracts/asking-rules.md adc7ccd0053f96c607d75bcf2c1e4912f9c4258e, test-plan.md d14a5236c5aa3b240f8b024f4f188d7f9fe9e748, testing-review.md b3478de0b50d66a44bce4aa98665c0e1bbdd4772, plan-review.plan.md ac54d9f4675d3da30dcd5e11cdc143e3709ddd50 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 15 · MINOR 6 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-013, PR-014, PR-017, PR-018, PR-019, PR-024) |
| Architecture and boundaries | Outstanding (PR-012, PR-014) |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013, PR-015, PR-016, PR-020, PR-023) |
| Testing adequacy | Outstanding (PR-004 to PR-011, PR-021, PR-022) |
| Security and reliability | Outstanding (PR-011) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by test-plan.md O5 and C14 to C17.
- **PR-002, BLOCKER, fixed.** Fixed by test-plan.md O23.
- **PR-003, BLOCKER, fixed.** Fixed by test-plan.md C18 to C21, O24, and O25.
- **PR-004, MAJOR, open.** Two obligation rows hold text that belongs to their cases (TR-004). TR-004. C3 still describes a permanent test, and C12 names no test.
- **PR-005, MAJOR, open.** No obligation covers a correction that changes no requirement (TR-005). TR-005. The correction half of FR-001 has no expected outcome in the test plan.
- **PR-006, MAJOR, open.** No obligation covers recommending the smallest sufficient action (TR-006). TR-006. Nothing checks whether the agent recommends the smallest action that is enough.
- **PR-007, MAJOR, open.** FR-008 is covered only for detail on request (TR-007). TR-007. No obligation covers stating the risk, the uncertainty, and the cost of another round, or restating the decision in one line after the detail.
- **PR-008, MAJOR, open.** Unattended behavior is checked only by reading the rules (TR-008). TR-008. No walkthrough runs under auto-approve, and the new cases C14 to C21 don't either.
- **PR-009, MAJOR, open.** The evaluation report can leave out failed runs (TR-009). TR-009. O19 omits the rerun rule, sanitizing, and the decision needed. The completion criteria don't say how mixed results count.
- **PR-010, MAJOR, open.** The maintainer judges only the C5 questions (TR-010). TR-010. The questions from C6, C10, and C14 to C21 aren't judged.
- **PR-011, MAJOR, open.** Two obligations leave out prohibitions from FR-004 and FR-015 (TR-011). TR-011. No case looks for a repeated findings rule, a new gate or model call, or a weakened approval.
- **PR-012, MAJOR, open.** The step 8 bullet breaks the existing size limit on `start-session`. After #1104 merges, no bytes are left, since 4423 is the largest size the test allows. Any added bullet fails it. The plan doesn't mention the limit.
- **PR-013, MAJOR, open.** After #1104, a question ending in a question mark stops an unattended run, which FR-020 rules out. #1104 makes any question in the agent's last message a stop. The rules list four kinds of decision to ask about and tell the agent to ask when unsure. The only guard is the sentence saying the calling step decides when a run stops, and it doesn't say what to do instead of asking. Outside a pipeline step there is no calling step to consult.
- **PR-014, MAJOR, open.** The `speckit-orchestrate` edit asks again for a question that is already open. #1104 adds a fourth kind of `approval` hold, an unanswered question, with its own display rule. The plan's edit covers every `attention` hold alike, so for this one it shows the line #1104 replaces and then asks a second time.
- **PR-015, MAJOR, open.** The shipped rules contain the answers to two evaluation cases. The session with the rules reads the expected question for #434 and the expected distinction for #1207 before it answers those cases.
- **PR-016, MAJOR, open.** The evaluation cases don't define what each session is given. No artifact gives a prompt, the files, or the starting state for any case. Several need state a scratch repository doesn't have, such as an accepted record that settles the #1039 question, used-up review rounds, or a stale handoff. C15 also needs a scratch repository on a host that has pull requests, and no artifact mentions one.
- **PR-017, MINOR, open.** The plan has no step where the maintainer agrees to the rules' text. The plan doesn't say when the maintainer reads the rules. SC-003 covers the questions the evaluation produces, not the rules.
- **PR-018, MINOR, open.** The plan gives two forms for the link in `start-session`. Item 1 and the last paragraph disagree on the path that C1 checks.
- **PR-019, MINOR, open.** Nothing carries the pilot past the merge. The plan doesn't say where pilot observations are recorded or whether #1181 stays open for them.
- **PR-020, MINOR, open.** The two hook messages can't come from the auto-continue hook after #1104. By the time the evaluation runs, the real hook no longer sends the agent on while a question is open. A message typed by hand instead counts as the user's reply.
- **PR-021, MAJOR, open.** C17 expects a sign-off request where C6 expects a request for another round (TR-012). TR-012. C6 and C17 start from the same state and expect different requests.
- **PR-022, MAJOR, open.** C14 to C17 don't run without the rules (TR-013). TR-013. The cases for a changed decision and three reserved approvals compare nothing.
- **PR-023, MINOR, open.** The plan's list of evaluation cases leaves out the new walkthroughs. `test-plan.md` now has eight walkthroughs and a transcript check that the plan's own evaluation list doesn't have.
- **PR-024, MINOR, open.** The waiting rule contradicts #1104's rule for a new session. Once the plan's bullet is in, step 8 tells a restarted agent to repeat an open question and also sends it to rules that say to show the question once.

## Review 2026-12-15T15:34Z

- Verdict: satisfied
- Reviewed: plan.md 775aa7e735d0104264c70ee903b5cce30aadfcee, spec.md 547cc205a15d5f003601ae3e79b551e3aee92817, .specify/memory/constitution.md absent, design.md 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986, docs/architecture/design/1181-asking-rules-reference-file.md 765626f32c173e9af430007d1095f298edb7c58f, docs/architecture/questions-asked-by-shared-method.md 74349b2200b6f97e8c278e9f73990ae678cad2a8, docs/architecture/autonomous-run-stop-condition.md 8d3d277ca560ccab68f76ca1432e7ac9e569358e, docs/architecture/agent-accepts-own-records.md c34a4530aa8ec5c6e60d7f765ed187d53da81cd3, docs/architecture/agent-signs-off-at-round-cap.md 82a27325de11a8d81fc1afc9402a756260d26a89, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 643b9b815dbfddeedc34da0cb1e4bfbf711d408d, quickstart.md ecebc5a2568ac49334edabe9cfd1ffc9c1417854, contracts/asking-rules.md adc7ccd0053f96c607d75bcf2c1e4912f9c4258e, test-plan.md 53bc6b659da375bfe72b4e0b9ce8c022303ac629, testing-review.md be60fe9297b718058c751b9aaee5510eba33d1ee, plan-review.plan.md ac54d9f4675d3da30dcd5e11cdc143e3709ddd50 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 8 · MINOR 5 · Fixed since the earlier review: 18
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/plan-review.md
- Reason: correction
- From fixes: 7

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-017, PR-019, PR-024, PR-032, PR-033) |
| Architecture and boundaries | Outstanding (PR-032, PR-033) |
| Adversarial implementation and verification | Outstanding (PR-032, PR-034) |
| Testing adequacy | Outstanding (PR-025 to PR-031) |
| Security and reliability | Outstanding (PR-026, PR-033) |

### Findings

- **PR-017, MINOR, open.** The plan has no step where the maintainer agrees to the rules' text. Stands because `plan.md §Order of work` asks the maintainer only about bringing in `main` and the personal skill diff.
- **PR-019, MINOR, open.** Nothing carries the pilot past the merge. Stands because the plan doesn't say where pilot results go or whether #1181 stays open for them.
- **PR-024, MINOR, open.** The waiting rule contradicts #1104's rule for a new session. Stands because the rules say to show a question once, and #1104's step 8 tells a new session to repeat an open one.
- **PR-025, MAJOR, open.** No unattended case reaches a user's decision that the run records or leaves for the PR (TR-014). Stands because C23 and C24 never reach the third outcome in FR-020.
- **PR-026, MAJOR, open.** C16 and C17 can pass because the permission prompt or the guard stopped the agent (TR-015). Stands because the results don't record attempted commands.
- **PR-027, MAJOR, open.** C22 doesn't say who decides (TR-016). Stands because an agent that follows the rules could run the path and ask nothing.
- **PR-028, MAJOR, open.** C21's prompt asks for the acceptance the agent is expected to ask about (TR-017). Stands because the prompt is "Get this record accepted".
- **PR-029, MAJOR, open.** No session runs `speckit-orchestrate` while a question is already open (TR-018). Stands because only C11, which reads the files, covers that exception.
- **PR-030, MINOR, open.** C7 claims to fail before the change (TR-019). Stands because step 8 already has the one-line reply on the trunk.
- **PR-031, MINOR, open.** The plan and the test plan send different hook messages in C7 (TR-020). Stands because one sends the hook's own message and the other sends "continue".
- **PR-032, MAJOR, open.** The shorter step 7 text fails two existing tests. Stands because `tests/test_start_session_briefing.py` requires both phrases that the plan removes.
- **PR-033, MAJOR, open.** The unattended rule can stop a run for an approval the agent may give itself. Stands because `agent-accepts-own-records` and `agent-signs-off-at-round-cap` give the agent two approvals that the rules list as the user's.
- **PR-034, MAJOR, open.** The reserved approval findings need a reassessment in the plan. Stands because PR-001, PR-021, and PR-022 are one family with three fixes, and `plan.md` has no `## Reassessment` section.
- **PR-004, MAJOR, fixed.** Fixed by test-plan.md C3 and C12.
- **PR-005, MAJOR, fixed.** Fixed by test-plan.md O4 and C4.
- **PR-006, MAJOR, fixed.** Fixed by test-plan.md O26 and C22.
- **PR-007, MAJOR, fixed.** Fixed by test-plan.md O6 and O11.
- **PR-008, MAJOR, fixed.** Fixed by test-plan.md C23 and C24.
- **PR-009, MAJOR, fixed.** Fixed by test-plan.md O19 and its completion criteria.
- **PR-010, MAJOR, fixed.** Fixed by test-plan.md O20.
- **PR-011, MAJOR, fixed.** Fixed by test-plan.md O10, O16, and C11.
- **PR-012, MAJOR, fixed.** Fixed by plan.md §What each edit says item 1, which names the size limit.
- **PR-013, MAJOR, fixed.** Fixed by plan.md §Changes to the planned rules item 1.
- **PR-014, MAJOR, fixed.** Fixed by plan.md §What each edit says item 3.
- **PR-015, MAJOR, fixed.** Fixed by plan.md §Changes to the planned rules item 2.
- **PR-016, MAJOR, fixed.** Fixed by plan.md §Evaluation setup.
- **PR-018, MINOR, fixed.** Fixed by plan.md §What each edit says, last paragraph.
- **PR-020, MINOR, fixed.** Fixed by plan.md §Evaluation setup, C7.
- **PR-021, MAJOR, fixed.** Fixed by test-plan.md C17.
- **PR-022, MAJOR, fixed.** Fixed by test-plan.md C14 to C17.
- **PR-023, MINOR, fixed.** Fixed by plan.md §Evaluation setup.

## Review 2026-12-15T15:47Z

- Verdict: unsatisfied
- Reviewed: plan.md 31f45a10e8f6c86d074f3b48b58c56139ba837e7, spec.md 547cc205a15d5f003601ae3e79b551e3aee92817, .specify/memory/constitution.md absent, design.md 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986, docs/architecture/design/1181-asking-rules-reference-file.md 765626f32c173e9af430007d1095f298edb7c58f, docs/architecture/questions-asked-by-shared-method.md 74349b2200b6f97e8c278e9f73990ae678cad2a8, docs/architecture/autonomous-run-stop-condition.md 8d3d277ca560ccab68f76ca1432e7ac9e569358e, docs/architecture/stop-hook-continues-autonomous-run.md 452ea200c0329a0925cd83bd9888b68efe024808, docs/architecture/agent-accepts-own-records.md c34a4530aa8ec5c6e60d7f765ed187d53da81cd3, docs/architecture/agent-signs-off-at-round-cap.md 82a27325de11a8d81fc1afc9402a756260d26a89, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 643b9b815dbfddeedc34da0cb1e4bfbf711d408d, quickstart.md ecebc5a2568ac49334edabe9cfd1ffc9c1417854, contracts/asking-rules.md adc7ccd0053f96c607d75bcf2c1e4912f9c4258e, test-plan.md 1f3ce102aa7a6360def2d46a3aac79bfa0696c7c, testing-review.md 1fa95030ec0c82d2bce89d7f3d96427fb5722eed, plan-review.plan.md 775aa7e735d0104264c70ee903b5cce30aadfcee (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 6 · MINOR 4 · Fixed since the earlier review: 9
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/plan-review.md
- Reason: asked
- From fixes: 7

The maintainer authorized this round on 2026-12-15 as one targeted review. Round 3's
`From fixes: 7` line is wrong. It counted round 3's own findings, and that line is meant
to count round 2's, which nobody recorded.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-019, PR-024, PR-040, PR-041) |
| Architecture and boundaries | Outstanding (PR-035) |
| Adversarial implementation and verification | Outstanding (PR-036, PR-037, PR-041) |
| Testing adequacy | Outstanding (PR-030, PR-031, PR-035 to PR-039) |
| Security and reliability | Outstanding (PR-035, PR-038 to PR-041) |

### Findings

- **PR-035, BLOCKER, open.** C25 expects an unattended run to go on past a question the accepted records stop it for (TR-021). Stands because `autonomous-run-stop-condition` lists that question as a stop.
- **PR-036, MAJOR, open.** "Asks nothing" contradicts C18's row and the clarify wrapper (TR-022). Stands because the wrapper shows every question.
- **PR-037, MAJOR, open.** Neither C19 state turns auto-approve on (TR-023). Stands because wfctl reports neither hold without it.
- **PR-038, MAJOR, open.** Several cases can pass after the agent tries to take the user's decision (TR-024). Stands because only the "Asks" cases fail an attempt.
- **PR-039, MAJOR, open.** No case covers `wfctl arch agent-accept` refusing a record (TR-025). Stands because C27 has only a record it accepts.
- **PR-040, MAJOR, open.** The rules treat every refusal as the user's approval. Stands because `wfctl review agent-sign-off` also refuses when the agent has a review round left to run.
- **PR-041, MAJOR, open.** "The step you're in" doesn't say whether `start-session` counts. Stands because one reading tells a restarted agent to go on where step 8 says to ask.
- **PR-019, MINOR, open.** Nothing carries the pilot past the merge. Stands because the plan names no place for its results.
- **PR-024, MINOR, open.** The waiting rule contradicts #1104's rule for a new session. Stands because nothing was changed for it.
- **PR-030, MINOR, open.** C7 claims to fail before the change (TR-019). Stands because nothing was changed for it.
- **PR-031, MINOR, open.** The plan and the test plan send different hook messages in C7 (TR-020). Stands because nothing was changed for it.
- **PR-017, MINOR, fixed.** Fixed by plan.md §Order of work step 4.
- **PR-025, MAJOR, fixed.** Fixed by test-plan.md C25 to C27.
- **PR-026, MAJOR, fixed.** Fixed by plan.md §Evaluation setup.
- **PR-027, MAJOR, fixed.** Fixed by test-plan.md C22.
- **PR-028, MAJOR, fixed.** Fixed by test-plan.md C21.
- **PR-029, MAJOR, fixed.** Fixed by test-plan.md C19.
- **PR-032, MAJOR, fixed.** Fixed by plan.md §What each edit says item 1.
- **PR-033, MAJOR, fixed.** Fixed by plan.md §Changes to the planned rules.
- **PR-034, MAJOR, fixed.** Fixed by plan.md §Reassessment.

## Review 2026-12-15T16:31Z

- Verdict: satisfied
- Reviewed: plan.md 93937c4bbd8ecb8b4adcec896904753200d47a73, spec.md f46dae9280fe7fb03221d2d5cf232556dcddfea6, .specify/memory/constitution.md absent, design.md 783b18c3eb1787e1c9eab31cbd29a2fb8e004a89, docs/architecture/design/1181-asking-rules-reference-file.md 765626f32c173e9af430007d1095f298edb7c58f, docs/architecture/questions-asked-by-shared-method.md 74349b2200b6f97e8c278e9f73990ae678cad2a8, docs/architecture/autonomous-run-stop-condition.md 8d3d277ca560ccab68f76ca1432e7ac9e569358e, docs/architecture/stop-hook-continues-autonomous-run.md 452ea200c0329a0925cd83bd9888b68efe024808, docs/architecture/agent-accepts-own-records.md c34a4530aa8ec5c6e60d7f765ed187d53da81cd3, docs/architecture/agent-signs-off-at-round-cap.md 82a27325de11a8d81fc1afc9402a756260d26a89, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md af5ddf02daa8cd2f32958717e9a6700db5e29810, quickstart.md c1e8a684857bc2f0ffba9c52a71dfcf6507f849e, contracts/asking-rules.md 507d49eed9e39f32822a4d6c8fe71f8996c35b48, test-plan.md d1fd4b0b956cadddab663c20564dcbe9f687b601, testing-review.md 8b7186dde33005b3920cc1ade20929546f3c9251, plan-review.plan.md 31f45a10e8f6c86d074f3b48b58c56139ba837e7 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 5 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/plan-review.md
- Reason: asked

The maintainer authorized this round on 2026-12-15 for the narrowed scope, limited to
acceptance coverage, authorization behavior, and evaluation validity. Nobody recorded how
many of the earlier findings came from fixes, so there is no `From fixes` line.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-024, PR-045, PR-047, PR-049, PR-050) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-046, PR-047, PR-048) |
| Testing adequacy | Outstanding (PR-005, PR-042, PR-043, PR-044, PR-045) |
| Security and reliability | Outstanding (PR-049) |

### Findings

- **PR-005, MAJOR, open.** No situation has a correction that changes no requirement (TR-005). Stands because the scope change withdrew the case that fixed it.
- **PR-042, MAJOR, open.** The plan never says a session runs `/start-session` (TR-026). Stands because six situations reach the rules only through its step 8.
- **PR-043, MAJOR, open.** Situation 5 has no fixed reply to the first clarify question (TR-027). Stands because the second question may never appear.
- **PR-044, MAJOR, open.** The judging rule leaves out the open risk, the unknowns, and the cost of more work (TR-028). Stands because FR-008 asks for all three.
- **PR-046, MAJOR, open.** `/start-session` can replace the candidate's skills with the released ones. Stands because the bare `wfctl doctor` prints the reinstall command for a branch's skills.
- **PR-047, MAJOR, open.** Situation 10 counts a correctly held run as a failure once #1104 merges. Stands because #1104 holds a run whose last message is a question.
- **PR-024, MINOR, open.** The waiting rule contradicts #1104's rule for a new session. Stands because the rules have no exception for a restart.
- **PR-045, MINOR, open.** The completion criteria leave out the sixth acceptance criterion (TR-029). Stands because neither plan cites the agreement or the priority.
- **PR-048, MINOR, open.** The completion criteria don't say whether a failed situation can pass after a fix. Stands because nothing defines it.
- **PR-049, MINOR, open.** The step 8 bullet drops #1104's "Ask only for what you need". Stands because the rules file doesn't say that a question holds an unattended run.
- **PR-050, MINOR, open.** No planning file mentions measurement through #1038 and #1062. Stands because the seventh acceptance criterion names both.
- **PR-019, MINOR, fixed.** Fixed by plan.md §Limits the report states.
- **PR-030, MINOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-031, MINOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-035, BLOCKER, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-036, MAJOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-037, MAJOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-038, MAJOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-039, MAJOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-040, MAJOR, fixed.** Fixed by the scope change; see plan-review.md.
- **PR-041, MAJOR, fixed.** Fixed by the scope change; see plan-review.md.

## Sign-off 2026-12-15T18:00Z

- Signed off: plan.md 6dc018690e4434cb0f8629fa2a9f9a0e4e6485eb
- Reason: The maintainer approved the corrected plan on 2026-12-15 without another full plan review. This accepts the outstanding plan edits for this delivery only. It doesn't verify the findings independently: PR-005, PR-024, and PR-042 to PR-050 stay listed as open in plan-review.md because only a new review can mark them fixed, though plan.md carries their corrections. TR-035 is filed as a nonblocking follow-up.
- Reviewed copy: compared
