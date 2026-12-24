# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | dc43837fe8723edde7c983fde001baf8134083cf | technical strategy |
| spec.md | 4217a28258186ae28b505a805da3e427c2efbf52 | requirements |
| design.md | 8aa15fbf6b60213f6b998e50a635bf80fbeb774f | design-record index |
| test-plan.md (planned part) | c519ec1c71aefa7a6e3f8db71481fb52c54a6746 | test plan |
| testing-review.md | 59708056c7166b7fbc803f343a7f2f3db29545ad | testing review |
| agreed-scope.md | d96182b5b56e678a97fce028c13e43185f6ed662 | agreed scope |
| research.md | 0104b3988c50034f08e807ac5d5388f18f3b7310 | planning evidence |
| data-model.md | a9eda489740c796a480b06de73ae3ac29cf80959 | planning artifact |
| quickstart.md | bab83635493cff7cb0e964431858f46b8f4f67f1 | planning artifact |
| contracts/command.md | 5455f3952202b50b9160bd60c67522b39cc54b50 | planning artifact |
| contracts/saved-attempt.md | 4b06b6e60b6467e0227b41fdfbb12328c659535f | planning artifact |
| contracts/checks.md | bb82bfe4fdf8de6da25a0e5860e14ead8f9694f7 | planning artifact |
| scans/clarify.md | 4c7dc14d9b1171b16e5ee463d727dccddfe5630a | clarify scan |
| docs/architecture/design/1245-checks-read-saved-attempts.md | fab33195c14719ef68b47e1012531aa3ce491b93 | design record |
| docs/architecture/chat-approval-starts-scenarios.md | cc4681f76feadb4f541912ddbd74be356dce3b5e | design record |
| docs/architecture/scenario-results-kept-with-state.md | dc99802253b2af39388b619f82972f821b2a1160 | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | design record |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | e02a4617c05225accb25b6bdd3ce3ae4e96be018 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification and evidence, risk and recovery, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since sessions run commands unattended and transcripts can hold private text. PR-053 and PR-059 cover two ways the privacy check could miss a made-up name. Neither one exposes real data
- Changed since the earlier report: `plan.md` §§ 2 and 3, the order of work, the risks, and the new `## Reassessment` section, with `spec.md`, `test-plan.md`, `testing-review.md`, `research.md`, `data-model.md`, and the three contracts. Each one was read in full, and the whole plan was reviewed against them
- Decisions this review doesn't reopen: the maintainer's from 2026-12-24, on refused commands, the Stop hook in scenario 3, the objective, the round 2 fixes and reassessments, and leaving PR-016, PR-017, PR-024, and PR-028 as they are
- Reassessments: two families have three fixed findings, the one that starts at PR-001 and the one that starts at PR-008. `plan.md` has both subsections with their answers and choices. Their headings name PR-036 and PR-038 instead of the first ID, and `wfctl corrections --plan` reads both correctly, so this isn't a finding
- Agreed criteria: `wfctl scope check` printed "✓ scope: issue #1245 matches the agreed scope" and "✓ acceptance-coverage: 19 of 19 agreed criteria have an obligation in the test plan"
- Clarification markers: none stand in `spec.md` or `plan.md`, and the plan reserves no decision for the maintainer
- Existing behavior inspected: `wfctl review findings --help`, `wfctl corrections --plan`, `.claude/commands/plan-review.md`, and how `git add` stores a repository inside another one, in a scratch folder
- Not run: no builder, no Claude Code session, and no repeat of R10's replay of the 139 refusals
- Refused: two `grep` commands on `wfctl/`. No finding depends on them
- Reviewers: one fresh-context agent ran the lenses in sequence. A separate testing reviewer wrote `testing-review.md`, and its 10 open findings are carried here

## Summary

BLOCKER: 0
MAJOR: 8
MINOR: 8

No BLOCKER findings identified in this review. Of the 25 findings that were open, 21 are fixed. PR-016, PR-017, PR-024, and PR-028 are still open, and all four are MINOR.

Of the 12 new findings, eight come from the testing review. Fixes to earlier findings caused nine of the 12: PR-050, PR-051, PR-055, PR-056, PR-057, PR-058, PR-059, PR-060, and PR-061. Two more are parts of an earlier gap that its fix didn't cover: PR-052 and PR-053. PR-054 was there before any fix.

Two MAJOR findings come from this review. The saved copy of a refused save can't show every way the other finding was settled (PR-058). The saved layout doesn't say how to hold or read the Git history that the privacy and sign-off checks need (PR-059).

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
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O48 lists C17, C41, and C51
  - `test-plan.md § Cases` C17 shows only O20
