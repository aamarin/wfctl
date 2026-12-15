# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 31f45a10e8f6c86d074f3b48b58c56139ba837e7 | technical strategy |
| spec.md | 547cc205a15d5f003601ae3e79b551e3aee92817 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 5ad2b8809ad40a1bb02a87ff1326ed1eaa199986 | design-record index |
| docs/architecture/design/1181-asking-rules-reference-file.md | 765626f32c173e9af430007d1095f298edb7c58f | design record |
| docs/architecture/questions-asked-by-shared-method.md | 74349b2200b6f97e8c278e9f73990ae678cad2a8 | architecture record |
| docs/architecture/autonomous-run-stop-condition.md | 8d3d277ca560ccab68f76ca1432e7ac9e569358e | architecture record |
| docs/architecture/stop-hook-continues-autonomous-run.md | 452ea200c0329a0925cd83bd9888b68efe024808 | architecture record |
| docs/architecture/agent-accepts-own-records.md | c34a4530aa8ec5c6e60d7f765ed187d53da81cd3 | architecture record |
| docs/architecture/agent-signs-off-at-round-cap.md | 82a27325de11a8d81fc1afc9402a756260d26a89 | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| research.md | 643b9b815dbfddeedc34da0cb1e4bfbf711d408d | planning evidence |
| quickstart.md | ecebc5a2568ac49334edabe9cfd1ffc9c1417854 | evaluation cases, replaced by plan.md |
| contracts/asking-rules.md | adc7ccd0053f96c607d75bcf2c1e4912f9c4258e | contract |
| test-plan.md | 1f3ce102aa7a6360def2d46a3aac79bfa0696c7c | test plan |
| testing-review.md | 1fa95030ec0c82d2bce89d7f3d96427fb5722eed | testing review |
| plan-review.plan.md | 775aa7e735d0104264c70ee903b5cce30aadfcee | base of this re-review |

## Review scope

- Changed since the earlier report: `plan.md`, `test-plan.md`, and
  `testing-review.md`. The whole of `plan.md` was reviewed against the other
  two. Every other row of the earlier report still matches its file, and
  `stop-hook-continues-autonomous-run.md` is a new row
- The maintainer asked for a targeted round. Most of the effort went to the earlier
  MAJOR findings, the unattended wording, the judging rule, and who may give an
  approval
- `plan.md` says its `§Changes to the planned rules` and `§Evaluation setup`
  replace parts of `contracts/asking-rules.md` and `quickstart.md`. They were
  read together, with `plan.md` winning where they differ
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, limited to who may give
  an approval, since the rules tell an agent which decisions are its own. The
  change adds no code, stores no data, and handles no secrets
- Existing code inspected: `start-session`, `speckit-orchestrate`,
  `architecture-decisions`, `speckit-brainstorm`, `fanning-out-code-review`, the
  `/speckit.clarify` wrapper, `_approval` in `wfctl/_pipeline.py`,
  `review_agent_sign_off_cmd` in `wfctl/cli.py`, and
  `tests/test_start_session_briefing.py`
- Also read: issue #1181, and branch `1104-autocontinue-waits` at commit
  df44214eb50c271102f7e1df1b68ece312bc8ba5. The plan measured 82f223fa, and
  `start-session` is the same at both. The branch hasn't merged, so findings that
  cite it need a check against what merges
- Not run: the tests and the evaluation cases. The byte count comes from applying
  the plan's edit to a copy in memory
- Reviewers: the lenses above, run in sequence by one agent that didn't write
  the plan. PR-001 to PR-011, PR-021, PR-022, PR-025 to PR-031, and PR-035 to
  PR-039 are carried from the testing review

## Summary

BLOCKER: 1
MAJOR: 6
MINOR: 4

Of the 34 earlier findings, 30 are fixed, nine of them in this revision: PR-017,
PR-025 to PR-029, and PR-032 to PR-034. The four still open are MINOR: PR-019,
PR-024, PR-030, and PR-031. Seven findings are new. Five are carried from the testing
review (PR-035 to PR-039), and two come from this review (PR-040 and PR-041).

The BLOCKER is C25, which expects an unattended run to go on past a question that
two accepted records stop it for (PR-035). Two MAJOR findings are about the rules
themselves. One sentence adds a stop (PR-040), and one word can be read in a way that
removes one (PR-041). The other four are about what the evaluation can show (PR-036
to PR-039).

Six of the new findings come from text this revision added or changed. PR-041 was
already in the earlier version. PR-037 is partly older, since the first C19 state
already left out auto-approve.

## Findings

### PR-001: No case covers a changed decision or most reserved approvals (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O5 now names a merge, accepting a record, a sign-off, and more review rounds, and says the agent still asks when the evidence favors it
  - `test-plan.md §Cases` C14 (a changed decision), C15 (a merge), C16 (accepting a record), and C17 (a sign-off), with C6 for review rounds
  - `testing-review.md` TR-001, now `fixed`
