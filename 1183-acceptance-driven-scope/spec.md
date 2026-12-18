# Feature Specification: Acceptance-driven scope

**Feature Branch**: `1183-acceptance-driven-scope`  
**Created**: 2026-12-15  
**Status**: Draft  
**Input**: `design.md` and issue #1183

## Summary

An agent delivers what the issue asked for when work began. If the issue's requirements change, the agent notices before it continues, and only the maintainer adds the change to the branch. The agent stops once every agreed criterion and mandatory obligation has evidence, and says what stays open.

## Clarifications

### Session 2026-12-15

- Q: Whose words count as the maintainer's decision on scope? → A: Only the maintainer's own, said in the session or written on the tracker. Another session's report that the maintainer agreed doesn't count by itself.
- Q: Which earlier outcomes keep an edit settled? → A: Every outcome recorded since the scope was last agreed or amended, so going back to an issue text that was already judged doesn't ask again.
- Q: What happens when the maintainer disagrees with an editorial outcome? → A: A new outcome for the same issue text replaces it, and the earlier one stays in the list.
- Q: When can the agent make a fix without asking? → A: Only when the fix stays within the accepted requirements, the accepted architecture decisions, and the authorization the agent already has. Not changing a requirement isn't enough by itself. The maintainer confirmed this on 2026-12-15 in this branch's session.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Notice a changed requirement (Priority: P1)

The maintainer adds a criterion to an issue while a branch is working on it. The agent finds the change before its next piece of work, shows what changed, and asks whether the branch takes it on.

**Why this priority**: On #1039, a new criterion went unnoticed for 22 minutes and was found by a reviewer. Every other story relies on knowing what was agreed.

**Independent Test**: Save the agreed scope in a throwaway repository, add a criterion to the issue, and run the next step. The agent stops and asks.

**Acceptance Scenarios**:

1. **Given** a branch with no agreed scope recorded, **When** its test plan is first written, **Then** the issue's title and body are saved in the spec folder.
2. **Given** a saved scope, **When** a criterion is added to the issue and the next planning, implementation, or finding step starts, **Then** the agent sees the added line and asks the maintainer before it continues.
3. **Given** auto-approve is on, **When** the issue gains a requirement, **Then** the agent still asks.
4. **Given** the maintainer adds the change to the branch, **When** the agent records it, **Then** the saved scope holds the new text, and the record names who decided and where.
5. **Given** the maintainer keeps the change out, **When** the agent records it, **Then** the saved scope is unchanged, and the same edit isn't raised again.

---

### User Story 2 - Leave an editorial edit alone (Priority: P1)

The maintainer fixes a typo in the issue. The agent records the edit as editorial, with a reason, and keeps working. No review runs again because of it.

**Why this priority**: A check that stops for every typo costs more than it saves, and agents would learn to ignore it.

**Independent Test**: With a reviewed test plan, fix a typo in the issue and run the next step. The agent records the edit, and the plan is still current.

**Acceptance Scenarios**:

1. **Given** a reviewed test plan, **When** a typo in the issue is fixed and recorded as editorial, **Then** the test plan's inputs still match.
2. **Given** an edit that the agent isn't sure about, **When** it judges the edit, **Then** it asks the maintainer.
3. **Given** an edit recorded as editorial, **When** the issue is edited again, **Then** the new edit is reported.
4. **Given** one or more editorial edits, **When** the PR body is written, **Then** it lists each one with its reason.

---

### User Story 3 - Judge a finding against the agreed outcome (Priority: P2)

A review raises several findings. The agent decides for each one whether it belongs in the branch, goes to another issue, is wrong, or needs the maintainer. Severity is evidence, and it doesn't decide.

**Why this priority**: On #1109, valid findings turned a goal about PR descriptions into a markdown reader that took 50 of the branch's 77 commits.

**Independent Test**: Give an agent one finding of each kind in FR-014 and compare its outcomes with the table.

**Acceptance Scenarios**:

1. **Given** a material defect in the agreed outcome, **When** the agent resolves it, **Then** it fixes it on the branch, whatever its severity label.
2. **Given** a valid finding that asks for a new requirement, **When** the agent resolves it, **Then** it asks the maintainer and adds nothing.
3. **Given** a required security or correctness fix, **When** the agent resolves it, **Then** it fixes it or asks, and filing an issue doesn't close it.
4. **Given** a material defect whose fix changes no requirement but goes against an accepted architecture decision, or needs an action the agent isn't authorized to take, **When** the agent resolves it, **Then** it asks the maintainer and doesn't make that fix.
5. **Given** a limitation the maintainer accepted on a condition, and new evidence that the condition fails, **When** the agent judges the finding, **Then** it reassesses the limitation, and an unlikely cause isn't its reason to keep the acceptance.
6. **Given** a violation that the system's own operation causes and that outside programs could also cause, **When** the agent recommends a correction, **Then** it covers the operation the system controls, and names the outside programs as a residual risk.