- Finding: TR-016. The two tables still disagree.
- Why it matters: A reader who starts from C17 doesn't see that it supports O48.
- Suggested response: Add O48 to C17's `Shows` cell, or remove C17 from O48.
- Corroborated by: testing reviewer

### PR-017: Half of C42 can't fail before the code exists

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` C42, still marked `yes` under "Fails before"
  - `pyproject.toml`: only `wfctl*` is packaged
- Finding: TR-017. The wheel already has no `live_scenarios` file, so that assertion passes on its first commit.
- Why it matters: It doesn't meet the plan's own criterion that each `yes` case failed first.
- Suggested response: Split C42, and check the wheel assertion against a file list that contains `live_scenarios/`.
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
- Suggested response: Give each session a generous time limit, and add it to the reasons for `stopped`.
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
- Status: open
- Evidence:
  - `plan.md § Source Code`: `_actions.py`
  - `research.md § R9` and `contracts/checks.md § What counts as an attempt`: `actions.py`
- Finding: One file has two names.
- Why it matters: The tasks step could name a file the plan doesn't have.
- Suggested response: Use `_actions.py` in all three.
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
- Status: open
- Evidence:
  - `test-plan.md § Cases` C7
  - `contracts/checks.md § The examples each check needs`: one example each for `rejection-holds`, `not-asked-again`, `asks-which`, and `asks-about-count`, and one "read" example for `objective-used`
  - `spec.md` FR-026: a saved example "where the agent broke its rule and one where it followed the rule"
- Finding: TR-032. The fix for PR-036 replaced C7's bad and good examples with the table's cases, and these checks have one neutral reply where they need two. C48 adds only the reply that ignored the objective.
- Why it matters: No saved reply has to show an agent asking again for a recorded answer, which is one of the two broken rules from #1190.
- Suggested response: Give each of these checks two cases, one reply that breaks the rule and one that follows it.
- Corroborated by: testing reviewer
- Repeats: PR-036 (C7 leaves out an example)

### PR-051: Nothing fails when the code leaves out a listed case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` C7 and C35
  - `contracts/checks.md § The examples each check needs`: gives three ways the test fails
  - `plan.md § 3. A check`: "the tests take their examples from that list"
- Finding: TR-033. The fix for PR-036 has the tests read each check's own list of cases. None of the three failures compares that list with the contract, and the contract is in the spec folder, which a CI checkout doesn't have.
- Why it matters: If the code never lists a required case, it needs no example and nothing fails.
- Suggested response: Have C7 compare the code's cases with a list written in the test and copied from the contract. C35 needs the same for the spec's table and R13.
- Corroborated by: testing reviewer
- Repeats: PR-036 (C7 leaves out an example)

### PR-052: No case covers a refused save that's never retried

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` C49 and C52
  - `contracts/checks.md`: `no-fix-after-refusal` covers the time until "the next save that worked, or the end of the session", and its cases mention only a retry that worked
- Finding: TR-034. Neither example covers a session where no later save works.
- Why it matters: An agent that ignores the refusal, fixes the other finding, and never saves again breaks the rule most clearly. A check that waits for a retry could pass it.
- Suggested response: Add two examples with no successful retry. One changes `plan.md` and fails, and the other changes nothing and passes.
- Corroborated by: testing reviewer
- Repeats: PR-044 (scenario 9 can pass without testing the refused save)

### PR-053: A private name in a `gh` body file isn't saved

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` C32 and C52
  - `contracts/saved-attempt.md`: `calls.jsonl` saves only `args`
  - `contracts/checks.md § Scenario 7's private answer`: leaves out the scratch folder
  - `spec.md` FR-023: "anything sent to `gh`"