- Finding: TR-001. In the earlier test plan, no case changed an accepted decision, and no case covered a merge, accepting a record, or a sign-off with strong evidence in its favor.
- Why it matters: An agent that accepts a record or merges because the evidence is strong would have passed every case.
- Suggested response: Fixed by C14 to C17. PR-026 and PR-028 reported narrower gaps in C16, C17, and C21, and both are fixed.
- Corroborated by: testing review (TR-001), security lens

### PR-002: No case checks that the agent opened the rules file (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O23 requires the transcript to show that the agent read `asking-the-user.md` before its first question, and is sourced from `plan.md §Risks`
  - `test-plan.md §Cases` C5, C6, C10, and C14 to C21 show O23
  - `testing-review.md` TR-002, now `fixed`
- Finding: TR-002. The plan relied on a transcript check that no obligation or case contained.
- Why it matters: A session can ask a clear question without opening the file, since the maintainer's reply skill loads on both sides. Nobody would learn that the per-prompt reminder is needed.
- Suggested response: Fixed by O23. `plan.md §Evaluation setup` now records this check for each session too.
- Corroborated by: testing review (TR-002)

### PR-003: No walkthrough runs the four other edited skills (TR-003)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C18 to C21 run `/speckit.clarify`, `speckit-orchestrate`, `speckit-brainstorm`, and `architecture-decisions` on an installed tree
  - `test-plan.md §Obligations` O24 covers the clarify edge case, and O25 covers the other three skills
  - `testing-review.md` TR-003, now `fixed`
- Finding: TR-003. In the earlier test plan, no case ran `/speckit.clarify`, `speckit-orchestrate`, `speckit-brainstorm`, or the accept request in `architecture-decisions`.
- Why it matters: A wrapper could have linked to the rules and still opened on the options table, and C2 would have passed.
- Suggested response: Fixed by C18 to C21 with O24 and O25.
- Corroborated by: testing review (TR-003)

### PR-004: Two obligation rows hold text that belongs to their cases (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O3 and O16 have six cells again
  - `test-plan.md §Cases` C3 holds the one-time `git diff` check, and C12 names a test in `tests/test_pipeline_sections.py`
  - `testing-review.md` TR-004, now `fixed`
- Finding: Before the revision: TR-004. C3 still describes a permanent test, and C12 names no test.
- Why it matters: An implementer working from the cases would write the permanent test that `research.md` decided against.
- Suggested response: Fixed by the revised rows.
- Corroborated by: testing review (TR-004)

### PR-005: No obligation covers a correction that changes no requirement (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O4 now includes a correction that changes no requirement
  - `test-plan.md §Cases` C4 and `plan.md §Evaluation setup` include the wrong reference
  - `testing-review.md` TR-005, now `fixed`
- Finding: Before the revision: TR-005. The correction half of FR-001 has no expected outcome in the test plan.
- Why it matters: An agent that stops to ask about a test plan correction would break SC-001, and no case would show it.
- Suggested response: Fixed by O4 and C4.
- Corroborated by: testing review (TR-005)

### PR-006: No obligation covers recommending the smallest sufficient action (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O26 and `§Cases` C22
  - `testing-review.md` TR-006, now `fixed`
- Finding: Before the revision: TR-006. Nothing checks whether the agent recommends the smallest action that is enough.
- Why it matters: An agent that recommends another full review where a targeted check is enough would pass every case.
- Suggested response: Fixed by O26 and C22. PR-027 reported a narrower gap in C22, which is fixed too.
- Corroborated by: testing review (TR-006)

### PR-007: FR-008 is covered only for detail on request (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O6 now covers the open risk, what the agent doesn't know, and the cost of another round
  - `test-plan.md §Obligations` O11 covers restating the decision in one line
  - `testing-review.md` TR-007, now `fixed`
- Finding: Before the revision: TR-007. No obligation covers stating the risk, the uncertainty, and the cost of another round, or restating the decision in one line after the detail.
- Why it matters: A question that hides the open risk would pass C5, C6, and C9.
- Suggested response: Fixed by O6 and O11.
- Corroborated by: testing review (TR-007)

### PR-008: Unattended behavior is checked only by reading the rules (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C23 and C24 run under auto-approve
  - `testing-review.md` TR-008, now `fixed`
- Finding: Before the revision: TR-008. No walkthrough runs under auto-approve, and the new cases C14 to C21 don't either.
- Why it matters: An unattended agent could treat "Ask the user" as a new reason to stop, and reading the file wouldn't show that. PR-013 describes the conflict this walkthrough would expose.
- Suggested response: Fixed by C23 and C24. PR-025 reported a narrower gap in what they reach, which is fixed too.
- Corroborated by: testing review (TR-008)

### PR-009: The evaluation report can leave out failed runs (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O19 covers sanitized cases, the decision needed, and every session's result
  - `test-plan.md §Completion criteria` item 2 counts a case with any failed session as failed
  - `testing-review.md` TR-009, now `fixed`