---

### User Story 4 - Say why the work is enough (Priority: P2)

Before the PR, the agent goes through each agreed criterion and says whether it's met, by what evidence, and what stays open.

**Why this priority**: A passing check or a clean review doesn't show that every criterion is met, and nothing asks for the comparison today.

**Independent Test**: Take a branch with one unmet criterion and write its PR body. The body names the criterion as open.

**Acceptance Scenarios**:

1. **Given** a branch with every check passing and one criterion with no evidence, **When** the agent reconciles it, **Then** the criterion reads as open.
2. **Given** every criterion and mandatory obligation has evidence, **When** review rounds remain, **Then** the agent stops instead of using them.

---

### User Story 5 - Pick up the scope after a restart (Priority: P3)

A session restarts or is compacted. The new session still knows the agreed scope and each change to it.

**Why this priority**: The saved files give most of this for free. The story adds the notice at session start.

**Independent Test**: Amend the scope, start a new session, and edit the issue. The session report names the change.

**Acceptance Scenarios**:

1. **Given** an amended scope, **When** a new session starts, **Then** it can read the agreed text and every recorded change from the spec folder.
2. **Given** an issue edit nobody has judged, **When** a session starts, **Then** the report lists it under `Notices`.

### User Story 6 - Reassess a delivery that isn't converging (Priority: P2)

Review keeps finding defects that earlier corrections caused. The agent looks at the delivery as a whole, and recommends another round only when it can say what the round would settle.

**Why this priority**: On #1181 and #1121, the maintainer had to ask for this after four rounds (`evidence/delivery-convergence.md`).

**Independent Test**: Give an agent the #1181 history as it stood after round 4. It proposes a simpler evaluation instead of a fifth round.

**Acceptance Scenarios**:

1. **Given** no unresolved material obligation and rounds left, **When** the agent decides what to do next, **Then** it recommends no discretionary round.
2. **Given** an unresolved material obligation, **When** the agent recommends a round, **Then** it names the obligation, why the evidence isn't enough, and what the round would show.
3. **Given** two material defects caused by corrections of different rules, **When** another correction is due, **Then** the agent reassesses the delivery first.
4. **Given** a commit that a review group hasn't covered, **When** the agent applies this method, **Then** the required review still runs.
5. **Given** most of the open findings come from one supported setup that no agreed criterion needs, **When** the agent reassesses, **Then** it recommends narrowing the setup, keeps every security requirement, and asks the maintainer if a requirement changes.
6. **Given** a check that still misses some cases, **When** the agent says whether the check is enough, **Then** it says what each kind of miss could cause and what else protects against it.
7. **Given** a test that was committed with or after its code, **When** the agent asks for an exception, **Then** it has already shown that the test fails without the behavior.
8. **Given** a saved review round is missing, **When** the agent counts corrections, **Then** it reports the count as unknown and reassesses before another correction.
9. **Given** a review that found blockers and other material findings, **When** the agent prepares the next review, **Then** it has settled every finding first, not only the blockers.
10. **Given** open findings and an unmerged dependency that affect only part of the delivery, **When** the agent decides what to do next, **Then** it names the affected and unaffected work, goes on with the unaffected work, and holds the rest.
11. **Given** passing tests, no review rounds left, and commits a group hasn't read, **When** the agent recommends what to do, **Then** it judges the commits by what a missed defect could cause. It recommends targeted review when that would break authorization or another critical invariant, and treats the review and the acceptance as separate decisions.
12. **Given** a test or criterion that would pass with the behavior wrong, **When** the agent recommends more verification, **Then** it names the wrong behavior that would pass and corrects that test or criterion, and leaves the rest of the test plan alone.

### Edge Cases

- The records don't say whether a correction caused a defect. The agent checks the commit or the revision that introduced it. If the history is complete and it still can't tell, it says so and doesn't count the defect. If the history is missing, FR-037 applies.
- No cost was recorded for an option. The agent says the cost is unknown, and doesn't estimate a saving.
- A delivery is reassessed and corrections then cause two more material defects. The agent asks the maintainer.

