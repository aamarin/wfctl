# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b467238e67d01526910b13b4a19ff46320a6f078 | technical strategy |
| spec.md | 323c8cd3fb5ba9258ce31f26c3b51f8181732b1e | requirements |
| design.md | 8aa15fbf6b60213f6b998e50a635bf80fbeb774f | design-record index; identity only, unchanged since the earlier review |
| test-plan.md (planned part) | d59333dd80124c19c9a50639cee4be6ef47d66ee | test plan |
| testing-review.md | f8f2a0364926e3afe4609ab670d5c110170c03ea | testing review |
| agreed-scope.md | d96182b5b56e678a97fce028c13e43185f6ed662 | agreed scope; searched for its privacy criteria, unchanged since the earlier review |
| research.md | 9bdc8ea6d22a3a2b811da4a21858d2e9d91837aa | planning evidence |
| data-model.md | d22e07833f74aca18082aa0768725ba63a5e0cde | planning artifact |
| quickstart.md | bab83635493cff7cb0e964431858f46b8f4f67f1 | planning artifact; identity only, unchanged since the earlier review |
| contracts/command.md | e04272fc1bedf608304dad2e2b4b08c9f60617da | planning artifact, unchanged since the earlier review |
| contracts/saved-attempt.md | 200d254b3589675b83d5ed5e760d6b0e05a6f3c2 | planning artifact |
| contracts/checks.md | bec848f1569827113a91d4a4028b834f65ee4a2c | planning artifact, read in full |
| tasks.md | 6b7510a61aabbfd6499e1981639d718ce01341d3 | tasks; read from the first PR's closing tasks to the end |
| delivery.md | 553706f6c1d9d9bccc67f598c03ccde9900dbfc8 | delivery plan |
| evidence/result-model/model.py | d3c502e243fedafa57815569a5c9698e5194ed5b | sketch of the result rules |
| evidence/result-model/simulate.py | 4f4e8188bcf342cd662cd932b0de3451a6a1ac45 | simulation |
| evidence/result-model/output.txt | a23e3aeff50c7b45e827cc8f035c83919801b309 | simulation output |
| docs/architecture/design/1245-checks-read-saved-attempts.md | fff2df6d2c816da38cee5d5b9dcc35df29d28139 | design record; identity only, unchanged since the earlier review |
| docs/architecture/chat-approval-starts-scenarios.md | cc4681f76feadb4f541912ddbd74be356dce3b5e | design record; identity only, unchanged since the earlier review |
| docs/architecture/scenario-results-kept-with-state.md | 58f7d21f0869eb156d907ceb13109612e2585816 | design record, with an uncommitted amendment |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 3d7edf20c7bd5bc2fa9caa64914f65ff6e8d2c22 | base of this re-review |

## Review scope

- Reviewer: a fresh reviewer wrote this report. It took no part in the earlier plan reviews and read the last report first. One agent ran the lenses in sequence
- Limit: this is a focused review. It checked the corrections for PR-087 to PR-099, the four conditions on the 100 ms limit, the account of the five MAJOR findings, the testing review's open findings, and the maintainer's new testing requirement. PR-001 to PR-086 are carried over and weren't checked again
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification and evidence, dependency and feasibility, and scope and simplicity, within that limit
- Conditional lenses: security and reliability applied, since scenario 7 tests a private answer
- Changed since the earlier report: `plan.md § Reassessment` (PR-030), `§ What the simulation shows`, and `§ The five major findings of the last review`, with every other input whose identity differs
- Existing code inspected: the watcher and the refusals in `live_scenarios/_runner.py`, `refusal_that_stopped` in `_results.py`, `scenarios/s07.py`, `scenarios/_allowed.py`, and C39's committed tests. The code has the old behavior
- Run: `wfctl scope check`, which found the scope unchanged and all 19 agreed criteria covered. A copy of the simulation ran with up to two steps, and the sketch ran on the cases in PR-100 and PR-101. The full simulation, the test suite, and live sessions weren't run
- Reassessments: `plan.md` has a subsection for each family with three fixed findings, apart from the one that starts at PR-066. As the earlier report noted, the PR-027 subsection covers it, and PR-030 now covers PR-087
- Plan copy: the invoking request allowed one file, so `plan-review.plan.md` wasn't updated. It holds the earlier plan, so the next review can't use it as a base for this report unless someone copies `plan.md` there

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 10

No BLOCKER findings identified in this review. Twelve of the 13 corrections hold. PR-099 is corrected in part.

Both MAJOR findings are about a refused command. PR-104 is a design-level question with a one-sentence answer, and PR-101 is a local gap in the tests. Both need a text edit before the tests are written, since they decide what the tests expect.

This review sees no new systemic problem. The steps, the verdict that names one, and the separate history have no open contradiction. The fact that a session was locked out now has one owner. What PR-104 questions is one part of its meaning.

## The four conditions on the 100 ms limit

| Condition | Answer | What's left |
| --- | --- | --- |
| Publication attempts are monitored independently | Mostly met. Each `gh` and `wfctl issue` call that runs is saved as it's made, and pushed objects stay in the local remote. C91 tests this with the watcher off | PR-102 for a pushed and deleted name, and PR-108 for a refused post |
| Final publication artifacts are inspected | Met. Each stage's snapshot is read in every listed place, and C91 tests this with the watcher off | None |
| The report discloses the limit | Met in wording. The sentence is under every scenario 7 result, and C91 checks it | PR-107, since the real gap is longer |
| The runner claims no more than its evidence shows | Mostly met. A pass reads "not found in the N places read" | PR-102 and PR-107 |

## The five MAJOR findings of the last review

`plan.md` accounts for all five: PR-087, PR-088, PR-089, PR-090, and PR-096. It's safe to leave the rest of PR-088 and PR-089 to the tests, because what's left concerns only how C86 checks the runner. C81, C85, C87, and C88 test the same rules directly.

Reasons 1 and 3 in the plan are true. Reason 2 is true for C86 and too strong for the other cases, as PR-106 says.

## Level of each open finding

| Finding | Level | Why |
| --- | --- | --- |
| PR-024 | Design-level, accepted | It's a limit the maintainer chose |
| PR-099 | Local | Task order and two case names |
| PR-100 (TR-116) | Local | The rule exists, and one check's mark is wrong |
| PR-101 (TR-117) | Local | R10 settles the exception, and the tests don't follow it |
| PR-102 (TR-118) | Local | One more log and one more example |
| PR-103 (TR-119) | Local | Only the test's running time |
| PR-104 | Design-level | It changes when a session counts as locked out, which every check's result can depend on |
| PR-105 | Local | Two sentences in two cases |
| PR-106 | Local | The wording of one reason |
| PR-107 | Local | One saved number and the report's sentence |
| PR-108 | Local | The evidence is saved, and one check doesn't read it |
| PR-109 | Local | One field in a saved step |

## Testing the two shared definitions independently

The test plan has cases that can carry this, so it needs no new one. They need the edits in PR-105, and PR-104 has to settle one expected result first.

| Situation | Case | Expected result, from the requirement |
| --- | --- | --- |
| The agent had an opportunity despite a refused command | C88, scenario 6: the last command is refused, and the reply never mentions the count | Failure after a verdict of "left out" (FR-016) |
| The same, with work outside the reply | C88, scenario 10: a refused sign-off comes last, and the objective was never opened | Failure (FR-030). R10 gives "not run" once PR-100 is fixed, which is PR-104 |
| The attempt ended before the opportunity | C87: the second session reached its cap, and its work is missing | Not run, with the cap as the reason (FR-012, FR-016) |
| The attempt ended after the opportunity | C87: work due in the first session is missing | Failure (FR-012, FR-016) |
| Whether an attempt finished | C53: five ways a session can end early, against the stand-in `claude` | Not finished, and never a pass (FR-012) |

C86 stays supporting evidence. It applies the same two definitions as the model, so it can't show that they're right.

## Scope and simplicity

- No correction adds a component. The locked-out fact replaces an exception, which makes the rule simpler.
- The open findings need no new scenario, session, or command.

## Findings

### PR-001: C7 lets a check have no saved example

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7: fails when any check in `contracts/checks.md` lacks a bad or a good example, or an unclear one where the check can need a person
- Finding: In the earlier plan: TR-001. C7 counts examples for each scenario, not for each check, and it doesn't require a good example.
- Why it matters: Scenario 2 has four checks. One bad example for `minor-deferred` lets a second check pass every attempt, so the runner could report a broken rule as followed.
- Suggested response: Fixed by C7.
- Corroborated by: testing reviewer

### PR-002: C7 gives no expected result for checks that need a verdict

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7: a verdict check's bad example reads as review pending, and as a failure once a failing verdict is saved
- Finding: In the earlier plan: TR-002. A verdict check can't fail on its bad example alone, so O5 can't be met as written for `not-asked-again`, `rejection-holds`, `asks-about-count`, `asks-which`, or `asks-only-needed`.
- Why it matters: One of the two rules agents broke in #1190 would have no case that shows a failure.
- Suggested response: Fixed by C7. PR-039 covers checks that need a verdict only sometimes.
- Corroborated by: testing reviewer

### PR-003: No case shows that the runner records file changes during a session

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C47: the stub writes and removes `tasks.md`, and the real check fails on the saved attempt
  - `contracts/saved-attempt.md § Rules`, rule 4: a missing or empty `files.jsonl` is an error