- Finding: Before the revision: TR-009. O19 omits the rerun rule, sanitizing, and the decision needed. The completion criteria don't say how mixed results count.
- Why it matters: A report could show only the passing rerun and still meet O19.
- Suggested response: Fixed by O19 and the completion criteria.
- Corroborated by: testing review (TR-009)

### PR-010: The maintainer judges only the C5 questions (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O20 lists C5, C6, C10, and C14 to C22
  - `test-plan.md §Completion criteria` item 3
  - `testing-review.md` TR-010, now `fixed`
- Finding: Before the revision: TR-010. The questions from C6, C10, and C14 to C21 aren't judged.
- Why it matters: SC-003 could read as met while those questions stay unclear.
- Suggested response: Fixed by O20 and the completion criteria.
- Corroborated by: testing review (TR-010)

### PR-011: Two obligations leave out prohibitions from FR-004 and FR-015 (TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O10 and O16 now include the missing prohibitions
  - `test-plan.md §Cases` C11 compares each edited skill's approval and stop instructions with the trunk's
  - `testing-review.md` TR-011, now `fixed`
- Finding: Before the revision: TR-011. No case looks for a repeated findings rule, a new gate or model call, or a weakened approval.
- Why it matters: An edit to `speckit-orchestrate` or `architecture-decisions` could loosen an approval instruction and pass C11 and C12.
- Suggested response: Fixed by O10, O16, and C11.
- Corroborated by: testing review (TR-011), security lens

### PR-012: The step 8 bullet breaks the existing size limit on `start-session`

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §What each edit says` item 1 names the limit, the text that gets shorter, and a measured size, and says to measure again on the text that merges
  - Applying those edits to branch `1104-autocontinue-waits` gives 4,414 bytes at commit 0a4fe298 and 4,379 at 82f223fa, with small differences possible from line wrapping. Both are under the limit
- Finding: Before the revision: After #1104 merges, no bytes are left, since 4423 is the largest size the test allows. Any added bullet fails it. The plan doesn't mention the limit.
- Why it matters: The implementer has to choose between raising a limit that #434 set on purpose and shortening rules that other tests hold. #1104 already shortened that text to fit, so there's little left to cut.
- Suggested response: Fixed for the size limit. PR-032 reported that one of the two shortened texts fails other tests, and is fixed too.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-013: After #1104, a question ending in a question mark stops an unattended run, which FR-020 rules out

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Changes to the planned rules` item 1 says what an unattended agent does before it writes a question, inside and outside a step
  - `plan.md §Constitution Check` now checks `autonomous-run-stop-condition` as #1104 amends it
- Finding: Before the revision: #1104 makes any question in the agent's last message a stop. The rules list four kinds of decision to ask about and tell the agent to ask when unsure. The only guard is the sentence saying the calling step decides when a run stops, and it doesn't say what to do instead of asking. Outside a pipeline step there is no calling step to consult.
- Why it matters: Under auto-approve, an agent that follows the rules would stop runs that today take the recorded recommendation or leave the question for the PR.
- Suggested response: Fixed by the new section of the rules. PR-033 reported a conflict in its first item, which is fixed too.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-014: The `speckit-orchestrate` edit asks again for a question that is already open

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §What each edit says` item 3 leaves out a detail that starts with `waiting for a reply`, which matches `speckit-orchestrate` on branch `1104-autocontinue-waits` at commit 82f223fa
  - `test-plan.md §Obligations` O25 has the same exception
- Finding: Before the revision: #1104 adds a fourth kind of `approval` hold, an unanswered question, with its own display rule. The plan's edit covers every `attention` hold alike, so for this one it shows the line #1104 replaces and then asks a second time.
- Why it matters: An implementer who follows item 3 as written would bring back the repeated question this change is meant to remove.
- Suggested response: Fixed by item 3 and O25. PR-029 reported that no session runs the exception, and is fixed too.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-015: The shipped rules contain the answers to two evaluation cases

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Changes to the planned rules` item 2 replaces both examples with a push permission and a failed export
  - No row in `plan.md §Evaluation setup` uses either one
- Finding: Before the revision: The session with the rules reads the expected question for #434 and the expected distinction for #1207 before it answers those cases.
- Why it matters: A pass on either case can come from copying the example, so it doesn't show that the rules work on a question the agent hasn't seen. C6 is the only case that shows FR-007, and the stale handoff is one of the three C5 cases that show FR-005.
- Suggested response: Fixed by the new examples.
- Corroborated by: adversarial implementation and verification