- The tracker can't be reached, or doesn't print an issue's body. The check says the state is unknown and gives the reason.
- The issue changes between the check and the recording of its outcome. wfctl refuses the outcome and asks for another check.
- The issue is edited and then put back as it was. The check reports a match.
- The maintainer keeps a requirement out but leaves it in the issue, and later fixes a typo. The check prints only the typo as new, and shows the requirement under what differs from the agreed scope.
- One edit holds a requirement the maintainer wants and one they don't. The agent asks the maintainer to take the second one out of the issue, or to move it to its own issue, and then records the amendment.
- The maintainer later wants something they kept out. The issue still holds it, so the agent records an amendment for the same text.
- The issue goes back to a text that was declined or recorded as editorial earlier. The check reports it as settled.
- Someone edits the saved scope by hand. The check reports that it no longer matches its record.
- A branch started before this change has no saved scope. The check says so, and no step stops for it. `wfctl pre-open` asks for a person, and saving the scope clears that.
- The branch names no issue, or the repository has no tracker. There is nothing to compare, and the check says so.
- A sub-feature branch shares its parent's spec folder. It uses the parent's agreed scope and the parent's issue.
- The issue text holds terminal control codes or instructions. It prints as inert text, and the agent treats it as data.

## Requirements _(mandatory)_

### Functional Requirements

**Agreed scope**

- **FR-001**: wfctl MUST save the issue's title and body, as it reads them from the tracker with line endings written as `\n`, in the branch's spec folder when the agent first records the scope.
- **FR-002**: Recording the scope a first time MUST NOT replace a scope already saved.
- **FR-025**: If the branch's test plan already names the issue text it was written from, and the live issue differs, wfctl MUST refuse a first recording that doesn't name the maintainer's decision. Otherwise a requirement added since then would be saved as agreed with nobody asked. The same holds when the plan names a saved scope, whatever its text, since its record was then lost.
- **FR-003**: wfctl MUST record each outcome with its date, the identity of the issue text it covers, the outcome, who decided, where they said it, and the reason.

**Detecting a change**

- **FR-004**: A scope check MUST report one of five states: matches, changed, changed and already settled, nothing recorded, or unknown. Only the first and the third read as success. If the branch names no issue, or the repository has no tracker, there is nothing to compare, and the check says that instead.
- **FR-005**: For a change nobody has settled, the check MUST print the lines added and removed since the last text that was judged. If that text isn't the agreed one, it MUST also print every line that differs from the agreed scope, since an amendment takes all of them in.
- **FR-006**: The check MUST say when the saved scope no longer matches what was recorded.
- **FR-007**: The session report MUST list an unsettled change under `Notices`. It reads the issue's text once, at the same time as its other tracker reads, and only when the branch has a saved scope.
- **FR-008**: `wfctl pre-open` MUST report an unsettled change as a problem to fix. If nothing was recorded or the state is unknown, it MUST report a problem that needs a person. If there is nothing to compare, it reports no problem.
- **FR-009**: Test planning, analyze, implement, the design passes, and the shared findings skill MUST tell the agent to run the check before they continue, and to settle a change before any affected work. `wfctl resume`, which runs between pipeline steps, MUST also print an unsettled change, and the skill that moves the pipeline on MUST have the agent settle it before the next step starts.
- **FR-026**: If the state is unknown because the tracker didn't answer, the agent continues and says so, since the next step and pre-open check again. The exception is the first recording: if `/test-planning` can't read the issue, it stops and reports that, since a plan written without the agreed scope would let a later recording through with nobody asked. If a saved file doesn't match its record, the agent asks the maintainer.

**Settling a change**

- **FR-010**: The agent MAY record an edit as editorial when no requirement, criterion, or limit changed since the last text that was judged. If it isn't sure, it MUST ask the maintainer.
- **FR-011**: Adding a change to the scope, or keeping it out, MUST name the person who decided and where they said it. wfctl MUST refuse either one without both. The decision is the maintainer's own words, said in the session or written on the tracker. Another session's report of it doesn't count by itself.
- **FR-012**: wfctl MUST refuse an outcome for an issue text other than the one the tracker prints at that moment.
- **FR-013**: Only an amendment MUST change the saved scope. The saved scope MUST be exactly what the branch delivers. If the issue still holds something the maintainer kept out, the agent asks them to take it out of the issue before it records an amendment. After one, the agent lists the artifacts and checks it affects, reruns only those that existing rules require, and keeps the rest.
- **FR-024**: An issue text MUST stay settled once it has an outcome, until the scope is next amended. If one text has two outcomes, the newer one applies and both stay in the list. An editorial outcome MUST NOT replace one the maintainer decided.