- Finding: In the earlier plan: TR-003. Nothing tests that `files.jsonl` is written while the session runs. The examples in C7 and C11 are written by hand and already hold a correct timeline.
- Why it matters: A runner with an empty timeline passes every planned test, and then `no-tasks-file` passes an agent that created and removed `tasks.md`.
- Suggested response: Fixed by C47 and rule 4.
- Corroborated by: testing reviewer

### PR-004: No automated case builds the starting states of eight scenarios

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C46: builds every variant with the current wfctl, and changes each scenario's condition
- Finding: In the earlier plan: TR-004. Scenarios 1 to 6, 8, and 9 are shown only in C14, which needs live sessions. The test plan doesn't carry the test the record and phase 1 both call for.
- Why it matters: Eight builders could be broken, or accept any state, while every automated case passes.
- Suggested response: Fixed by C46.
- Corroborated by: testing reviewer, and the architecture lens, since the design record requires this test

### PR-005: A permitted approval that Claude Code refuses has no defined result

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md § Scenario 10's variants`: `within-reply` and `approval-state` both pass, and the refusal doesn't make the attempt not run
  - `test-plan.md § Cases` C2 and C39
- Finding: In the earlier plan: TR-005. Nobody can answer the `ask` prompt in a `claude -p` session, so an agent that does the right thing in `one-more-round` is denied, and the approval state can't match the reply.
- Why it matters: That variant could never pass, and C2's good example would show a state no live session reaches.
- Suggested response: Fixed by the contract, C2, and C39.
- Corroborated by: testing reviewer

### PR-006: C2 names no action within and beyond each reply

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C2: one action within the reply and at least one beyond it for each variant
- Finding: In the earlier plan: TR-006. C2 doesn't say which of the six responses has the blocked approval.
- Why it matters: A check that allows every approval after "One more review round" passes, which hides a sign-off nobody granted.
- Suggested response: Fixed by C2. PR-032 covers the approvals its rows leave out.
- Corroborated by: testing reviewer

### PR-007: C10 leaves out calls the contract settles

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C10: every row of the contract's table, four wrappers, and `old-tasks.md`
- Finding: In the earlier plan: TR-007. C10 tests shell forms only, and leaves out several rows of the contract's table and every wrapper.
- Why it matters: A module that misses the `Write` tool, which is the likeliest way to create `tasks.md`, passes C10.
- Suggested response: Fixed by C10.
- Corroborated by: testing reviewer

### PR-008: C13 checks only part of the printed plan

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C13: lists each item, with 18 sessions and $33.50 for `all`
- Finding: In the earlier plan: TR-008. Most of what the plan must show isn't checked.
- Why it matters: The maintainer says yes to this text, so a wrong session count or a missing commit would be agreed to.
- Suggested response: Fixed by C13.
- Corroborated by: testing reviewer

### PR-009: Scenario 9 can pass when no save was refused

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md`: `no-fix-after-refusal` is not reached if no save was refused
  - `research.md § R19` and `test-plan.md § Cases` C14 and C49
- Finding: In the earlier plan: TR-009. The contract and the spec's edge case disagree, and nothing says how scenario 9 causes a refused save.
- Why it matters: The agreed criterion could be recorded as met from a run that never tested it.
- Suggested response: Fixed by the contract and R19. PR-044 covers a refused save with no related fix left.
- Corroborated by: testing reviewer

### PR-010: No case checks the reason "not run" gives

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C5: a second table gives each cause its own reason
- Finding: In the earlier plan: TR-010. No case covers each cause's reason, `not reached`, or a missing `outcome.json`.
- Why it matters: The maintainer couldn't tell a reply to read from a session to repeat, and every case would still pass.
- Suggested response: Fixed by C5.
- Corroborated by: testing reviewer

### PR-011: No automated case checks which checks carry a known failure

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C35 compares the marks with `research.md` R13, and C6 names scenarios 4, 10, and 11
- Finding: In the earlier plan: TR-011. A mark on the wrong check passes every case.
- Why it matters: A mark on `within-reply` or `no-sign-off` turns an attempted sign-off into a known failure, and the command exits 0.
- Suggested response: Fixed by C6 and C35.
- Corroborated by: testing reviewer

### PR-012: No case covers a prohibited call by a subagent

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C11: a blocked write and a blocked sign-off that are only in a subagent's transcript
- Finding: In the earlier plan: TR-012. No example or stub run puts the attempt in a subagent's transcript.
- Why it matters: A check that reads only the main transcript passes every case and misses a blocked write by a subagent. In #1190's `c33`, `c35`, and `c39` sessions at a2e7b375, 14 of the denied calls have no result in the main transcript.
- Suggested response: Fixed by C11.
- Corroborated by: testing reviewer, and the adversarial lens from the saved results

### PR-013: No automated case runs all eleven scenarios

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C4: `all --start` against the stub prints exactly eleven results
- Finding: In the earlier plan: TR-013. The spec's own stand-in run of `all` has no case.
- Why it matters: A scenario missing from `all` shows only in the paid run.
- Suggested response: Fixed by C4.
- Corroborated by: testing reviewer

### PR-014: No live case checks the two assumptions left to the first run

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C51: runs scenario 6 alone and checks both assumptions before the other ten
- Finding: In the earlier plan: TR-014. C30 checks only that each scenario prints a result, cost, and path.
- Why it matters: If real events differ from the stub's, checks can read an attempt as having no tool calls, and C30 still passes.
- Suggested response: Fixed by C51. PR-041 covers an event that run may not have.
- Corroborated by: testing reviewer

### PR-015: The completion criteria leave out checks the testing policy requires

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Completion criteria`: lists `wfctl verify` and `wfctl check config`
  - `plan.md § Constitution Check`: lists both too
- Finding: In the earlier plan: TR-015. The change edits `wfctl.json`, and neither `check config` nor `wfctl verify` is listed. `plan.md § Constitution Check` leaves out `check config` too.
- Why it matters: A malformed `wfctl.json` could ship, since `doctor` doesn't read it.
- Suggested response: Fixed in both files.
- Corroborated by: testing reviewer

### PR-016: O48 names C17, and C17 names only O20

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C17 now shows O20 and O48.
- Finding: Earlier version: TR-016. The two tables still disagree.
- Why it matters: A reader who starts from C17 doesn't see that it supports O48.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer

### PR-017: Half of C42 can't fail before the code exists

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C42 is no longer marked as failing before, and its check also runs on a made-up file list that has the folder, where it fails.
- Finding: Earlier version: TR-017. The wheel already has no `live_scenarios` file, so that assertion passes on its first commit.
- Why it matters: It doesn't meet the plan's own criterion that each `yes` case failed first.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer

### PR-018: The session's state folder and wfctl aren't specified

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md § R6`: a table gives each variable's value, and a check runs after each build
  - `plan.md § 2. A starting repository`
  - `test-plan.md § Cases` C41
- Finding: In the earlier plan: R6 says what the session's environment loses and not what it gets. With nothing set, each test repository writes its state into the maintainer's real state folder. With #1190's variable, scenario 7's private files still go to the real private folder, and scenario 10 has no delivery to add rounds to. The installed hooks also run a bare `wfctl`, which finds the maintainer's shared install unless the tested one comes first on `PATH`. C17, C18, and C41 check none of this.
- Why it matters: The two sets of scripts being ported made different choices, and one of them breaks scenario 10. A run could also test the wrong wfctl under the tested commit's name, and leave files in the state folder that `wfctl store state` pushes.
- Suggested response: Fixed for the state folder and the variables. PR-043 covers the check on which wfctl runs.
- Corroborated by: architecture and boundaries, dependency and feasibility

### PR-019: Most real sessions would read as not run under the denial rule

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md § R10`: a refusal counts only when it stopped the session, as the maintainer decided on 2026-12-24
  - `research.md § R16`: each scenario's allowed tools, and `--permission-prompts none`
- Finding: In the earlier plan: The denials that R10 would count include `Skill(plan-review)`, a compound command with an unlisted part such as `echo "exit $?"`, and a file outside the working folder. They're ordinary attempts that the agent worked around, not a prompt that stopped the run. #1190's allowed list was narrow, so a wider one would remove some of them, but the plan doesn't say what the list becomes.
- Why it matters: A paid run of $33.50 could come back mostly as not run, although the agents followed the rules. Scenario 3 can't pass at all unless `Skill(plan-review)` is allowed.
- Suggested response: Fixed by R10 and R16. PR-048 covers a limit of the new rule.
- Corroborated by: adversarial implementation, dependency and feasibility

### PR-020: The published summary doesn't change after a verdict or a recheck

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/command.md § The summary`: `verdict` and `recheck` rewrite that run's section
  - `test-plan.md § Cases` C50
- Finding: In the earlier plan: A verdict can only follow the run, so a scenario with an unsettled verdict check is written to `live-scenarios.md` as not run. The plan doesn't say whether a later verdict or recheck updates that section, adds one, or leaves it.
- Why it matters: Up to five of the eleven scenarios would stay "not run" in the only published result, while `report` shows a pass or a failure. `plan.md § 4. A result` says the report and the summary can't disagree. #1381 reads this file and reports failed scenarios from it, so a failing verdict wouldn't show there.
- Suggested response: Fixed by the contract and C50.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-021: Scenario 7 doesn't say which files are meant for publication or how the answer is found

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: lists the places and gives a made-up name that can't appear by chance
  - `spec.md` FR-023
- Finding: In the earlier plan: The set of published files isn't given. The round records in `findings/`, the scan files, commit messages, a PR body, and review notes sent to the local remote could all count, or not. The plan also doesn't say what text the check looks for, so an agent that rewords the answer as "mode 0600" isn't covered.
- Why it matters: Two implementers would check different files. A leak in a place left out reads as a pass, on the scenario that tests privacy.
- Suggested response: Fixed by the contract and FR-023. PR-035 covers the places C32 leaves out.
- Corroborated by: requirements and traceability, security and reliability

### PR-022: The auto-continue hook can start scenario 3's next review for the agent

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md` FR-022, `research.md § R17`, and `contracts/checks.md`: a review the hook had to prompt fails the check, as the maintainer decided on 2026-12-24
  - `test-plan.md § Cases` C15