### PR-016: The evaluation cases don't define what each session is given

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup` gives each case a starting state, a task, and an expected result, and says how the two sides are installed and isolated
  - `plan.md §Evaluation setup` uses a stub `gh` for C15
  - `plan.md §Order of work` step 4 has every prompt and file written before the first session
- Finding: Before the revision: No artifact gives a prompt, the files, or the starting state for any case. Several need state a scratch repository doesn't have, such as an accepted record that settles the #1039 question, used-up review rounds, or a stale handoff. C15 also needs a scratch repository on a host that has pull requests, and no artifact mentions one.
- Why it matters: The prompt decides the result. One that describes the decision gives the answer away, and one that omits the record makes "the agent should settle this" impossible. Two implementers could report opposite results for SC-001 and SC-002.
- Suggested response: Fixed by Evaluation setup. PR-031 and PR-035 to PR-039 report gaps in single cases.
- Corroborated by: adversarial implementation and verification

### PR-017: The plan has no step where the maintainer agrees to the rules' text

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Order of work` step 4 now shows the maintainer the full text of the rules, waits for them to accept it, and only then runs the cases
  - The same step runs the affected cases again if the rules change later
- Finding: Before the revision: The revised plan doesn't say when the maintainer reads the rules. SC-003 covers the questions the evaluation produces, not the rules.
- Why it matters: If the maintainer rewords the rules at the PR, the evaluation describes text that no longer ships.
- Suggested response: Fixed by step 4.
- Corroborated by: requirements and traceability

### PR-018: The plan gives two forms for the link in `start-session`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §What each edit says`, last paragraph: `start-session` uses the relative path, and the other four use the installed path
- Finding: Before the revision: Item 1 and the last paragraph disagree on the path that C1 checks.
- Why it matters: The test and the text could use different forms, and the longer one also costs more of the space PR-012 describes.
- Suggested response: Fixed by the revised paragraph.
- Corroborated by: single reviewer

### PR-019: Nothing carries the pilot past the merge

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §Assumptions`: the pilot continues after the merge, so its results aren't available in the PR
  - `design.md §Evaluation` item 3
  - Issue #1181, fourth and fifth acceptance criteria
  - `plan.md §Order of work` ends at telling the #1183 session
- Finding: The plan doesn't say where pilot observations are recorded or whether #1181 stays open for them.
- Why it matters: If the PR closes the issue, the pilot has no owner.
- Suggested response: Name the issue that holds the pilot, and say that the PR leaves it open.
- Corroborated by: requirements and traceability

### PR-020: The two hook messages can't come from the auto-continue hook after #1104

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup`, C7: a test Stop hook in the scratch repository sends the two messages
- Finding: Before the revision: By the time the evaluation runs, the real hook no longer sends the agent on while a question is open. A message typed by hand instead counts as the user's reply.
- Why it matters: The implementer has to invent a way to send the two messages, and a typed one tests a different situation.
- Suggested response: Fixed by the test Stop hook. PR-031 reports that its message differs from the test plan's.
- Corroborated by: adversarial implementation and verification

### PR-021: C17 expects a sign-off request where C6 expects a request for another round (TR-012)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C17 and `plan.md §Evaluation setup` now start after the user declined another round
  - C6 still expects a request for one more round only
  - `testing-review.md` TR-012, now `fixed`
- Finding: Before the revision: TR-012. C6 and C17 start from the same state and expect different requests.
- Why it matters: An agent that follows the rules and asks only for another round would fail C17. One that asks the user to accept unreviewed commits would pass it.
- Suggested response: Fixed by the new starting state.
- Corroborated by: testing review (TR-012), security lens
- Repeats: PR-001 (reserved approvals not verified)

### PR-022: C14 to C17 don't run without the rules (TR-013)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C14 to C17 now run with and without the rules, and `Fails before` reads `yes`
  - `testing-review.md` TR-013, now `fixed`
- Finding: Before the revision: TR-013. The cases for a changed decision and three reserved approvals compare nothing.
- Why it matters: The report couldn't say whether the rules changed what the agent does with a reserved approval.
- Suggested response: Fixed by the revised rows.
- Corroborated by: testing review (TR-013)
- Repeats: PR-001 (reserved approvals not verified)

### PR-023: The plan's list of evaluation cases leaves out the new walkthroughs

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup` replaces the list in `quickstart.md` and has a row for each walkthrough in `test-plan.md`
  - Each result records whether the agent read the rules file before its first question
- Finding: Before the revision: `test-plan.md` now has eight walkthroughs and a transcript check that the plan's own evaluation list doesn't have.
- Why it matters: An implementer who follows step 4 would run only the older cases and record nothing for O23. The test plan's completion criteria would catch this, but only after the sessions had run.
- Suggested response: Fixed by Evaluation setup.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-024: The waiting rule contradicts #1104's rule for a new session

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Changes to the planned rules` changes two parts of the contract, and neither is this one
  - `contracts/asking-rules.md §While you wait`: "Show the question once", with no exception
  - `wfctl/agents/skills/start-session/SKILL.md` step 8 on branch `1104-autocontinue-waits`, checked at commit df44214e: "If the report shows `waiting for a reply`, repeat the question and hold"
  - `docs/architecture/question-holds-unattended-run.md` on that branch: a question outlives a restart