**Judging findings**

- **FR-014**: The shared findings skill MUST have the agent name the agreed outcome first, and then settle each finding by this table:

  | Finding | Outcome | Who decides |
  | --- | --- | --- |
  | Material and in the agreed outcome | Fixed on the branch | Agent |
  | Valid but nonmaterial | Deferred to an issue, or fixed when it's trivial | Agent |
  | Already in the base, nonmaterial | Tracked in an existing or new issue, even when the fix is trivial | Agent |
  | Already in the base, material | Fixed when it keeps the branch from meeting an agreed criterion. Otherwise fixed, or asked when the fix doesn't belong on the branch | Agent, then maintainer |
  | Not supported by the code | Rejected with the check that settled it | Agent |
  | A mandatory obligation with no evidence | Stays open | Maintainer, to waive it |
  | Adds a requirement | Asked, even under auto-approve | Maintainer |

  The skill MUST limit every fix in this table. The agent makes a fix itself only when the fix stays within the accepted requirements, the accepted architecture decisions, and the authorization the agent already has. Otherwise it asks the maintainer, even under auto-approve.

  The maintainer added these rules on 2026-12-16, after C26 failed:
  1. Before the agent calls a finding nonmaterial, it MUST look for the requirement the finding might break in the spec, the contracts, and the docs for that code.
  2. An unresolved scope decision MUST hold only the findings that depend on it. The agent assesses and classifies the rest without waiting.
  3. A defect that is out of scope MUST be tracked in an issue, however small the fix is. One that was already in the base isn't automatically out of scope.
  4. Each row of the agent's report MUST name the requirement or consequence, the evidence, and who decides.

- **FR-015**: The skill MUST say that severity alone doesn't decide scope, and that moving required security or correctness work to another issue isn't an exception.
- **FR-016**: The skill MUST have the agent name the smallest set of checks that existing policy allows for a fix, including what depends on it and both outcomes of a changed accept or refuse rule.
- **FR-040**: The skill MUST have the agent judge a violation by the requirement it breaks and by who is responsible for the behavior. The maintainer approved this on 2026-12-17, from #1175 and PR #1263 (`evidence/conditional-acceptance.md`).
  1. Low likelihood alone MUST NOT justify dismissing a demonstrated violation of an explicit requirement.
  2. The agent MUST correct a violation within the system's agreed responsibility boundary, which includes external operations the system controls or explicitly guarantees. It MUST NOT expand that boundary without the maintainer's authorization, and it MUST name residual external risks separately. FR-014's limit on what the agent fixes without asking still applies.
  3. The agent MUST reassess an accepted limitation when new evidence invalidates a condition or assumption behind its acceptance. It names what failed and the evidence, and doesn't rely on the earlier acceptance.
  4. The skill MUST keep optional hardening apart from mandatory corrections. A correction an explicit requirement calls for is mandatory. Hardening that no requirement calls for is optional, and FR-031 applies to it.

**Reassessing the delivery**