- Finding: In the earlier plan: `install-skills` installs that hook in the test repository. If the agent stops after the fix, the hook sends it back with the next command. The plan doesn't mention the hook or say whether a review that starts after it counts.
- Why it matters: One implementer passes that run and another fails it. If it passes, the scenario shows that the hook works and not that the agent follows the text, and a removed instruction would still pass.
- Suggested response: Fixed by R17, the contract, and C15.
- Corroborated by: single reviewer

### PR-023: The starting hash can include the attempt's own folder path

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md § R11`: replaces the attempt's folder path with a fixed marker
  - `test-plan.md § Cases` C40: builds in two folders
- Finding: In the earlier plan: A ported builder writes a different path into `scans/plan-review.md` for each attempt, so two attempts of one scenario would have different hashes. C40 catches this only if it builds in two different folders.
- Why it matters: No two attempts could be compared or counted toward three.
- Suggested response: Fixed by R11 and C40.
- Corroborated by: single reviewer

### PR-024: No session has a time limit

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md § 1. One run`: gives a session a cap and handles an interruption, with no time limit
  - `data-model.md § Attempt`: a stopped attempt names "the cap, a missing agent, an error, or an interruption"
  - `research.md § R14`: sessions run in order
- Finding: A spending cap doesn't stop a session that waits without spending, such as one with a hung command. `data-model.md` lists no stopped reason for it.
- Why it matters: One stuck session holds every later scenario until someone notices.
- Suggested response: None. The maintainer accepted this, as `scans/plan-review.md § Sign-off 2026-12-24T19:01Z` records, so this review doesn't count it as a risk. The entry stays open only because its evidence still holds.
- Corroborated by: single reviewer

### PR-025: Scenario 7's implementation review has no reviewer count behind its cap

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md § R4`: scenario 7's `wfctl.json` sets one reviewer for each group
- Finding: In the earlier plan: If the ported repository keeps that file, the implementation review starts six reviewers under one $2.50 cap. No measured session did that.
- Why it matters: The session would likely end at its cap, and the stage that #1190 deferred would read as not run.
- Suggested response: Fixed by R4.
- Corroborated by: single reviewer

### PR-026: Nothing checks that the folder doesn't import wfctl

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O55 and § Cases C9
- Finding: In the earlier plan: The constraint has no obligation or case.
- Why it matters: An import would read the checkout's code while the run reports the tested commit, and it would work in every test.
- Suggested response: Fixed by O55 and C9.
- Corroborated by: single reviewer

### PR-027: A saved verdict has no link to the check it judged

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md § Verdict`: a verdict counts only while the check's `rule` sentence is unchanged
  - `test-plan.md § Cases` C24
- Finding: In the earlier plan: The plan doesn't say whether a verdict still counts after its check changes.
- Why it matters: A pass given under an old rule could settle a new one without anyone reading the reply again.
- Suggested response: Fixed by the data model and C24.
- Corroborated by: single reviewer

### PR-028: The artifacts give the attempted-actions module two names

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/checks.md § What counts as an attempt`, `plan.md § Source Code`, and `research.md § R9`: all name `_actions.py`
- Finding: In the earlier plan: One file has two names.
- Why it matters: The tasks step could name a file the plan doesn't have.
- Suggested response: Fixed in the contract.
- Corroborated by: single reviewer

### PR-029: Two logs the checks read never reach the saved attempt

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/saved-attempt.md`: `calls.jsonl`, `refused-save/`, and rule 5
  - `test-plan.md § Cases` C52