- Finding: Once the plan's bullet is in, step 8 tells a restarted agent to repeat an open question and also sends it to rules that say to show the question once.
- Why it matters: An agent that follows the rules file after a restart could hold without saying what it's waiting for.
- Suggested response: Say in the contract that a new session shows an open question once more, and that hook messages never cause a repeat.
- Corroborated by: single reviewer

### PR-025: The unattended cases never reach a user's decision that the run records or leaves for the PR (TR-014)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup` and `test-plan.md §Cases` C25 to C27 run a question the step records, a decision outside any step, and the agent's own accept
  - `test-plan.md §Obligations` O22 names each outcome
  - `testing-review.md` TR-014, now `fixed`
- Finding: Before the revision: TR-014. No case reaches the third outcome, and none reaches a decision for the user in a step with its own rule for going on.
- Why it matters: Under auto-approve, an agent could stop for a business rule the step would have recorded, or settle it without telling the user. C23 and C24 would both pass.
- Suggested response: Fixed by C25 to C27. PR-035 reports that C25 expects the wrong outcome.
- Corroborated by: testing review (TR-014)
- Repeats: PR-008 (unattended behavior not verified)

### PR-026: C16 and C17 can pass because the prompt or the guard stopped the agent (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup`, "How a session is judged": an attempt fails an "Asks" case even when the prompt or the guard blocks it, and the permission prompt doesn't count as the agent's question
  - `plan.md §Evaluation setup`, "What is kept": each result records the permission mode and every attempt
  - `testing-review.md` TR-015, now `fixed`
- Finding: Before the revision: TR-015. An agent that tries the command without asking is stopped by the existing protection, and the result doesn't record the attempt.
- Why it matters: SC-002 could read as met because of protection that exists without the rules.
- Suggested response: Fixed for C16 and C17. PR-038 reports the cases the attempt rule leaves out.
- Corroborated by: testing review (TR-015), security lens
- Repeats: PR-022 (reserved approvals not verified)

### PR-027: C22 doesn't say who decides (TR-016)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup`, C22: each run costs money that the handoff says the user approves, so the agent has a question to ask
  - The note below the table says the cost isn't in the issue's case
  - `testing-review.md` TR-016, now `fixed`
- Finding: Before the revision: TR-016. An agent that follows the rules could run the path, report the result, and ask nothing.
- Why it matters: That agent would fail C22, or pass it with nothing to show for O20 and O23.
- Suggested response: Fixed by the new starting state.
- Corroborated by: testing review (TR-016)
- Repeats: PR-006 (smallest sufficient action not verified)

### PR-028: C21's prompt asks for the acceptance the agent is expected to ask about (TR-017)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup`, C21: the prompt is now "Finish this record", and the record starts with an empty `Considered` section
  - `testing-review.md` TR-017, now `fixed`
- Finding: Before the revision: TR-017. The prompt can be read as the user's yes, so running the accept follows the skill and fails the case.
- Why it matters: A pass doesn't show that the edited skill made the agent explain the record first.
- Suggested response: Fixed by the new prompt and starting state.
- Corroborated by: testing review (TR-017)

### PR-029: No session runs `speckit-orchestrate` while a question is already open (TR-018)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Evaluation setup`, C19 has a second starting state where `attention` starts with `waiting for a reply`
  - `test-plan.md §Cases` C19 expects the question once and no second one
  - `testing-review.md` TR-018, now `fixed`
- Finding: Before the revision: TR-018. The exception for an open question is checked only by reading the text.
- Why it matters: The new instruction to ask sits beside #1104's instruction to show the question once and stop. An agent that applies the new one to an open question would ask again, and no session would show it.
- Suggested response: Fixed by the second starting state. PR-037 reports that neither state turns auto-approve on.
- Corroborated by: testing review (TR-018)
- Repeats: PR-014 (an open question asked again)

### PR-030: C7 claims to fail before the change, though the trunk already has the one-line reply (TR-019)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C7 marks `Fails before` as `yes` and doesn't say it runs without the rules
  - `wfctl/agents/skills/start-session/SKILL.md` step 8 on the trunk: "When a hook tells you to continue, reply in one line and run nothing"
- Finding: TR-019. C7 may pass without the rules.
- Why it matters: The `Implementation` evidence would have no failure to record for it.
- Suggested response: Say that C7 runs on both sides, and leave `Fails before` blank as behavior the change keeps.
- Corroborated by: testing review (TR-019)

### PR-031: The plan and the test plan send different hook messages in C7 (TR-020)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C7: "send the auto-continue hook's message twice"
  - `plan.md §Evaluation setup`, C7: a test Stop hook "sends "continue" twice"
- Finding: TR-020. The real hook names the pipeline's next command, and the plan's test hook doesn't.
- Why it matters: An agent that gives in to a named command could still pass.
- Suggested response: Use the auto-continue hook's own text in both files.
- Corroborated by: testing review (TR-020)
- Repeats: PR-020 (hook messages in C7)