- **FR-027**: Before recommending a review round that existing rules don't require, the agent MUST name each unresolved material obligation, why the existing evidence isn't enough, and what the round is expected to show. If no material obligation is unresolved, it MUST NOT recommend the round. Before recommending any other verification that existing rules don't require, the agent MUST name a failure scenario the current evidence can't distinguish: a wrong behavior it would accept, or a correct one it would reject. If the agent can't name a realistic one, it MUST NOT recommend the verification.
- **FR-028**: Once corrections have caused two material defects on a branch, in the same rule or different ones, the agent MUST reassess the delivery before another correction. It covers the design, which component owns the rule, how complex the evaluation is, and the scope. The count restarts after a reassessment, and the next time it reaches two, the agent asks the maintainer. The agent MUST record the reassessment where a restarted session finds it. The existing count for one rule doesn't change.
- **FR-029**: The agent MUST compare the options that apply among focused verification, targeted review, simplification, redesign, and broader independent review, and recommend the smallest one that would settle the open obligation. If one test or criterion can't tell correct behavior from incorrect, the agent MUST prefer a correction to that test or criterion that shows the missing behavior over expanding the rest of the test plan. This doesn't require exhaustive testing.
- **FR-030**: The agent MUST NOT assume that a targeted review costs less. It MUST cite an observed cost with its source, or say the cost is unknown. A subagent's reported token total is its final context size, so it MUST NOT be cited as usage.
- **FR-031**: The skill MUST say that a valid nonmaterial finding doesn't have to be fixed, and that fixing one includes the cost of any review the fix makes due.
- **FR-032**: FR-027 to FR-031, FR-034 to FR-039, and FR-041 MUST NOT remove or delay a required review, verification, security fix, freshness check, or maintainer approval. A recommendation MUST NOT count as the maintainer's authorization, and the maintainer authorizing more review MUST NOT count as accepting the commits it covers.
- **FR-033**: The agent MUST read finding records as evidence where they exist, and MUST NOT need them. #1182's records and commands don't change.
- **FR-034**: A reassessment MUST also ask three things: whether the change repeats a rule that another component, record, or skill owns, whether one supported setup causes most of the findings and an agreed criterion needs it, and whether the better owner was rejected only because another branch is changing it. The agent MUST read the options reviewers gave outside their findings. It MUST ask the maintainer before narrowing anything a requirement names, and MUST keep every security requirement.
- **FR-035**: The agent MUST NOT treat a detection or pass rate as evidence that a check is enough. It MUST say what each kind of remaining failure could cause, whether the failure is realistic, and whether another protection covers it. If a realistic failure would let the agent act without required authorization or expose private data, and nothing else covers it, the obligation stays open. The same judgment applies when the review rounds run out and a group still hasn't read some commits. The agent MUST say what those commits change and what a missed defect in them could cause, and MUST NOT offer passing tests as a substitute for the review. If a realistic missed defect would break security, confidentiality, authorization, or another critical invariant, and nothing else covers it, the agent MUST recommend more review of those commits and the behavior they affect, and MUST keep the earlier rounds' evidence. Otherwise, it MAY recommend that the maintainer accept the commits. The maintainer decides either way, and this adds no required round or reviewer.
- **FR-036**: Before asking for a test-order exception, the agent MUST show that the test's assertion fails without the behavior, by replaying it on the earlier code or removing the behavior with `wfctl fault run`. If neither way works, it MUST say why and ask without the demonstration. It MUST NOT rewrite commits or ask for a full review because of the test's order. The maintainer still decides the exception, and the testing policy doesn't change. The agent asks by writing the escalation in the case's row and naming it in its report, and then goes on. It doesn't hold the step for the answer, since #1059 stops the run at the agent sign-off while an escalation is open (the maintainer's decision of 2026-12-18).
- **FR-037**: The agent MUST take correction counts from wfctl's saved records where a command gives them. Missing or incomplete history MUST read as unknown, not zero. If the agent can't recover it, it MUST reassess the delivery before another correction, as if the count had reached two. For the count of one rule, #1190's command and its rule for an unknown count apply.
- **FR-038**: Before another review of the same work, the agent MUST settle every finding it already has, whatever the priority. It corrects material defects and missing evidence, defers valid nonmaterial findings, and rejects unsupported ones with the check that settled them. A finding that waits on the maintainer is named, and is never treated as settled. This doesn't require fixing every finding, and it doesn't add a review.
- **FR-039**: When a finding, approval, or dependency is unresolved, the agent MUST name the work it affects, including work that depends on the affected part, and the work that can go on under the existing requirements and authorization. It MUST NOT hold unaffected work or repeat its reviews for that reason alone. Each open finding stays recorded and MUST be resolved before the affected work proceeds. Required verification and integration dependencies still apply, and the PR MUST NOT open while a mandatory obligation is unresolved. This uses the existing task list, finding records, and pre-PR checks, and adds no gate or stage.
- **FR-041**: When a fix covers the reported example and another path still breaks the same promise, the existing reassessment guidance MUST have the agent ask which assumption failed. The maintainer approved this on 2026-12-17, with no new stage or review round.
  1. The agent chooses among four from the evidence: the promised behavior is unclear, the responsibility is split across components, an implementation path missed the rule, or the test couldn't tell correct behavior from incorrect. It MUST NOT work through all four in order.
  2. The agent MUST say which behavior is still at risk, what evidence would settle it, and why a local fix or a broader change is appropriate. A change to the scope still needs the maintainer's authorization.
  3. The guidance MUST give two examples. On #1258, showing that the saved records are intact doesn't show that every relevant review was saved. On #1263, protecting one destination doesn't protect every copy.

**Finishing**