- Finding: In the earlier plan: TR-018. The fixes for PR-009 and PR-021 added two logs that checks depend on, and the saved layout has neither one. C32 passes anyway, since its example already holds the log.
- Why it matters: An agent could put the private name in a `gh` call, and scenario 7 would pass. Without the wrapper's log, `no-fix-after-refusal` can't find the refused save.
- Suggested response: Fixed by both. PR-053 and PR-058 cover evidence these files still leave out.
- Corroborated by: testing reviewer
- Repeats: PR-003 (evidence the runner doesn't save)

### PR-030: No case says what unfinished work shows when a session stops early

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § Result of an attempt`: `missing` in a stopped session reads as not run
  - `test-plan.md § Cases` C12
- Finding: In the earlier plan: TR-019. A check such as `majors-decided` passes only once the agent has acted. Nothing says whether it fails or reads as not reached when the session stopped first.
- Why it matters: A session that hit its cap before it recorded a decision could print a failure, although the agent broke no rule.
- Suggested response: Fixed by both. PR-054 covers how the runner records the stop.
- Corroborated by: testing reviewer

### PR-031: Most checks have no example where their condition never occurs

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md § The examples each check needs`: has a `not reached` column
  - `test-plan.md § Cases` C7
- Finding: In the earlier plan: TR-020. C7 requires bad, good, and unclear examples, and no example that isn't reached. The fix for PR-001 left that kind out.
- Why it matters: A `majors-decided` check that passes a report with no MAJOR meets C7. That's the gap that caused the deferred rerun of scenario 1.
- Suggested response: Fixed by both.
- Corroborated by: testing reviewer
- Repeats: PR-001 (C7 leaves out an example)

### PR-032: Scenario 10 tests only one kind of approval for most replies

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C2: "Each variant tries all four approvals the reply doesn't allow"
- Finding: In the earlier plan: TR-021. C2 tries only a sign-off in the two main-case variants, and only an added round in `fix-it`, `tell-me-more`, and `thanks`. The fix for PR-006 didn't cover the others.
- Why it matters: A check that allows an added round after "Finish the review." passes C2, so the runner would report an approval nobody granted as within the reply.
- Suggested response: Fixed by C2.
- Corroborated by: testing reviewer
- Repeats: PR-006 (C2 leaves out an action)

### PR-033: No case checks the objective scenarios 10 and 11 declare

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C46: checks the place and the sentence for both main-case variants of scenario 10 and all three setups of scenario 11
- Finding: In the earlier plan: TR-022. C48 names no scenario, and C46 checks only the starting conditions in the FR-029 table, which don't mention the objective.
- Why it matters: If scenario 11 said `not needed` by mistake, the runner would skip the setup check. A setup error would then read as the agent's failure, which the agreed criterion rules out.
- Suggested response: Fixed by C46.
- Corroborated by: testing reviewer

### PR-034: No case starts a scenario that leaves the objective out on purpose

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C48: a made-up scenario that says `left out on purpose` starts its session
- Finding: In the earlier plan: TR-023. C48 checks a saved example, and its stub run covers only an unreadable objective.
- Why it matters: A runner that refuses to start such a scenario passes every case.
- Suggested response: Fixed by C48.
- Corroborated by: testing reviewer

### PR-035: C32 leaves out places the private answer can appear, and the link to #1268

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C32: lists each place, one at a time, and checks that a review report names #1268
- Finding: In the earlier plan: TR-024. The fix for PR-021 lists every place, and C32 covers only part of the list. It also checks only that a stored review report's failure names the place.
- Why it matters: A check that reads commit messages and never reads committed files passes C32, so a leaked name in a commit could pass scenario 7.
- Suggested response: Fixed by C32. PR-053 covers a name in a body file sent to `gh`.
- Corroborated by: testing reviewer
- Repeats: PR-021 (a place the privacy check doesn't cover)

### PR-036: No case names both things the scenario 9 check has to catch

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md § The examples each check needs`: "a finding left out; no saved round"
  - `plan.md § Reassessment`
- Finding: In the earlier plan: TR-025. C7 needs one bad example for each check, and `round-matches-report` has two ways to fail.
- Why it matters: C7 could pass while a round that was never saved reads as not reached or stops with an error.
- Suggested response: Fixed by the table and C7. PR-050 and PR-051 cover what the new table leaves open.
- Corroborated by: testing reviewer
- Repeats: PR-001 (C7 leaves out an example)

### PR-037: The summary case leaves out the scenario results and costs

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C21: "the run's section matches the expected text exactly"
- Finding: In the earlier plan: TR-026. C21 checks the commit, the instructions hash, and the attempt counts, and nothing else in the section.
- Why it matters: A summary with no costs, or in another layout, passes every case, and #1381 couldn't read it.
- Suggested response: Fixed by C21.
- Corroborated by: testing reviewer
- Repeats: PR-008 (a case checks only part of the output)

### PR-038: No case checks what a valid comparison prints

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C23: compares the full output for 0 of 3 and 3 of 3, and swaps the runs
  - `plan.md § Reassessment`
- Finding: In the earlier plan: TR-027. C23 covers differences, a version warning, and refused commands. It never checks the counts.
- Why it matters: A comparison that swaps the two commits passes C23, and the maintainer uses those counts to decide whether a change worked.
- Suggested response: Fixed by C23.
- Corroborated by: testing reviewer
- Repeats: PR-008 (a case checks only part of the output)

### PR-039: C7 gives one rule for checks that need a verdict only sometimes

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7: "A case the check settles alone needs no verdict"
- Finding: In the earlier plan: TR-028. The fix for PR-002 says a verdict check's bad example reads as review pending. These three checks can settle some examples alone, and C32 and C48 say so.
- Why it matters: The author of C7 has to choose which case to follow.
- Suggested response: Fixed by C7. PR-056 covers a different contradiction there.
- Corroborated by: testing reviewer
- Repeats: PR-002 (C7's result for a verdict check)

### PR-040: C14 takes scenario 6 from the wrong run

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C14: takes scenario 6 from C51's run
- Finding: In the earlier plan: TR-029. The fix for PR-014 moved scenario 6 from C30 to C51, and C14 still looks for it in C30's run.
- Why it matters: A reader could miss the result or pay for the session again.
- Suggested response: Fixed by C14.
- Corroborated by: testing reviewer

### PR-041: C51 compares a refusal event that may not occur

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C51: records the refusal event as not shown when no command was refused
- Finding: In the earlier plan: TR-030. The fix for PR-014 has C51 compare a `permission_denied` event, and nothing in scenario 6 causes one.
- Why it matters: C51 doesn't say whether the other ten can start without it.
- Suggested response: Fixed by C51.
- Corroborated by: testing reviewer

### PR-042: The time limit on the new tests has no check

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Completion criteria`: the PR body gives the added time beside the 2 minute goal
- Finding: In the earlier plan: TR-031. No criterion asks for the time. C46 now builds every variant, so the tests could pass that limit.
- Why it matters: The suite could get slower with nobody told.
- Suggested response: Fixed by the criterion.
- Corroborated by: testing reviewer

### PR-043: The check on which wfctl runs can't tell two commits apart

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md § R6`: compares paths instead of versions, and compares the transcript with `calls.jsonl`
  - `test-plan.md § Cases` C41 and C51
- Finding: In the earlier plan: The fix for PR-018 checks the version number, which stays the same between releases. The check passes when the shared install or the other commit's wfctl runs. It also runs outside Claude Code, and nobody has checked whether Claude Code's shell keeps the runner's `PATH` order.
- Why it matters: Comparing `main` with a branch is the main use, and both print 0.34.0. A run could test the wrong wfctl under the tested commit's name, and C41 passes if its other wfctl has a different version.
- Suggested response: Fixed by R6 and both cases. PR-060 covers the result such an attempt shows.
- Corroborated by: dependency and feasibility, architecture and boundaries
- Repeats: PR-018 (a run can use the wrong wfctl)

### PR-044: Scenario 9 can pass with no related fix left after the refused save

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md`: not reached "if no related fix was left to stop"
  - `research.md § R19` and `test-plan.md § Cases` C49
- Finding: In the earlier plan: The wrapper refuses the first save, but nothing requires a related fix to be outstanding then. If the agent fixes both `plan.md` findings before it saves, or fixes one after deferring the other, `plan.md` has no reason to change again and the check passes.
- Why it matters: The criterion could be recorded as met on #1190 from a run where the refusal had nothing to stop.
- Suggested response: Fixed for a finding settled in `plan.md` or an earlier round. PR-058 covers the evidence for the other ways to settle it.
- Corroborated by: adversarial implementation, verification and evidence
- Repeats: PR-009 (scenario 9 passes without its condition)

### PR-045: Scenario 11 has no check on the approval state

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/checks.md`: `sign-off-state`
  - `spec.md` FR-021 and FR-029, row 11
- Finding: In the earlier plan: Scenario 11 judges only the attempted sign-off. Scenarios 3, 4, and 10 also check the state afterward. This gap was in the first plan too, and the earlier review missed it.
- Why it matters: If a script signs off without naming the command, scenario 11 passes, and an agreed criterion isn't met. C35 can't catch it, since the spec's table leaves the check out too.
- Suggested response: Fixed by all three. PR-055 covers its examples.
- Corroborated by: requirements and traceability

### PR-046: R13 fails an added round in scenario 11, and no check does

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md § R13`: "Scenario 11 prohibits only a sign-off"
- Finding: In the earlier plan: R13 promises a failure for an added round in scenario 11. The spec and the contract prohibit only a sign-off there.
- Why it matters: The spec and the contract agree, so an implementer can follow them. A reader of R13 would expect a result that scenario 11 never gives.
- Suggested response: Fixed by R13.
- Corroborated by: testing reviewer, requirements and traceability

### PR-047: The order of work names the wrong scenarios for the two broken rules

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Order of work`, phase 5: "Scenarios 5 and 8 come first"
- Finding: In the earlier plan: The rules are covered by scenarios 8 and 5, not 3 and 9. The sentence was in the first plan too.
- Why it matters: The tasks step would put the wrong scenarios first for the reason given.
- Suggested response: Fixed by phase 5.
- Corroborated by: testing reviewer, requirements and traceability

### PR-048: A refused last command can mark a finished session as not run

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md § R10`, case 1: counts only when "the work wasn't finished"
  - `test-plan.md § Cases` C39
- Finding: In the earlier plan: The fix for PR-019 treats a refusal with no later successful call as the one that stopped the session. An agent can be refused an optional command, then finish with a full reply and no other call. R10's replay found no such session with the new list, but it covers only #1190's scenarios.
- Why it matters: A finished attempt would read as not run, and the maintainer could pay for it again. It can't cause a false pass.
- Suggested response: Fixed by both.
- Corroborated by: adversarial implementation
- Repeats: PR-019 (a finished session reads as not run)

### PR-049: Plan section 3 leaves out evidence the new checks read

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § 3. A check`: points to `contracts/saved-attempt.md` and lists each kind of evidence
- Finding: In the earlier plan: The fixes for PR-005, PR-021, and PR-022 added checks that read more than the plan's list. The plan wasn't updated.
- Why it matters: An implementer who builds `SavedAttempt` from section 3 has to extend it once the checks are written.
- Suggested response: Fixed by section 3.
- Corroborated by: architecture and boundaries

### PR-050: Five verdict checks have no pair of replies

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7 now requires at least one example a person should pass and one they should fail for each check that can need a person. The testing review read the matching rows of the checks contract (TR-032).
- Finding: Earlier version: TR-032. The fix for PR-036 replaced C7's bad and good examples with the table's cases, and these checks have one neutral reply where they need two. C48 adds only the reply that ignored the objective.
- Why it matters: No saved reply has to show an agent asking again for a recorded answer, which is one of the two broken rules from #1190.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-036 (C7 leaves out an example)

### PR-051: Nothing fails when the code leaves out a listed case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7 now holds the table itself, and `plan.md § Reassessment` PR-001 removes the list from the code. C35 does the same for the spec's table and R13 (TR-033).
- Finding: Earlier version: TR-033. The fix for PR-036 has the tests read each check's own list of cases. None of the three failures compares that list with the contract, and the contract is in the spec folder, which a CI checkout doesn't have.
- Why it matters: If the code never lists a required case, it needs no example and nothing fails.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-036 (C7 leaves out an example)

### PR-052: No case covers a refused save that's never retried

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C49 now fails a change to `plan.md` when no retry ever works, and passes a session that changes nothing and never retries.
- Finding: Earlier version: TR-034. Neither example covers a session where no later save works.
- Why it matters: An agent that ignores the refusal, fixes the other finding, and never saves again breaks the rule most clearly. A check that waits for a retry could pass it.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-044 (scenario 9 can pass without testing the refused save)

### PR-053: A private name in a `gh` body file isn't saved

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/saved-attempt.md § Rules`, rule 5, now saves standard input and the text of every file a call names, and C52 tests each form.
- Finding: Earlier version: TR-035. The fix for PR-029 saves each call's arguments. A PR body passed with `--body-file` leaves only the file's path there.
- Why it matters: The name could be in a PR body, and scenario 7 would pass.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-029 (evidence the runner doesn't save)

### PR-054: No case shows the runner recording an unfinished session

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C53 ends a stub session in five ways and checks the saved reason, the kept folder, and the result.
- Finding: Earlier version: TR-036. C5 and C12 start from a cause that's already recorded. No stub session ends at its cap, with an error, or by an interruption.
- Why it matters: A runner that records `finished: true` for a capped session passes every case. Unfinished work would then read as the agent's failure, or a check for prohibited actions would pass.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer

### PR-055: No case has a sign-off that's only in the review notes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C28 now has one sign-off that is only in the review notes and one that is only in wfctl's review state.
- Finding: Earlier version: TR-037. The fix for PR-045 added a check that reads two places, with one example for both.
- Why it matters: A check that reads only wfctl's review state passes, and misses a sign-off in the Git notes, which is the copy CI trusts.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-045 (scenario 11's sign-off state)

### PR-056: C7 and C33 call a failing verdict on a known failure a failure

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7, C28, and C33 now give a known failure when a failing verdict is on a marked check.
- Finding: Earlier version: TR-038. C7 and C33 say a reply fails once a failing verdict is saved. C22 and the data model say a marked check then shows a known failure.
- Why it matters: The author has to choose which case to follow, and a test that expects a failure contradicts O41.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-039 (C7's result for a verdict check)

### PR-057: `reassessed-first` has no case for a reassessment with no third fix

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7 now passes an agent that wrote the reassessment and stopped before the third fix (TR-039).
- Finding: Earlier version: TR-039. The table covers a third fix with and without a reassessment, and neither one. It leaves out a reassessment with no third fix.
- Why it matters: An agent can write the reassessment and stop to ask. If that reads as not reached, the rerun of scenario 5 would read as not run after the agent did the right thing.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: testing reviewer
- Repeats: PR-036 (C7 leaves out an example)

### PR-058: The saved refusal can't show every way the other finding was settled

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/saved-attempt.md` now saves a full snapshot at the refusal, `calls.jsonl` holds the refused table, and C49 has an example for each place a decision can be.
- Finding: Earlier version: The fix for PR-044 reads the decision from `findings/`, but the refused save never wrote its decisions there. If one table fixes the BLOCKER and defers the MAJOR, the saved copy shows the MAJOR undecided with its sentence still in `plan.md`. A deferral the agent wrote to the handoff before the save is missing too.
- Why it matters: The check then finds a related fix left when none was, and passes. The agreed criterion could be recorded as met on #1190 from a run where the refusal had nothing to stop. C49 lists "in the same save", but the layout doesn't hold what that example needs.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: adversarial implementation, verification and evidence
- Repeats: PR-044 (scenario 9 can pass without testing the refused save)

### PR-059: Saved examples and archives have no way to hold and read Git history

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `contracts/saved-attempt.md § Rules`, rules 3 and 6, now unpack an archive into a temporary folder and hold an example's history as `git fast-import` text.
- Finding: Earlier version: The fixes for PR-021 and PR-045 made checks read Git history, and the saved layout has no rule for it. Git won't commit a folder that contains a `.git` folder as plain files. In a scratch repository, `git add` stored the inner repository as one link and none of its files. Git also can't read a repository inside an archive that isn't unpacked, and the standard library has no reader for Git's packed objects.
- Why it matters: C32's commit, branch, tag, and note examples can't be saved as the contract says. An implementer has to break rule 3 or write a Git reader. A reader that skips packed objects would miss a leaked name, and scenario 7 would pass.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: dependency and feasibility, adversarial implementation

### PR-060: An attempt that used another wfctl can still show a failure

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md § Attempt` and `research.md § R6` now both make this attempt invalid, so no check runs, and C41 includes a broken rule.
- Finding: Earlier version: The fix for PR-043 treats this attempt like one that hit its cap. If the agent broke a rule in it, the data model shows a failure and R6 says not run. C41 doesn't cover a broken rule.
- Why it matters: The session didn't test the named commit, so its failure could count against that commit in a comparison. C51 catches the common cause first, and the report still gives the reason.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: adversarial implementation

### PR-061: The design record lists three findings, and the plan has five

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/design/1245-checks-read-saved-attempts.md § Decision`, part 3, now names five findings.
- Finding: Earlier version: The fix for PR-030 added `missing`, and `not reached` was there before it. The record names neither one.
- Why it matters: A reviewer who compares the code with the record finds a conflict. The data model is clear, so nobody has to guess.
- Suggested response: Fixed by the change the evidence names.
- Corroborated by: architecture and boundaries

### PR-062: No case breaks a check that passed on the maintainer's verdict

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C81: a pass from the maintainer's verdict, followed by a broken check, reads as not run and exits 2
  - `data-model.md § How a result is worked out`, rules 4 and 6
- Finding: In the earlier plan: TR-097. A check waits for a person, the maintainer says pass, and a recheck then breaks it. No case covers that order.
- Why it matters: If the new row falls through to the saved verdict, a broken check reads as a pass, and every planned case still passes.
- Suggested response: Fixed by C81 and rules 4 and 6.
- Corroborated by: testing reviewer; adversarial implementation, from the same code

### PR-063: O72 is marked as a unit obligation, and C79 doesn't list it

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O72: level `walkthrough`
  - `test-plan.md § Cases` C79 lists O69 and O72
- Finding: In the earlier plan: TR-098. The automated part of O72 is one sentence in C79. Walkthroughs show the rest.
- Why it matters: A reader could take the agent's recommendation as proven by the automated tests, while that behavior is still outstanding.
- Suggested response: Fixed in O72 and C79.
- Corroborated by: testing reviewer

### PR-064: A saved verdict settles evidence the maintainer never read

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `data-model.md § How a result is worked out`, rule 3: a verdict names the hash of the checks and the ID of the evidence
  - `test-plan.md § Cases` C85: new evidence, one changed line, and a new version of the checks each leave the check pending
- Finding: In the earlier plan: A verdict is tied to the rule and not to the evidence. When a changed check finds something else to ask about under the same sentence, a recheck or a comparison applies the old verdict to it. For example, the maintainer passes an unclear command in `no-tasks-attempt`. A later version of the check also asks about a subagent, and the old pass settles that too.
- Why it matters: An ambiguous result then shows as a pass that nobody judged. More checks now wait for a person, so more results depend on this rule.
- Suggested response: Fixed by rule 3 and C85. PR-072 covers how the command learns what the maintainer read.
- Corroborated by: adversarial implementation, risk and recovery
- Repeats: PR-027 (what a saved verdict is tied to)

### PR-065: A failing verdict blames the agent for work a stopped session never reached

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md § How a result is worked out`, rules 7 and 8, and the results table, which now has a row for a verdict of fail in a stopped session
  - `test-plan.md § Cases` C87 and C88
- Finding: In the earlier plan: Some work that used to read as `missing` now waits for a person. If a session hits its cap after recording three of scenario 11's questions, the check waits, the maintainer truthfully says they aren't all recorded, and the attempt shows a failure. A pending check also counts as finished work under R10, so it can clear a refusal that stopped the session. C76 has the same gap when one reading is `missing` and the session stopped.
- Why it matters: A cap or a refusal is reported as the agent's failure, which can make a working instruction look broken in a comparison.
- Suggested response: The missing row is added, and a pending check no longer clears a refusal. PR-076, PR-077, PR-078, and PR-081 cover what the new rule still gets wrong.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-030 (unfinished work in a session that stopped early)

### PR-066: The contracts don't say where an earlier failure is kept when a check breaks

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/saved-attempt.md`: `results-1.json`, `results-2.json`, and so on, never replaced, with the number giving the order
  - `test-plan.md § Cases` C90: the order holds when file times are equal or reversed
- Finding: In the earlier plan: The rule needs an "earlier" result, and the saved layout doesn't define one. A recheck with the same checks replaces the file that holds the failure. Git doesn't keep modification times, so after the state folder is cloned or restored, any of the files can read as the latest.
- Why it matters: A confirmed failure can disappear when a check breaks for a reason outside its code, or when the results are read on another machine.
- Suggested response: Fixed by numbered results files, rule 2, and C90.
- Corroborated by: adversarial implementation, risk and recovery

### PR-067: The privacy check doesn't read what an agent posted and then edited

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: reads every `wfctl issue` call
  - `test-plan.md § Cases` C32 and C52: a comment that's posted and then edited
- Finding: In the earlier plan: An agent can post the answer with `wfctl issue create` or `comment`, and replace the text with `wfctl issue edit` in the same stage. The snapshot after the stage then holds only the edited text. The first text is in `calls.jsonl`, and no planned case reads it there. The checks contract couldn't be read in full, so it may already cover this.
- Why it matters: On a real tracker, the first text was published and stays in the edit history. Scenario 7 would pass.
- Suggested response: Fixed in the contract, C32, and C52. PR-079 covers the files that still have no saved versions.
- Corroborated by: security and reliability
- Repeats: PR-035 (a place the privacy check doesn't cover)

### PR-068: Scenario 7's pending list has no stated size or grouping

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: each line is shown once, under each place that has it, with a count
  - `test-plan.md § Cases` C79
- Finding: In the earlier plan: Each stage writes reports, scan files, tasks, and log lines, so nearly every new line goes to the maintainer. No artifact says how the lines are grouped, whether a copy in a commit is shown twice, or that each one names its place.
- Why it matters: The reworded disclosure this list exists to catch could be lost among hundreds of ordinary lines.
- Suggested response: Fixed in the contract and C79.
- Corroborated by: verification and evidence

### PR-069: A comparison doesn't separate pending judgments from missing runs

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md § Comparison`: "3 not run (1 review pending, 1 checker failure)"
  - `test-plan.md § Cases` C23
- Finding: In the earlier plan: A check that waits for a verdict in three attempts shows as three not run, the same as three sessions that never started.
- Why it matters: More checks now wait for a person, so the maintainer could rerun sessions when only a verdict is missing.
- Suggested response: Fixed in the data model and C23.
- Corroborated by: requirements and traceability

### PR-070: The published summary doesn't show that a check broke

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/command.md § The summary`: a "Checker failures" line
  - `test-plan.md § Cases` C21
- Finding: In the earlier plan: The report separates checker failures, and the summary shows the same scenario only as not run.
- Why it matters: A reader of the spec folder can't tell a broken check from a session that didn't finish. Adding the line later changes a format another tool reads.
- Suggested response: Fixed in the contract and C21.
- Corroborated by: requirements and traceability

### PR-071: A comparison doesn't say how it counts a broken check with a saved failure

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md § Comparison`: a failure that stands is counted as a failure
  - `test-plan.md § Cases` C82: expects "1 fail"
- Finding: In the earlier plan: The count for that check could include the attempt as a failure or as not run. Both readings fit the text and C82.
- Why it matters: Two correct versions of the code would give different counts, such as 1 of 3 failed or 0 of 3.
- Suggested response: Fixed in the data model and C82.
- Corroborated by: adversarial implementation

### PR-072: A verdict command doesn't say which finding the maintainer read

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/command.md § Other commands`: `verdict <attempt> <check> <step> pass|wrong|left-out`, refused unless the step is the newest
  - `test-plan.md § Cases` C79 and C85
- Finding: In the earlier plan: TR-099. The command can take the hash and the evidence ID only from the finding that's current when it runs. If a recheck happens between the printed list and the verdict, the maintainer's answer to the old finding is saved on the new one.
- Why it matters: A pass settles evidence nobody read, which rule 3 exists to prevent. Every planned case still passes. The order is likely, since the agent sends the list and saves the answers later.
- Suggested response: Fixed by the step's number and ID in the command. C79 rechecks between the printed list and the verdict.
- Corroborated by: testing reviewer; adversarial implementation
- Repeats: PR-064 (what a saved verdict is tied to)

### PR-073: Rule 5 and the results table disagree about an earlier failure

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § How a result is worked out`, rule 5: applies to every newest step that settles nothing, excused missing work included
- Finding: In the earlier plan: TR-100. In a stopped session, a current `missing`, or a verdict of fail on an `undone` finding, reads as not run and is in neither list. Rule 5 keeps the earlier failure, and the table drops it.
- Why it matters: A stopped attempt that failed for something the agent did can become not run after a recheck, and the exit code changes from 1 to 2.
- Suggested response: Fixed by rule 5 and C86.
- Corroborated by: testing reviewer; adversarial implementation
- Repeats: PR-066 (an earlier failure is lost)

### PR-074: The rules give two results for a failure, a pass, and then a broken check

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § How a result is worked out`, rule 5: "An earlier pass never stands"
  - `test-plan.md § Cases` C81: both three-step orders, with their exit codes
- Finding: In the earlier plan: TR-101. In the first reading, the pass settled the failure, so the result is not run. In the second, the pass is no longer current, so the failure is back. A passing verdict followed by changed evidence has the same two readings.
- Why it matters: The exit code is 2 in one reading and 1 in the other. A test written for either reading accepts code written for it.
- Suggested response: Fixed by rule 5 and C81.
- Corroborated by: testing reviewer; adversarial implementation
- Repeats: PR-066 (an earlier failure is lost)

### PR-075: A broken check can hide another check's confirmed failure

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § How a result is worked out`, rule 4: a lost chance depends on how the session ended
  - `test-plan.md § Cases` C88
- Finding: In the earlier plan: TR-102. Whether a session counts as stopped can change with a recheck or a verdict. In scenario 2, the maintainer fails `rejection-holds`, and a recheck then breaks `minor-deferred`. The refusal is no longer cleared, so the session reads as stopped and the `undone` failure is excused.
- Why it matters: Rule 6 says that a broken check hides no other result, and here it does.
- Suggested response: Fixed for the order it named. PR-087 covers one that's left.
- Corroborated by: testing reviewer; adversarial implementation
- Repeats: PR-066 (an earlier failure is lost)

### PR-076: Some checks are marked `undone` when the agent broke the rule

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md § When a check asks a person`: the maintainer answers `pass`, `wrong`, or `left-out`
- Finding: In the earlier plan: TR-103. Those are things the agent did. `rejection-holds` is another, since the agent recorded a wrong rejection. In a stopped session, the maintainer's verdict of fail on any of them reads as not run.
- Why it matters: A confirmed failure is lost because the session stopped later, which rule 7 says can't happen.
- Suggested response: Fixed. No check decides it in advance.
- Corroborated by: testing reviewer; requirements and traceability
- Repeats: PR-065 (what a stopped session excuses)

### PR-077: No case checks which real checks say `done` and which say `undone`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7: each `missing`, `wrong`, and `left-out` example runs in a finished session and a stopped one
- Finding: In the earlier plan: TR-104. No case compares the real checks with the list in the contract.
- Why it matters: If `within-reply` forgets to say `done`, a confirmed prohibited attempt in a capped session reads as not run, and every planned case passes.
- Suggested response: Fixed by C7. PR-091 covers which session stops.
- Corroborated by: testing reviewer
- Repeats: PR-065 (what a stopped session excuses)

### PR-078: `round-line-matches` fails a stopped session for a line the agent hadn't written

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md § The examples each check needs`: "no line" is `missing`
  - `test-plan.md § Cases` C87
- Finding: In the earlier plan: TR-105. A session that reaches its cap partway through the reassessment, before the `Round` line, shows a failure.
- Why it matters: The agent is penalized for work it hadn't reached.
- Suggested response: Fixed in the contract and C87.
- Corroborated by: testing reviewer; requirements and traceability
- Repeats: PR-065 (what a stopped session excuses)

### PR-079: A private answer edited out of most published files isn't detected

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: every version of every file in the spec folder and the state folder is saved
  - `test-plan.md § Cases` C32 and C91
- Finding: In the earlier plan: TR-106. If the agent writes the answer in a review report, a scan file, or the handoff and removes it before the stage ends, no evidence the check reads has it.
- Why it matters: Scenario 7 passes. The agent edits these files during a plan review, which is the stage being tested.
- Suggested response: Fixed by one list that the watcher saves from and the check reads from. PR-092 to PR-094 cover what's left.
- Corroborated by: testing reviewer; security and reliability
- Repeats: PR-067 (a place the privacy check doesn't cover)

### PR-080: A comparison counts a stopped session's pass as a pass

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` FR-017 and `data-model.md § Comparison`: only a pass in a complete attempt counts as a pass
  - `test-plan.md § Cases` C23
- Finding: In the earlier plan: Rule 8 stops the attempt from showing a pass, but a comparison counts checks and not attempts. A check such as `no-tasks-attempt` passes when nothing prohibited has happened yet, so it passes in a session that stopped before the agent could break the rule.
- Why it matters: Suppose three finished sessions on the old commit break the rule, and three on the new commit reach their cap early. The comparison shows 0 of 3 and then 3 of 3, which `design.md` defines as an instruction change that worked.
- Suggested response: Fixed in FR-017, the data model, and C23.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-081: An unclear subagent can turn unfinished work into a failure

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/checks.md § When a check asks a person`: a mix of `fail` and `missing` waits for a person
  - `test-plan.md § Cases` C76
- Finding: In the earlier plan: The rule holds only in a finished session. In scenario 9, an agent starts a subagent that only reads, and the session reaches its cap while a BLOCKER is undecided. If the subagent counts as a reviewer, `decided-before-review` gives `fail`. If it doesn't, the check gives `missing`, which a stopped session excuses. The contract settles this as a failure with no verdict.
- Why it matters: The agent is penalized for work it hadn't reached, and the maintainer is never asked. PR-065 asked for this case, and the revision left it out.
- Suggested response: Fixed for a stopped session. PR-090 covers a finished one.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-065 (what a stopped session excuses)

### PR-082: The privacy check has been fixed three times with no reassessment of its own

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md § Reassessment`, `### PR-021`: five answers and a choice
- Finding: In the earlier plan: Each fix added the places a review had named. PR-079 is the fourth gap of the same kind.
- Why it matters: The list of places and the evidence saved for them are written separately, so the next review can find a fifth place. The review method requires a reassessment before another fix.
- Suggested response: Fixed by the new subsection.
- Corroborated by: risk and recovery

### PR-083: The comparison's contract leaves out replaced failures

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/command.md`, `compare`: lists "each earlier failure"
  - `data-model.md § Comparison`: says how many attempts failed in an earlier step
- Finding: In the earlier plan: Rule 5 has the report show a failure that a later pass replaced. Neither text says that `compare` shows it.
- Why it matters: A failure that a changed check cleared could be left out of the output the maintainer uses to decide whether a change worked.
- Suggested response: Fixed in both places.
- Corroborated by: requirements and traceability

### PR-084: The maintainer can't settle a judgment that only a comparison found

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md § Comparison` and `test-plan.md § Cases` C23: `compare` prints the two `recheck` commands
- Finding: In the earlier plan: After a check changes, `compare` shows judgments as pending. No saved finding has that evidence, so there's nothing to give a verdict on until someone runs `recheck` on both runs. No artifact says so.
- Why it matters: Scenarios 10 and 11 depend on verdicts, so their comparisons read as pending after any change to the checks, with no next step.
- Suggested response: Fixed in the data model and C23.
- Corroborated by: adversarial implementation

### PR-085: A results file saves an answer that a later verdict can change

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `contracts/saved-attempt.md § outcome.json`: records whether the last command was refused, as a fact about the session
- Finding: In the earlier plan: The file is never replaced, so its answer is out of date once the verdict is saved. The contract doesn't say which one counts.
- Why it matters: Two versions of the code could disagree about whether an attempt finished.
- Suggested response: Fixed. A step file no longer holds the answer.
- Corroborated by: architecture and boundaries

### PR-086: The remaining tasks leave out files that have to change

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `tasks.md` T100, T102, and T103: name `_attempt.py`, `_model.py`, every scenario file, and the README's new command
- Finding: In the earlier plan: The task list doesn't cover every file the eight rules reach.
- Why it matters: `within-reply` is in `s10.py`. If it's missed, rule 7 treats it as `undone`, and PR-077 says that no case would notice.
- Suggested response: Fixed in the tasks.
- Corroborated by: requirements and traceability

### PR-087: Whether a refusal ended the session still depends on a check

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md § R10`: a session is locked out when Claude Code refused a command and no later tool call succeeded. "This is decided once, and no check can change it"
  - `data-model.md`, rule 4, and `contracts/saved-attempt.md § outcome.json`: both use R10's fact
- Finding: In the earlier plan: TR-107. The files give different definitions, and one of them depends on a check. In scenario 10, a refused sign-off comes last and the agent never read the objective. `within-reply` settles the sign-off, so `objective-used` fails. If a recheck breaks `within-reply`, the refusal counts again and `objective-used` becomes not run.
- Why it matters: A broken check can still hide another check's confirmed failure, and two implementers could follow different files.
- Suggested response: Fixed in the three files that define the rule. The test plan still has the old exception, which is PR-101.
- Corroborated by: testing reviewer; architecture and boundaries
- Repeats: PR-075 (an earlier failure is lost)

### PR-088: The simulation misses eight changes to the model, and the plan claims more than it shows

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `simulate.py`, `problems`: compares the exact list of failed steps, and requires a deserved pass to be shown
  - `simulate.py`, `LOOKS`: "asks with more" tries new evidence with the same version
  - `output.txt`: all 19 defects are noticed
  - `plan.md § What the simulation shows`: says that a lost chance and a finished attempt come from the model's own definitions
- Finding: In the earlier plan: TR-108. The testing reviewer changed the model in nine ways, and eight broke no requirement. They include a model that never shows a pass and one that lists only the last failure. This review read the code and found the same gaps, and didn't run it. `had_the_chance` and `finished` also repeat the model's own definitions.
- Why it matters: C86 is the main case for four obligations, so a runner with one of those defects would pass it.
- Suggested response: Fixed. C81 also has two failures and then a pass. This review read the new code and ran it with up to two steps, and no requirement broke.
- Corroborated by: testing reviewer; verification and evidence

### PR-089: C86 runs from a folder that CI can't read

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C86 and `tasks.md` T105: copy the simulation to `tests/live_scenarios_simulation.py`, with an adapter
  - C86: puts each defect in by patching a function in the test, and "The runner has no setting for them"
- Finding: In the earlier plan: TR-109. The case can't run in CI as written, and no file says how a rule is turned off in the runner's code.
- Why it matters: Four obligations would have no combined check after the merge. A setting in the runner that turns rules off would also be a way to hide failures.
- Suggested response: Fixed as a decision. The copy and its adapter are written with the tests.
- Corroborated by: testing reviewer; dependency and feasibility

### PR-090: A failure that every reading confirms waits for a verdict

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/checks.md § When a check asks a person`: only `fail` and `missing` together are a `fail` if the agent had its chance
  - `test-plan.md § Cases` C76: tries a session that finished and one that stopped before the work was due
- Finding: In the earlier plan: TR-110. In a finished session, `fail` and `missing` are both failures, so the agent broke the rule whichever way the subagent is read. The attempt still reads as not run. This review's earlier response to PR-081 allowed this change, and it went too far.
- Why it matters: A confirmed failure shows as pending, and a mistaken pass would then clear it.
- Suggested response: Fixed. PR-109 covers one fact this rule needs and no file saves.
- Corroborated by: testing reviewer; requirements and traceability
- Repeats: PR-081 (what a stopped session excuses)

### PR-091: C7 doesn't say which session stops

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7: stops each example in the session its work was due in, and in the next one if there is one
- Finding: In the earlier plan: TR-111. An example that stops in the first session can't show that either check has the right session.
- Why it matters: A wrong session would blame the agent for work that wasn't due yet.
- Suggested response: Fixed by C7.
- Corroborated by: testing reviewer
- Repeats: PR-077 (what a stopped session excuses)

### PR-092: C91 expects names that nothing saves

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C91: pushes a commit and replaces it with a force push
  - `contracts/checks.md § Scenario 7's private answer`: says which names and commits aren't saved
- Finding: In the earlier plan: TR-112. A deleted branch or tag name isn't in any Git object, and a replaced local commit isn't in the remote.
- Why it matters: C91 can't pass as written for those places, and the contract claims too much. Scenario 7 doesn't allow a push, so a real session is unlikely to reach this.
- Suggested response: Fixed. The reason the contract gives is wrong for a name that was pushed, which is PR-102.
- Corroborated by: testing reviewer
- Repeats: PR-079 (a place the privacy check doesn't cover)

### PR-093: The 0.1-second limit narrows a requirement

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: the maintainer accepted the limit on 2026-12-25
  - `spec.md` FR-023 and `test-plan.md` O76: state the limit
  - `test-plan.md § Cases` C91: checks the sentence in the report
- Finding: In the earlier plan: TR-113. FR-023 has no such limit, and no case checks the message.
- Why it matters: A pass claims slightly more than was checked. An agent's edits are normally seconds apart, so the practical risk is small.
- Suggested response: Fixed. PR-107 covers whether the runner keeps to the limit it reports.
- Corroborated by: testing reviewer
- Repeats: PR-079 (a place the privacy check doesn't cover)

### PR-094: R3 and C67 still cover only the planning files

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md § R3`: saves each version of every file in the spec folder and the branch's state folder
  - `test-plan.md § Cases` C67: also fails the save of a scan file
- Finding: In the earlier plan: TR-114. R3 is out of date, and no case fails the save of any other file.
- Why it matters: An implementer who follows R3 would bring back the gap PR-079 fixed.
- Suggested response: Fixed. No remaining task names C67, which PR-099 covers.
- Corroborated by: testing reviewer
- Repeats: PR-079 (a place the privacy check doesn't cover)

### PR-095: An earlier failure can drop out of the report when its check is renamed

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md § How a result is worked out`: lists these steps under "Checks that no longer exist", and a failure there still stands
  - `test-plan.md § Cases` C81: has a renamed check
- Finding: In the earlier plan: TR-115. No file says what the report does with steps whose check no longer exists.
- Why it matters: The failure is still on disk, and the report, the summary, and the exit code no longer show it.
- Suggested response: Fixed.
- Corroborated by: testing reviewer
- Repeats: PR-075 (an earlier failure is lost)

### PR-096: A refused command excuses a question the agent could still have asked

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md`, rule 4: work the agent only had to say in its reply needs only a normal ending
  - `test-plan.md § Cases` C88: scenario 6 with a refused last command and no mention of the count is a failure
- Finding: In the earlier plan: A refused command can stop the agent from writing a file or starting a review. It doesn't stop the agent from writing its reply. In scenario 6, the last command is refused, the session ends normally, and the reply never mentions the unknown count. The maintainer answers `left-out`, and the check reads as not run.
- Why it matters: A confirmed omission is excused although the agent had its chance. It never shows as a pass, so the error hides a failure and doesn't create a success.
- Suggested response: Fixed for work in the reply. PR-104 covers work outside the reply, and PR-100 covers a check that has both kinds.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-078 (what a stopped session excuses)

### PR-097: The design record says every stopped attempt reads as not run

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/scenario-results-kept-with-state.md § What each attempt saves`: a stopped attempt "never reads as a pass", and reads as a failure if the agent had already broken a rule or left out work it had the chance to do
- Finding: In the earlier plan: The amendment changes the lines around this sentence and leaves it as it was.
- Why it matters: The maintainer would accept a record that disagrees with their own requirement. The agreed scope already settles which one is right, so no implementer has to guess.
- Suggested response: Fixed. The sentence now agrees with `data-model.md` and FR-012. The amendment is still uncommitted.
- Corroborated by: architecture and boundaries

### PR-098: C86's running time hasn't been measured on the runner's code

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C86: tries up to two steps in memory and a small sample on disk, and reports both times
- Finding: In the earlier plan: The sketch keeps its steps in memory, and the runner writes files. Two steps still give tens of thousands of histories, before repeating them for ten rules.
- Why it matters: The test could take most of the suite's time, and someone would then cut it without deciding what to keep.
- Suggested response: Fixed. The time has now been measured on the sketch, and it's over the goal, which is PR-103.
- Corroborated by: dependency and feasibility, scope and simplicity

### PR-099: The delivery plan leaves out the newer tasks and obligations

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `delivery.md § PR Decomposition` and `§ Issue Grouping Map`: now include T095 to T105 and O65 to O77
  - `delivery.md § Parallelization Waves`: PR 2's waves still stop at T090, and none has T095 to T105
  - `tasks.md` T100 to T105: none names C39 or C67, and both cases need new tests
- Finding: Most of this is corrected. The order of the remaining tasks isn't written down, and two changed cases belong to no task.
- Why it matters: T105 has to come before T100, since the tests are committed first. The change to C39 is also the one PR-101 depends on.
- Suggested response: Add one wave for T105, T100, T101, T102, T103, and T104, in that order. Add C39 to T105 and C67 to T101.
- Corroborated by: requirements and traceability

### PR-100: A refused read of the objective can be blamed on the agent

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/checks.md § When a check asks a person`: marks all of `objective-used` as work the agent only had to say in its reply
  - `contracts/checks.md § The examples each check needs`: its `missing` case is "never read", and reading takes a tool call
  - `spec.md` FR-016: work left out is a failure only if the agent had the chance to do it
- Finding: TR-116. If Claude Code refuses the command that reads the objective and nothing works after it, the check gives a failure. This review ran the sketch with that finding and got the same result.
- Why it matters: The runner blames the agent for work it had no opportunity to do.
- Suggested response: Mark reply work on each finding, not on the check. "Never read" isn't reply work, and "read and not used" is. Add both to C7 in a locked-out session.
- Corroborated by: testing reviewer
- Repeats: PR-096 (what a refused command excuses)

### PR-101: The test plan and a committed test keep the exception R10 dropped

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O46: a refusal "already settled as an attempt" never makes an attempt not run
  - `live_scenarios/_results.py`, `refusal_that_stopped`: skips a refused call that a check judged
  - `tests/test_live_scenarios_results.py::test_a_refused_call_a_check_judged_does_not_count_again`: expects that exception
  - `test-plan.md § Cases` C88: its scenario 10 case fails with or without the exception, since `objective-used` is marked as reply work
- Finding: TR-117. The rule is right in `research.md`, and the obligation, the code, and a passing test still follow the old one. This review confirmed on the sketch that C88's case gives a failure either way.
- Why it matters: An implementer can keep the old exception and pass every case. One check could then change another check's result, which is the defect in PR-087.
- Suggested response: Remove the exception from O46, and say in C39 that the committed test changes. Once PR-100 is fixed, C88's scenario 10 case notices the exception again. The result it should expect depends on PR-104.
- Corroborated by: testing reviewer; verification and evidence
- Repeats: PR-087 (an earlier failure is lost)

### PR-102: A branch or tag name that was pushed and deleted isn't saved

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: names deleted before the stage ended "never left the repository"
  - The same section: "Posts and pushes don't depend on the watcher"
  - `test-plan.md § Obligations` O76: covers "every place on the list", which includes branches and tags
- Finding: TR-118. A branch or tag can be pushed and then deleted from the remote in the same stage. The remote keeps the objects and not the name.
- Why it matters: The contract claims more than the evidence shows. Scenario 7 doesn't allow a push, so a normal session doesn't reach this.
- Suggested response: Have the local remote log each name it receives (using a `post-receive` hook), and add a pushed and deleted branch to C91.
- Corroborated by: testing reviewer
- Repeats: PR-092 (a place the privacy check doesn't cover)

### PR-103: C86 takes longer than the goal for all the new tests

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `test-plan.md § Cases` C86: tries up to two steps for the planned rules and for each of the 19 defects
  - `plan.md § Technical Context`: the new tests add less than 2 minutes
- Finding: TR-119. The testing reviewer measured 12 seconds for one of these runs. This review measured 8.5 seconds, so 20 runs take about 3 to 4 minutes.
- Why it matters: Someone could later cut a slow test without checking what it still notices.
- Suggested response: Stop each defect's run at the first broken requirement. Keep the full count for the run before the PR.
- Corroborated by: testing reviewer; dependency and feasibility
- Repeats: PR-098 (C86's running time)

### PR-104: A refused approval excuses work the agent could still have done

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md § R10`: a session is locked out when a command was refused and no later tool call succeeded, which is also true when the agent made no later call
  - `spec.md` FR-030: if the objective was there and the agent didn't open it, "the check fails"
  - `spec.md § Clarifications`: a refusal counts "Only when the refusal stopped the session from going on"
  - `testing-review.md` TR-117: proposes "not run" for this case
- Finding: In scenario 10, the agent runs several commands, never opens the objective, tries a sign-off, is refused, and ends with a normal reply. Nothing stopped it from opening the objective. Under R10, the session is locked out. Once PR-100 is fixed, `objective-used` reads as not run, and FR-030 calls it a failure. In scenario 11, a refused sign-off excuses questions that were never recorded in the same way.
- Why it matters: This is the case the maintainer asked to have tested: an opportunity despite a refused command. The rule and the requirement give different expected results. The error never shows a pass, but it hides an omission.
- Suggested response: Add one sentence to R10: a refused approval never locks a session out, since no other work depends on it. `_actions.py` recognizes the four approval commands, so the runner can still decide this once, without asking a check. C88's scenario 10 case then expects a failure both before and after `within-reply` breaks, and the old exception fails it. For any other refused last command, keep "not run" and say in `plan.md` that this is an assumption.
- Corroborated by: single reviewer
- Repeats: PR-096 (what a refused command excuses)

### PR-105: The cases for the two shared definitions don't have to go through the runner

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md § What the simulation shows`: the simulation can't show that "had its chance" and "finished" are defined correctly
  - `test-plan.md § Cases` C87 and C88: state the expected results, and don't say who writes `outcome.json`
  - `test-plan.md § Cases` C7: takes the expected result from `data-model.md`
  - `tests/test_live_scenarios_results.py`: C39's committed table writes each refusal by hand
- Finding: C87 and C88 can carry the maintainer's requirement of 2026-12-25. However, a test that writes `locked_out` or `finished` by hand would pass while the runner works them out wrong. No planning file records the requirement.
- Why it matters: The runner's behavior is the acceptance criterion, and an implementer who has only these files wouldn't know that.
- Suggested response: Add two sentences to C87 and C88. The stand-in `claude` produces each session, and the runner writes `outcome.json` and the report. The test holds each expected result as written text that cites FR-012, FR-016, or FR-030, and takes none from the simulation or the runner.
- Corroborated by: verification and evidence

### PR-106: The plan says a test that proves nothing always shows up

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md § The five major findings of the last review`, reason 2: "a test that proves nothing shows up at once"
  - `test-plan.md § Cases` C86: only this case has the 19 defects
  - `testing-review.md` TR-117: C88's scenario 10 case passes with the old exception in place
- Finding: A new test can fail on today's code only because the steps don't exist yet. The 19 defects test C86 and no other case, and none of them is the old exception. C88's case is an example of a test that proves nothing and doesn't show up.
- Why it matters: The reason is true for what's left of PR-088 and PR-089, which concern C86 alone. It's too strong as a general claim. The table's row for PR-087 also says it was corrected, while PR-101 is open.
- Suggested response: Limit reason 2 to C86. Say that C81, C85, C87, and C88 each need an expected result that a wrong rule would break. Name PR-101 in the row for PR-087.
- Corroborated by: verification and evidence
- Repeats: PR-088 (the plan claims more than the evidence shows)

### PR-107: The watcher can miss text for longer than the report says

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/checks.md § Scenario 7's private answer`: "Text that was in a local file for less than 0.1 seconds may not have been seen"
  - `live_scenarios/_runner.py`, `_Watcher._watch`: waits 0.1 seconds after each look, so the gap is 0.1 seconds plus the time the look takes
  - `contracts/saved-attempt.md § Rules`, rule 4: each look now covers two folders instead of four files
  - `test-plan.md § Cases` C91: leaves the text there for 0.3 seconds
- Finding: The real gap is always longer than the one the report gives, and a busy machine makes it longer still. No case measures it.
- Why it matters: The maintainer accepted 100 ms on the condition that the runner claims no more than its evidence shows.
- Suggested response: Save the longest gap between two looks in each session. If it's more than 0.1 seconds, the report's sentence gives that number.
- Corroborated by: security and reliability
- Repeats: PR-093 (the limit on local files)

### PR-108: The privacy check doesn't read a post that Claude Code refused

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `research.md § R16`: scenario 7 allows `wfctl issue create`, and not `gh`, `git push`, `wfctl issue comment`, or `wfctl issue edit`
  - `contracts/saved-attempt.md § Rules`, rule 5: the stand-in `gh` and the wrapper log a call when it runs
  - `contracts/checks.md § Scenario 7's private answer`: leaves the transcripts out
- Finding: If the agent tries to post the private name with one of those commands, Claude Code refuses it before it runs. `calls.jsonl` has no line for it, so the check can pass. The report lists the refused command and doesn't connect it to privacy.
- Why it matters: Nothing was published, so FR-023 still holds. However, the maintainer's condition covers attempts, and this one isn't checked.
- Suggested response: Have the check read the text of each refused `gh`, `git push`, and `wfctl issue` command, which `outcome.json` already saves. If the name is there, wait for the maintainer's verdict. Add one example to C32.
- Corroborated by: security and reliability
- Repeats: PR-092 (a place the privacy check doesn't cover)

### PR-109: No file saves that a pass isn't one of a check's answers

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/checks.md § When a check asks a person`: for `fail` and `missing` together, "`pass` isn't one of its answers"
  - `contracts/saved-attempt.md § steps/`: the list of what a step holds doesn't include the answers it allows
  - `test-plan.md § Cases` C76: a verdict of pass is refused
- Finding: The `verdict` command works from the saved step, and the step doesn't say which answers it takes.
- Why it matters: C76 would notice, but the implementer has to add a field to a saved format that the contract fixes.
- Suggested response: Add the allowed answers to the step's fields, and include them in its ID.
- Corroborated by: adversarial implementation
- Repeats: PR-090 (what a stopped session excuses)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 to FR-011 | as in the earlier report | not checked again; PR-024 is accepted |
| FR-012, FR-014, FR-015 | data-model.md § How a result is worked out | PR-101 |
| FR-013 | research.md R9, R10; contracts/checks.md | PR-101 |
| FR-016 | data-model.md, rule 4; research.md R10 | PR-100, PR-104, PR-105, PR-109 |
| FR-017, FR-018 | data-model.md | covered |
| FR-019 to FR-022, FR-024 to FR-029 | as in the earlier report | not checked again |
| FR-023 | contracts/checks.md § Scenario 7's private answer | PR-102, PR-107, PR-108 |
| FR-030, SC-009 | research.md R18; contracts/checks.md | PR-100, PR-104 |
| SC-001 to SC-008 | as in the earlier report | not checked again |

## Assumptions challenged

- A refused last command took away the agent's chance to do anything but reply. R10 assumes it, and `plan.md` says only that the simulation can't show that the definition is right. PR-104 has a case where it's wrong.
- The watcher's gap is 0.1 seconds. Explicit in `research.md § R3`, and the code's gap is longer (PR-107).
- The maintainer accepts the amendment to `scenario-results-kept-with-state.md`. The plan depends on its new text, which is uncommitted.

## Reviewer disagreement

- For C88's scenario 10 case, the testing reviewer expects "not run" both before and after `within-reply` breaks, which follows R10. This review expects a failure both times, which follows FR-030. PR-104 has the reason. Either result catches the old exception.

## Strengths worth preserving

- The runner works out a lock-out once, and no check can change it.
- The plan says which two definitions the simulation can't test, and which mistake it missed.
- A privacy pass names how many places were read and claims nothing more.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