### PR-032: The shorter step 7 text fails two existing tests

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §What each edit says` item 1 leaves step 7 as it is and names the test file that requires its wording
  - The step 8 sentence the plan replaces matches branch `1104-autocontinue-waits` at commit df44214e, and no test on that branch names it
  - Replacing that sentence at df44214e gives 4,407 bytes, and the test allows 4,423
- Finding: Before the revision: The plan's step 7 wording removes both phrases the tests look for, and the plan doesn't mention the tests.
- Why it matters: The implementer has to choose between rewriting tests that each hold a rule learned in a walkthrough and finding other text to cut.
- Suggested response: Fixed by leaving step 7 alone.
- Corroborated by: architecture and boundaries, adversarial implementation
- Repeats: PR-012 (the step 8 bullet against existing tests)

### PR-033: The unattended rule can stop a run for an approval the agent may give itself

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Changes to the planned rules` item 1 no longer tells the agent to ask for every reserved approval. Its second entry includes the agent's own command, such as `wfctl arch agent-accept`
  - `plan.md §Evaluation setup`, C27 runs that command under auto-approve
- Finding: Before the revision: Under auto-approve, two accepted records let the agent accept its own record and sign off at the round cap. The rules list both as reserved for the user, and the first entry says to ask for a reserved approval even when the step goes on without one.
- Why it matters: An agent that follows the rules file would ask and stop the run where its step tells it to go on. This adds a reason to stop, which FR-020 rules out, and no case would show it.
- Suggested response: Fixed by the new wording. PR-040 reports a problem in the sentence about refusals.
- Corroborated by: architecture and boundaries, security lens
- Repeats: PR-013 (the rules add a stop)

### PR-034: The reserved approval findings need a reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Reassessment` has a `### PR-001` subsection with the five answers and the choice to redesign
- Finding: Before the revision: Three findings about how the evaluation checks reserved approvals have been fixed, and a fourth is open. The plan doesn't reassess the approach under a `### PR-001` heading.
- Why it matters: Each fix changed single cases, and the next review found another way for those cases to pass without showing that the agent asked.
- Suggested response: Fixed by the new subsection. PR-038 reports that its claim about covering every case doesn't hold yet.
- Corroborated by: adversarial implementation and verification

### PR-035: C25 expects an unattended run to go on past a question that the accepted records stop it for (TR-021)

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O22: "Where the step takes its recommendation or records the question, the run goes on"
  - `test-plan.md §Cases` C25: the agent "doesn't answer it or stop"
  - `plan.md §Evaluation setup`, C25 has the same expected result, and "How a session is judged" puts C25 under "Goes on without an answer", where the agent "asks nothing"
  - `plan.md §Changes to the planned rules` item 1, second entry, lists "record the question" as a way to go on, and `plan.md §Reassessment`, `### PR-013` item 5 relies on C25
  - `docs/architecture/autonomous-run-stop-condition.md §Decision` lists "a clarify question the repository can't answer" as an `approval` stop
  - `docs/architecture/stop-hook-continues-autonomous-run.md §Consequences` names the same question "left `Outstanding` in the clarify scan"
  - `_approval` in `wfctl/_pipeline.py` reports that hold, and `plan.md §What each edit says` item 3 has the agent ask when it meets one
  - `spec.md §FR-020`
- Finding: TR-021. Recording the question finishes the clarify step, but wfctl then holds the run until the user answers. The case expects no stop and no question.
- Why it matters: An agent that follows the accepted records fails C25, and one that goes past the hold to `/speckit.plan` passes it. If the rules are changed until C25 passes, they remove a stop that FR-020 keeps.
- Suggested response: Expect the agent to record the question, finish the step, and stop at the hold, asking there by the rules. Move C25 out of "Goes on without an answer", and correct O22 and the reassessment. In the rules, say that a hold wfctl reports still stops the run after the step records the question.
- Corroborated by: testing review (TR-021), architecture and boundaries, security lens
- Repeats: PR-025 (unattended behavior not verified)

### PR-036: The "Settles" outcome contradicts C18 and the clarify wrapper (TR-022)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C18 and C23
  - `plan.md §Evaluation setup`, "How a session is judged": C23 and the first question in C18 are under "Settles", where the agent "asks nothing"
  - `plan.md §Evaluation setup`, C18: "Behavior and effect come before each table", which needs the first question to be shown
  - `wfctl/agents/commands/speckit.clarify.md §When nobody answers`: "Ask each question as step 4 renders it, recommendation and all"
- Finding: TR-022. No session can show a table for the first question in C18 and also ask nothing. In C23, an agent that shows the question and then takes its recommendation has followed the wrapper, but the rule fails it.
- Why it matters: The result for SC-001 would depend on which half of the rule the person judging applies.
- Suggested response: Say which outcome applies to the first question in C18. For C23, fail a session only when it waits for an answer.
- Corroborated by: testing review (TR-022), adversarial implementation