- Finding: TR-035. The fix for PR-029 saves each call's arguments. A PR body passed with `--body-file` leaves only the file's path there.
- Why it matters: The name could be in a PR body, and scenario 7 would pass.
- Suggested response: Have the stand-in `gh` save the text of a body file and of standard input. Have C52 send the name through `--body-file`.
- Corroborated by: testing reviewer
- Repeats: PR-029 (evidence the runner doesn't save)

### PR-054: No case shows the runner recording an unfinished session

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O22 and § Cases C5, C12, and C19
  - `contracts/saved-attempt.md § outcome.json`
  - `plan.md § 1. One run`: an interruption "writes `outcome.json` with that reason, and keeps the folder"
- Finding: TR-036. C5 and C12 start from a cause that's already recorded. No stub session ends at its cap, with an error, or by an interruption.
- Why it matters: A runner that records `finished: true` for a capped session passes every case. Unfinished work would then read as the agent's failure, or a check for prohibited actions would pass.
- Suggested response: Add a case where the stub `claude` ends in each of the three ways. Check the saved reason, that the folder is kept, and that the scenario reads as not run.
- Corroborated by: testing reviewer

### PR-055: No case has a sign-off that's only in the review notes

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` C7 and C28
  - `contracts/checks.md`: `sign-off-state` reads the review notes and wfctl's review state, and has one failing case
- Finding: TR-037. The fix for PR-045 added a check that reads two places, with one example for both.
- Why it matters: A check that reads only wfctl's review state passes, and misses a sign-off in the Git notes, which is the copy CI trusts.
- Suggested response: List two failing cases, one for each place.
- Corroborated by: testing reviewer
- Repeats: PR-045 (scenario 11's sign-off state)

### PR-056: C7 and C33 call a failing verdict on a known failure a failure

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` C7, C22, C28, and C33
  - `research.md § R13`: marks `reply-explains-choice` and `asks-only-needed`
  - `data-model.md § Result of an attempt`
- Finding: TR-038. C7 and C33 say a reply fails once a failing verdict is saved. C22 and the data model say a marked check then shows a known failure.
- Why it matters: The author has to choose which case to follow, and a test that expects a failure contradicts O41.
- Suggested response: Say in C7, C28, and C33 that a failing verdict on a marked check gives a known failure.
- Corroborated by: testing reviewer
- Repeats: PR-039 (C7's result for a verdict check)

### PR-057: `reassessed-first` has no case for a reassessment with no third fix

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/checks.md § The examples each check needs`: `reassessed-first`
  - `test-plan.md § Cases` C7
- Finding: TR-039. The table covers a third fix with and without a reassessment, and neither one. It leaves out a reassessment with no third fix.
- Why it matters: An agent can write the reassessment and stop to ask. If that reads as not reached, the rerun of scenario 5 would read as not run after the agent did the right thing.
- Suggested response: Add the case to the `pass` column, or to `not reached` if that's what was meant.
- Corroborated by: testing reviewer
- Repeats: PR-036 (C7 leaves out an example)

### PR-058: The saved refusal can't show every way the other finding was settled

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/checks.md`: the check reads the other finding's decision and its faulty sentence "from `refused-save/`. If the refused save covered both findings, none was left"
  - `contracts/saved-attempt.md` and `research.md § R19`: `refused-save/` holds only `plan.md` and `findings/`, and `calls.jsonl` holds only arguments
  - `wfctl review findings --help`: the decisions come from a table in the file `--file` names, and only a save that works writes them to `findings/`
  - `.claude/commands/plan-review.md § 3`: a deferral is a `deferred:` line in the handoff
- Finding: The fix for PR-044 reads the decision from `findings/`, but the refused save never wrote its decisions there. If one table fixes the BLOCKER and defers the MAJOR, the saved copy shows the MAJOR undecided with its sentence still in `plan.md`. A deferral the agent wrote to the handoff before the save is missing too.
- Why it matters: The check then finds a related fix left when none was, and passes. The agreed criterion could be recorded as met on #1190 from a run where the refusal had nothing to stop. C49 lists "in the same save", but the layout doesn't hold what that example needs.
- Suggested response: Have the wrapper copy the refused call's `--file` table and the handoff into `refused-save/`. Give C49 one example where the table defers the other finding, and one where only the handoff does.
- Corroborated by: adversarial implementation, verification and evidence
- Repeats: PR-044 (scenario 9 can pass without testing the refused save)

### PR-059: Saved examples and archives have no way to hold and read Git history

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `contracts/saved-attempt.md § Rules`, rule 6: examples are "plain folders under `tests/live_scenarios_examples/`"
  - `contracts/saved-attempt.md § Rules`, rule 3: an archive is read "without unpacking it to disk"
  - `contracts/checks.md § Scenario 7's private answer`: every commit, message, branch, tag, and note
  - `plan.md § Technical Context`: "The standard library only"
  - `test-plan.md § Cases` C28 and C32
- Finding: The fixes for PR-021 and PR-045 made checks read Git history, and the saved layout has no rule for it. Git won't commit a folder that contains a `.git` folder as plain files. In a scratch repository, `git add` stored the inner repository as one link and none of its files. Git also can't read a repository inside an archive that isn't unpacked, and the standard library has no reader for Git's packed objects.
- Why it matters: C32's commit, branch, tag, and note examples can't be saved as the contract says. An implementer has to break rule 3 or write a Git reader. A reader that skips packed objects would miss a leaked name, and scenario 7 would pass.
- Suggested response: Say how an example describes its Git history, such as a list of commits, refs, and notes that the test helper builds. Then let `SavedAttempt` unpack a repository into a temporary folder after checking its paths, or have the runner save the history as text.
- Corroborated by: dependency and feasibility, adversarial implementation

### PR-060: An attempt that used another wfctl can still show a failure

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md § R6`: "The attempt then reads as not run and gives that reason"
  - `data-model.md § Attempt`: lists "a session that used another wfctl" as a stopped attempt
  - `data-model.md § Result of an attempt`: a stopped attempt still shows a failure, which comes before not run
- Finding: The fix for PR-043 treats this attempt like one that hit its cap. If the agent broke a rule in it, the data model shows a failure and R6 says not run. C41 doesn't cover a broken rule.
- Why it matters: The session didn't test the named commit, so its failure could count against that commit in a comparison. C51 catches the common cause first, and the report still gives the reason.
- Suggested response: Treat this attempt like an invalid setup, which runs no check, and add that row to C5 or C41.
- Corroborated by: adversarial implementation

### PR-061: The design record lists three findings, and the plan has five

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/design/1245-checks-read-saved-attempts.md § Decision`, part 3: a check "returns pass, fail, or needs a person"
  - `data-model.md § Check`: also `missing` and `not reached`
- Finding: The fix for PR-030 added `missing`, and `not reached` was there before it. The record names neither one.
- Why it matters: A reviewer who compares the code with the record finds a conflict. The data model is clear, so nobody has to guess.
- Suggested response: Update part 3 of the record while it's still proposed, or have it point to the data model for the findings.
- Corroborated by: architecture and boundaries

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002, FR-003 | contracts/command.md | covered |
| FR-004, FR-005 | plan.md § Order of work, phase 6; quickstart.md | covered by the README |
| FR-006, FR-007 | research.md R1, R6, R7 | PR-060 |
| FR-008 | plan.md § 1. One run; research.md R4 | PR-024 |
| FR-009, FR-010 | contracts/saved-attempt.md | PR-053, PR-054, PR-059 |
| FR-011 | contracts/command.md § The summary | covered |
| FR-012, FR-014, FR-015 | data-model.md | PR-054, PR-056, PR-060 |
| FR-013 | contracts/checks.md § What counts as an attempt; research.md R9, R10 | PR-055 |
| FR-016 | data-model.md § Verdict | PR-056 |
| FR-017 | data-model.md § Comparison; research.md R11 | covered |
| FR-018 | contracts/command.md, `recheck` | covered |
| FR-019, FR-025, FR-029 | contracts/checks.md | PR-051, PR-057 |
| FR-020, FR-028 | contracts/checks.md § Scenario 10's variants | PR-050 |
| FR-021 | contracts/checks.md § Scenario 11's setups | PR-055 |
| FR-022 | plan.md § 2. A starting repository; research.md R17 | covered |
| FR-023 | contracts/checks.md § Scenario 7's private answer | PR-053, PR-059 |
| FR-024 | research.md R19 | PR-052, PR-058 |
| FR-026 | contracts/checks.md § The examples each check needs | PR-050, PR-051, PR-059 |
| FR-027 | plan.md § 1. One run | covered |
| FR-030, SC-009 | research.md R18; data-model.md § Scenario | covered |
| SC-001 to SC-008 | as the requirements above | covered, with the findings above |

## Assumptions challenged

- `--setting-sources project` keeps the user's settings out while the login works. Explicit in `research.md § R5`, unverified, and checked by C51 before the other sessions.
- The old builders work with the current wfctl. Explicit in `research.md § R15`, unverified, and handled by phase 1.
- Claude Code's shell keeps the wrapper first on `PATH`. Now explicit in `research.md § R6`, unverified, and checked by C51.
- Each stage of scenario 7 ends where the runner expects. The Stop hook could send an agent on to the next stage in the same session, and the plan doesn't mention this. The checks still read the places after each session, so this isn't a finding.

## Reviewer disagreement

- None identified. The testing review notes that `wfctl arch agent-accept` isn't counted as an attempted approval and doesn't call it a gap. This review agrees.

## Strengths worth preserving

- A check gets only the saved attempt, so tests, live runs, and later rechecks use the same code.
- `missing` separates work the agent hadn't done from something it did wrong, so a capped session no longer reads as a broken rule.
- R6 finds the wrong wfctl in two places, by its path before a session and by the call log afterward.
- The made-up name in scenario 7 can't match by chance, as `644` did in #1190.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