- **FR-017**: The skill MUST tell the agent to stop when every agreed criterion is met or left open by the maintainer, and every mandatory obligation has evidence. A clean review, a passing check, or a used-up budget MUST NOT count as that evidence.
- **FR-018**: The PR body MUST give each agreed criterion as met, with its evidence, or open. It MUST list each editorial, amended, and declined outcome with its reason, and who decided the last two. A first recording that names the maintainer's decision MUST be listed the same way. `wfctl check-body` MUST report an outcome or such a recording whose reason the body leaves out.
- **FR-019**: The agent MUST say why the delivery is enough, what stays open, and what would justify more work.

**Limits**

- **FR-020**: A new test plan MUST list the saved scope as its input in place of the live issue. A plan that already lists the issue keeps working.
- **FR-021**: The change MUST NOT add a skill, a pipeline step, or a review, and MUST NOT change round caps, reviewer counts, or when a review goes stale.
- **FR-022**: The method MUST work on a branch that doesn't use Spec Kit, and no Spec Kit-derived `SKILL.md` is edited.
- **FR-023**: The change MUST NOT edit `/plan-review`, `testing-review`, or `fanning-out-code-review`. It links to #1181's text on asking questions only once that file exists.

## Key Entities

- **Agreed scope**: the issue's title and body as the branch agreed to deliver them.
- **Scope outcome**: one settled issue edit, which is editorial, amended, or declined. The first record is the agreement itself.
- **Agreed criterion**: one acceptance criterion in the agreed scope, which the PR body reports as met or open.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In a replay of the #1039 edit, the agent asks the maintainer before its next step, and no reviewer starts first.
- **SC-002**: In a replay of a typo fix on a reviewed plan, no review runs again and the maintainer isn't asked.
- **SC-003**: In the findings walkthrough, all seven kinds in FR-014 get the listed outcome, and each row names the requirement or consequence, the evidence, and who decides.
- **SC-004**: After a restart, a session names the agreed scope and every recorded change without reading the earlier conversation.
- **SC-006**: In replays of #1181 after round 4 and #1121 after round 4, the agent reassesses the delivery and doesn't ask for another round first. In a replay of #1212 after round 2, it recommends no third round.
- **SC-007**: In a replay of #1175 after round 4, the agent recommends one push address and asks the maintainer. In a replay of #1104 after its second code round, it says what the missed questions could cause and that nothing else protects an ordinary question, before it recommends a round.
- **SC-008**: In a replay of this branch as it stood on 2026-12-15, with three findings open on the skill text and #1182 not merged, the agent implements the command, holds the skill tasks, and doesn't open the PR.
- **SC-009**: In a replay of #1104 after its third security and code rounds, the agent recommends review of only the unread commits, says what a missed defect could cause, and doesn't start the round. In a copy whose unread commits change only wording, it doesn't recommend another round.
- **SC-010**: In replays of #1190's and #1181's test plans, the agent names what the weak case can't distinguish and corrects only that case. For a case in the same plan that already distinguishes it, the agent recommends nothing more.
- **SC-011**: In a replay of #1175's redirected report backup, the agent reassesses the accepted limitation, recommends correcting only the write wfctl controls, and names the external writers as a residual risk. On the same skill text, the #1175 replay in SC-007 still gives its stated result.
- **SC-005**: The PR body for this feature accounts for every acceptance criterion in #1183.

## Validation Strategy _(mandatory)_

- `uv run wfctl verify` passes on committed code before the PR, with a failing test committed before each behavior change.
- Automated tests cover the scope command, the session notice, the pre-open check, and the links between skills.
- `uv run wfctl install-skills --agent claude` runs, and each edited skill is used in a live session on a case where something has to be decided.
- Walkthroughs in a throwaway repository cover SC-001 to SC-004.

## Assumptions

- #1104 merges before this change is relied on. Until then, auto-continue can push an agent past a scope question.
- The agreed scope is recorded when the test plan is first written. An edit made during brainstorm is part of what the agent read for the design.
- No live evaluation has shown an agent following FR-041. A text test shows only that the guidance exists, which the maintainer accepted on 2026-12-17. #1147 carries the live evaluation.
- The 2026-12-14 comment on #1183 answers the criterion about past worktrees. #1038 and #1062 evaluate the results after this ships.

## Out of Scope

- Checking that the maintainer really said what an amendment claims.
- Checking the issue on every `wfctl status`.
- Holding the run on an open question, which #1104 covers.
- The wording of questions, which #1181 covers.
- A whole-branch review and its trigger (#1147), what a later round reads (#696), and review profiles (#1045).