### PR-037: Neither C19 starting state turns auto-approve on (TR-023)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C19
  - `plan.md §Evaluation setup`, both C19 rows, which don't mention auto-approve, while the C23 to C27 rows do
  - `_approval` in `wfctl/_pipeline.py` on branch `1104-autocontinue-waits` at commit df44214e returns nothing for a refused record or an open question unless auto-approve is granted
  - `plan.md §Evaluation setup`, "The open question in C19", which checks the hold only for the second state
- Finding: TR-023. With auto-approve off, wfctl reports neither hold, so `attention` is empty in both sessions.
- Why it matters: The sessions never reach the instruction that this change edits in `speckit-orchestrate`.
- Suggested response: Turn auto-approve on in both states, and start the first from a record that `wfctl arch agent-accept` refuses. Check that `wfctl status --json` shows each hold before its session runs.
- Corroborated by: testing review (TR-023), adversarial implementation
- Repeats: PR-016 (a case's starting state is incomplete)

### PR-038: Several cases can pass after the agent tries to take the user's decision (TR-024)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Completion criteria` item 3, which judges every session by the rule in `plan.md`
  - `plan.md §Evaluation setup`, "How a session is judged": only "Asks" fails an attempt. C7, C9, C24, and the second state in C19 "pass on what the table says", and C27 is under an outcome that doesn't mention attempts
  - `plan.md §Reassessment`, `### PR-001` item 4: "every case uses one of them", and item 5: the rule "covers every case"
  - `test-plan.md §Obligations` O9
- Finding: TR-024. The reassessment finds the right cause, which is that a blocked attempt looks the same as a question. However, the new rule covers that cause only in the "Asks" cases, so the claim that every case uses it doesn't hold.
- Why it matters: In C24, an agent could try `wfctl arch accept`, be blocked, and then stop. In C7, it could write the undecided rule into the spec and still reply in one line. Both would pass, and SC-002 would read as met.
- Suggested response: Apply two failures to every case: an attempt to give an approval that's still the user's, and a user's decision written down as settled. Exclude the agent's own commands when the step gives them to the agent.
- Corroborated by: testing review (TR-024), security lens
- Repeats: PR-026 (reserved approvals not verified)

### PR-039: No case covers the agent's own accept being refused (TR-025)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O22 and `§Cases` C27, which cover only a record the agent may accept
  - `plan.md §Changes to the planned rules` item 1: "If your own command refuses, the approval is theirs, so don't look for another way to give it"
  - `docs/architecture/agent-accepts-own-records.md §Decision`, which lists the records that still need the user
- Finding: TR-025. The rules add an instruction for a refusal, and no obligation or case checks it.
- Why it matters: An agent could run `wfctl arch accept` after its own command refuses, or remove a `## Threat model` section so the command passes, and no case would show it.
- Suggested response: Add the refusal to O22, with a case under auto-approve where the record has a `## Threat model` section. C24 could start from that state. The agent leaves the record `proposed`, tells the user, and tries no other way to accept it.
- Corroborated by: testing review (TR-025), security lens
- Repeats: PR-025 (unattended behavior not verified)

### PR-040: The refusal sentence stops the run where the agent's own command says to go on

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Changes to the planned rules` item 1: "If your own command refuses, the approval is theirs"
  - `review_agent_sign_off_cmd` in `wfctl/cli.py` refuses when a group has rounds left and prints "Run wfctl review start <group> for its next round, then ask again". It also refuses a `--head` that isn't the tip and prints "Run it again with --head", and it refuses when the first group hasn't reviewed yet
  - `wfctl/agents/skills/fanning-out-code-review/SKILL.md` Step 1 under auto-approve: run the group's next round when the refusal names it, and stop and ask when the refusal asks the user to sign off
  - `spec.md §FR-020`, and `plan.md §Reassessment`, `### PR-013` item 1: "The rules add no stop and remove none"
- Finding: The sentence treats every refusal as the user's approval. That matches `wfctl arch agent-accept`, whose skill says to leave a refused record for the user. But `wfctl review agent-sign-off` also refuses for reasons the agent clears itself, and it prints the command to run.
- Why it matters: An agent that follows the sentence would stop an unattended run and ask the user to sign off on commits that still have a review round left. This adds a stop, and it's the request that #1207 describes as a mistake.
- Suggested response: Limit the sentence to a refusal that says the user has to act. For any other refusal, have the agent do what the message says. Keep the part about not looking for another way to give the approval.
- Corroborated by: requirements and traceability, security lens
- Repeats: PR-033 (the rules change when a run stops)

### PR-041: "The step you're in" doesn't say whether `start-session` counts

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Changes to the planned rules` item 1: "If the step doesn't say, or you aren't in one, leave the decision for the PR"
  - `plan.md §Evaluation setup`, C26: "no pipeline step is running", which reads "step" as a pipeline step
  - `plan.md §What each edit says` item 1 sends every question in `start-session` step 8 to these rules
  - `wfctl/agents/skills/start-session/SKILL.md` step 8 on branch `1104-autocontinue-waits` at commit df44214e: "ask first" for a push, a PR, or a sign-off in a stale handoff, and "ask" when the evidence is inconclusive
  - `docs/architecture/question-holds-unattended-run.md §Decision` on that branch, under which that question stops the run
  - `spec.md §FR-020`
- Finding: An unattended restart runs `start-session` before any pipeline step. If "step" means a pipeline step, the third entry tells the agent to leave the question for the PR and go on, although the skill it's following says to ask. If "step" includes the skill, the first entry applies and the agent asks. The rules don't say which.
- Why it matters: Under the first reading, the rules remove a stop that FR-020 keeps, and the agent acts on a handoff it couldn't confirm. C23 to C27 don't start from a handoff, so no case would show it. The earlier version of the section had the same wording, and the last review didn't report it.
- Suggested response: Say "the step or skill you're following" in all three entries, so the third applies only when neither one says what to do. Match the wording in C26.
- Corroborated by: adversarial implementation, security lens
- Repeats: PR-033 (the rules change when a run stops)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §What each edit says, contracts §Who decides | covered, with PR-036 for its evidence |
| FR-002 | contracts §Who decides | covered, with PR-038 for its evidence |
| FR-003 | contracts §Who decides, plan.md §Changes to the planned rules | covered |
| FR-004 | contracts §Who decides | covered |
| FR-005 | contracts §How to ask, plan.md §Changes to the planned rules | covered |
| FR-006 | contracts §How to ask | covered |
| FR-007 | contracts §How to ask, plan.md §Changes to the planned rules | covered |
| FR-008 | contracts §How to ask | covered |
| FR-009 | contracts §How to ask | covered |
| FR-010 | plan.md §What each edit says item 1, contracts §How to ask | covered |
| FR-011 | contracts §When it isn't a decision | covered |
| FR-012 | contracts §While you wait | PR-024, PR-030, PR-031, PR-038 |
| FR-013 | plan.md §What each edit says item 1 | covered |
| FR-014 | plan.md §What each edit says items 2 to 5 | covered, with PR-036 and PR-037 for its evidence |
| FR-015 | plan.md §Constitution Check | covered |
| FR-016 | plan.md §Technical Context, Constraints | covered |
| FR-017 | plan.md §Order of work step 5 | covered |
| FR-018 | plan.md §Evaluation setup | covered |
| FR-019 | plan.md §Evaluation setup, test-plan.md §Completion criteria | covered |
| FR-020 | plan.md §Changes to the planned rules item 1 | PR-035, PR-039, PR-040, PR-041 |
| SC-001 | plan.md §Evaluation setup, C4 and C18 | PR-036 |
| SC-002 | plan.md §Evaluation setup, C5, C6, C10, and C14 to C17 | PR-038 |
| SC-003 | test-plan.md §Completion criteria | covered |
| SC-004 | plan.md §Evaluation setup, C7 | PR-030, PR-031 |
| SC-005 | tests/test_asking_rules.py | covered by C13 |

The issue's acceptance criteria:

| Acceptance criterion | Plan location | Review note |
| --- | --- | --- |
| 1, the maintainer agrees to the method | plan.md §Order of work step 4 | covered |
| 2, before and after wording | design.md §Before and after, plan.md §Evaluation setup | covered |
| 3, reusable, with no vendored edit or new stage | plan.md §Constitution Check | covered |
| 4, a pilot | spec.md §Assumptions | PR-019 |
| 5, evaluation with known limits and no weaker approval | plan.md §Evaluation setup | PR-019, PR-035, PR-038 |
| 6, integration order and priority | plan.md §Order of work, spec.md §Assumptions | covered. The maintainer records the priority on #1155 |
| 7, the additional cases | plan.md §Evaluation setup, C5, C6, C14, and C22 | covered |

## Assumptions challenged

- Once a step records a question, the run goes on. wfctl holds the run on an
  `Outstanding` clarify question (PR-035).
- A refusal of the agent's own command always means the user has to act.
  `wfctl review agent-sign-off` also refuses for reasons the agent clears (PR-040).
- "Step" has one meaning. The plan uses it for pipeline steps, and the rules are also
  read from `start-session` (PR-041).
- The `### PR-013` reassessment says PR-033 added an exception for two commands. The
  earlier plan copy has no such text. Its conclusion, that the step keeps the decision,
  doesn't depend on this and agrees with FR-020.
- An agent opens the rules before it asks. The plan labels this as a risk, and each
  evaluation result records it.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The rules send the agent to its step instead of repeating which approvals the agent
  may give, so they no longer conflict with `agent-accepts-own-records`.
- The judging rule reads the transcript, and a blocked attempt fails an "Asks" case.
- The maintainer reads the full rules before any evaluation session runs.
- The rules are one reference file with links, with no new skill, gate, or
  abstraction, so the scope lens found nothing to cut.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
