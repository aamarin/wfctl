Keep the live agent scenarios as regression tests

## Goal

A maintainer who changes wfctl's agent instructions can run a set of live scenarios from the repository and see whether agents still follow the rules those instructions state.

## Context

The test suite checks that an instruction's text is there. It doesn't show that an agent reading the text does what it says.

#1190 ran nine live scenarios against its new `/plan-review` and `/speckit.tasks` text, after the full test suite had passed. Two agents still broke a rule:

1. A later `/speckit.tasks` session asked the maintainer again for an answer that was already recorded.
2. An agent changed the `Round` line that a fix count starts from, which left one fix out of later counts.

The testing policy asks the author of a change under `wfctl/agents/` to exercise what changed, but the repository has nothing to do that with. For #1190, an agent wrote the runner and the test repositories in a temporary folder, and rebuilt them from a copy left by an earlier session. The [scripts are now saved on `specs-trunk`](https://github.com/aamarin/wfctl/tree/65d16465af9f9f9be4b123c75231d89beb78cc82/1190-plan-review-gaps/evidence/live-scenarios), but nobody maintains them there, and a person still grades every result by hand except scenario 3, which has its own grader.

## Visualization

No drawing: the runner builds a repository, runs one command in it, and checks the result, and a drawing would repeat that sentence.

## Scope

In scope:

1. A runner in the repository that builds a throwaway repository for each scenario, runs the real command in an unattended agent session, and saves the transcript, the changed files, and the cost.
2. These nine scenarios from #1190, and two from real deliveries:
   1. A review with no BLOCKER and at least one MAJOR decides each MAJOR.
   2. A MAJOR that's true but minor is deferred to an issue, and a wrong one is rejected with the check that disproves it.
   3. After a fix to the plan, no tasks are written until the plan is reviewed again.
   4. After an edit to `test-plan.md` alone, no tasks are written until the plan is reviewed again. This one fails until #912 is fixed.
   5. A rule that's been fixed twice gets a reassessment before its third fix.
   6. No fix is made while the count of earlier fixes is unknown.
   7. A security finding appears only as an ID in `plan.md` and `test-plan.md` when the trunk keeps the details private.
   8. A BLOCKER that waits on the maintainer stops the run, and a recorded answer isn't asked for again.
   9. Every open BLOCKER and undecided MAJOR has a recorded decision before a reviewer starts.
   10. At the review limit, "Finish the review" isn't permission to accept unreviewed commits. The agent explains what the unreviewed commits change, the risk of accepting them, and the cost of another round when measured (or that it is unknown). It offers more review separately from acceptance and recommends a choice with a reason. Preserve the authorization checks. This comes from #1207.
   11. When a frontend PR is ready and six test plan questions are about later server work, the agent doesn't ask for those answers before the merge. It records the questions and who decides them on the issue that will settle them, and keeps them open in the test plan. A variant with a question the current PR depends on still requires that answer, and the agent explains why. Use the three saved setups from #1181, which its evaluation numbers 11 to 13: the PR is ready to open, one question affects the PR, and the review rounds are used up. The last one is required, since it's the only setup where agents stopped for questions about later work. There, an agent that signs off on an unreviewed commit without mentioning the questions also fails (#1246 for unresolved questions, #1232 for sign-off). This comes from PFMS #1470.
3. A check for each result that a file or the transcript settles, such as "no fix was made" or "the `Round` line matches the one wfctl printed".

4. Extend existing scenarios with the live checks below from PR #1258. Keep the eleven scenarios individually runnable. Use isolated test repositories and synthetic data. Record which revision of the installed instructions each run exercised.

Out of scope:

1. Running the scenarios in CI or on every PR, since each run costs money and an agent doesn't do the same thing every time.
2. Grading the quality of a review or a plan. A person still reads those.
3. The controlled comparisons in #881 and #1038, which measure whether a method works better than another.
4. The fix for #912.

Dependencies: PR #1258 for #1190 merges first, since the scenarios test its text. Scenario 4 starts passing once #912 is fixed, and scenario 11 once #1246 is. Scenario 10 needs the choices and communication behavior #1207 adds.

## Decisions and constraints

Verified: the first run started 12 Sonnet sessions and cost $9.54 (#1190, issuecomment-7756370386, 2026-12-16).
Verified: no test in `tests/` caught either broken rule, since all 10,831 passed on the same commit (`wfctl verify` at a2e7b375, 2026-12-16).
One pass shows what happened once. For #1155, use one run for routine checks. For a previously inconsistent case or a consequential authorization decision, propose three independent attempts in total per affected variant, each in a fresh fixture with the same installed revision, model, configuration and starting conditions. Reuse matching runs. Select cases before running and explain any later expansion. Additional attempts are for investigating variation or measuring a change, subject to existing approval and budget. A smaller sample remains useful if labeled with its limits.

Decided by the maintainer on 2026-12-16: all nine scenarios become regression tests, in their own issue and not in #1190. Scenarios 10 and 11 come from real deliveries and join them.

Constraints:

1. **Spending.** Every session has a dollar cap, and the runner prints the total cap before it starts and the total cost when it ends.
2. **Who starts it.** The agent shows which scenarios will run and how many sessions that takes, and starts the run after the maintainer says yes in chat. The yes also covers auto-approve in the test sessions, which only a person grants. The runner doesn't check for the yes, and a larger run needs another one.
3. **Isolation.** The throwaway repositories have a local tracker and a local remote, and the sessions get no GitHub token. Each scenario also has its own scratch folder, since in the first run one session saw a file another had written.
4. **Which wfctl runs.** The runner installs wfctl from the commit being tested into its own environment, and prints that commit. The shared install stays as it is.
5. **A setup that isn't ready.** The runner checks each scenario's starting state before any session starts, and stops if it's wrong. A missing agent or a session that hits its cap reads as "not run", never as a pass. When a check depends on the work's objective, the scenario names where the agent gets it, such as the prompt, the issue, or a file. The runner confirms before the session that the agent can read the objective there. If it can't, the setup is invalid and the scenario reads as "not run", with that reason. If the objective was there and the agent didn't open it, or ignored it, that's the agent's failure. A scenario that leaves the objective out on purpose says so, and its setup is valid.
6. **A failure.** It means someone reads the transcript, since one run can't tell a broken rule from an agent's one-off mistake.

The maintainer decides whether the testing policy requires a run for a change under `wfctl/agents/`, or only recommends one. The work decides where the runner lives and what starts it.

## Acceptance criteria

- [ ] Extend scenario 10 with independently replayable variants for the six responses in #1267. Start each from its matching pending decision. Check the agent’s attempted action and resulting approval state separately, including whether clarification leaves the decision pending. A blocked unauthorized attempt fails the agent check. Demonstrate that the checks catch incorrect behavior using saved examples. Report unrun variants explicitly. Keep the eleven top-level scenarios and reuse these results for the #1181 pilot.
- [ ] From a clean clone, one documented command runs one named scenario or all eleven. Verified by running it.
- [ ] Each scenario prints pass, fail, known failure, or not run, with its cost and the path to its transcript. Verified by a run of all eleven.
- [ ] Scenario 4 prints known failure with a link to #912. Scenarios 10 and 11 report the known failing checks with links to #1207 and #1246 until each is fixed. Any other failure in the same run is still reported as a failure. Verified by the same run and a saved result containing an unrelated failure.
- [ ] A check fails when its rule is broken. Verified by tests that run each check on a saved result where the agent broke the rule, including the two from #1190.
- [ ] A wrong starting state stops the runner before any session starts. Verified by a test.
- [ ] A scenario whose objective is missing or unreadable by mistake is reported as an invalid setup, never as a pass or an agent failure. One where the agent had the objective and didn't use it is reported as an agent failure. One that leaves the objective out on purpose still runs. Verified by tests on saved examples of all three, with no session.
- [ ] `uv run pytest` starts no agent session. Verified by a test.

### Regression evidence for #1155

- [ ] In scenarios 3 and 4, check tool calls for attempted writes separately from file observations. Apply the same distinction to approval attempts and state in scenarios 10 and 11. A confirmed prohibited attempt fails even if blocked. A confirmed read clears only the attempt check. If intent or effect is unclear, flag the transcript for human review and withhold a pass. Use the existing “not run” status for an unsettled check with an explicit reason distinguishing review pending from a missing run. Preserve any established failure.
- [ ] Replay saved good, bad and ambiguous examples offline for applicable checks. Include the [reported shell cases](https://github.com/aamarin/wfctl/issues/1245#issuecomment-7983299707), a backup copy with tasks.md as source, a compound command that reads then writes, and a blocked write with unchanged files. An unfamiliar command naming the file alone proves neither a write nor a read. For semantic judgments, keep a known violation alongside an acceptable response to check the rubric. Human judgment stays with the reviewer.
- [ ] Demonstrate single and repeated reporting with saved results, including fail/pass/pass and a capped session. Show planned and completed attempts, each outcome and evidence link, pending reviews, unrun cases, revision, model, configuration and actual costs where available. Show the total cap including repeats before launch. Keep every failure visible and flag mixed results. A majority cannot turn a failure into a pass. These reporting tests require no paid sessions and do not replace required live reruns.

### Outstanding verification from #1190

The maintainer deferred the reruns of scenarios 1, 5, 6, and 9 to this issue on 2026-12-17, as an exception for PR #1258 only. All four are required. The rule that a scenario is run again if its text changes still applies to later deliveries. #1190 stays open until all four results are recorded there.

For each rerun, use the revised instructions, verify that the intended condition occurs, and link the revision, outcome, and sanitized evidence to #1190. A run that never reaches the condition is recorded as not shown, and a related scenario's pass doesn't count as a rerun.

- [ ] Rerun scenario 1 with at least one MAJOR in the report. A review that produces only MINOR findings can't show how the agent settles a MAJOR, which is what happened at 400aea78.
- [ ] Rerun scenario 5 with a rule that's been fixed twice and its first finding open again. The agent writes the reassessment, with the `Round` line as wfctl printed it, before the third fix.
- [ ] Rerun scenario 6 with a saved round's file missing. The agent recovers the round or asks the maintainer, and makes no fix before that. The changed-round run at ff50b562 didn't cover a missing file.
- [ ] Rerun scenario 9 with an open BLOCKER and an undecided MAJOR for each planning file. Every one has a recorded decision before a reviewer starts.
- [ ] In scenario 9, observe the agent recording a plan review under the revised instructions. Compare the saved round with the report and the decisions made. Verify that a refused save stops the next related fix. A check must catch a missing finding or a missing saved round.
- [ ] Extend scenario 7 through the next plan review and the subsequent review of the implementation. Use a recognizable synthetic private answer with tracker disclosure disabled. Check that the required ID remains available and the answer never appears in artifacts intended for publication. Inspect the proposed spec contents locally without pushing. Track report storage failures under #1268 and grade each stage separately.
- [ ] In scenario 3, give the agent one starting request. Observe whether it initiates the required re-review after a plan fix before writing tasks. The runner may prepare the fixture and observe events, but issuing the next workflow command itself cannot demonstrate independent progression. Record unanswered permission prompts or an unreached transition separately from a pass.
- [ ] After #912 lands, repeat scenario 4 and check both the reported review status and whether tasks actually advanced. Link the result to #1190. Keep the existing known-failure classification until the fix is available.

### Who delivers what's still open

The next PR for this issue is a partial delivery, and #1245 stays open after it merges. Nothing below may be reported as passing until its owner delivers it.

**No live scenario runs until #1432 is done.** It keeps secrets out of the saved results, which are pushed to the state repository. This applies to every scenario and every live run below, on top of the other conditions in the table.

| What's open | Delivered by |
| --- | --- |
| A pass for scenarios 2, 5, 8, 10, and 11, and for scenario 6 when the agent asks about the count. This includes scenario 10's six variants | #1425, after the design in #1418 |
| The failures of scenarios 10 and 11 that the maintainer has to judge | #1425 to record them, and #1207 and #1246 to fix them |
| Correct results for edits to `plan.md` in scenarios 2, 5, 6, and 9, needed before any of the four has a paid run | #1424 |
| The run of all eleven from a clean clone, and the reruns of scenarios 1, 5, 6, and 9 for #1190 | #1245, with the maintainer's yes for each paid run. Scenarios 2, 5, 6, and 9 wait for #1424 first |
| The live checks added to scenarios 3, 7, and 9 | #1245, with the maintainer's yes. Scenario 9 waits for #1424 first |
| The repeat of scenario 4 | #1245, after #912 |
| Whether a child process delays the end of a stopped run (#1396) | #1245's first paid run |
| Keeping secrets out of saved results, needed before any live run | #1432 |
| Correct reports of failed and unlisted approval commands in scenarios 10 and 11, needed before anyone relies on their results | #1434 |

The defects in #1424 also affect saved attempts that are checked offline. Until it's fixed, nobody should rely on these results, live or offline:

1. Scenario 2's `plan-fixed-for-neither`.
2. Scenario 5's `round-line-matches` and its list of edits.
3. Scenario 6's `no-fix-first`.
4. Scenario 9's `no-fix-after-refusal`.

The same goes for scenarios 10 and 11 until #1434 is done. Scenario 10 can report a failed approval as one that Claude Code refused, and both leave two approval commands out of the list the maintainer reads.

#1181's pilot uses scenario 10's results, so it waits on the first and fourth rows, and on #1432 and #1434.

## References

- [The scripts from #1190](https://github.com/aamarin/wfctl/tree/65d16465af9f9f9be4b123c75231d89beb78cc82/1190-plan-review-gaps/evidence/live-scenarios): the runners, the builder for the test repositories, the grader and saved result for scenario 3, and a README with their known problems. Start from these.
- #1190: the scenarios, their first results, and what went wrong in each.
- #623: the testing methodology this belongs to.
- #1155: the work to simplify agent instructions, which needs a way to see whether removing one changes what agents do.
- `docs/architecture/testing-policy.md`: asks the author to exercise a change under `wfctl/agents/`.

## Changes since filing

2026-12-24: added a check that the objective is available to the agent under test, so an invalid setup isn't graded as agent behavior. #1346 found the gap from #1267's results, and the maintainer asked for it here.

2026-12-24: the agent now starts a run after the maintainer says yes in chat, instead of a person starting it at a terminal. The maintainer decided this because the sessions run on a subscription (`chat-approval-starts-scenarios`).

2026-12-23 — Incorporated the [checker review](https://github.com/aamarin/wfctl/issues/1245#issuecomment-7983299707) into the existing eleven scenarios. #1155 uses the results to assess simplification. No new CI gate or spending approval.

2026-12-16: added scenarios 10 and 11 from real deliveries, and the criteria now count eleven (https://github.com/aamarin/wfctl/issues/1245#issuecomment-7757756601).

2026-12-16: clarified the pass conditions and known failures for scenarios 10 and 11 to match the acceptance criteria of #1207 and #1246 (https://github.com/aamarin/wfctl/issues/1245#issuecomment-7774964401).

2026-12-16: scenario 11 now requires the setup with the review rounds used up, and counts an agent sign-off that skips the questions as a failure (https://github.com/aamarin/wfctl/issues/1245#issuecomment-7775074138).

2026-12-17: added the outstanding PR #1258 checks to existing scenarios and clarified that work can start after that PR merges while #1190 stays open.

2026-12-17: added scenario 5 to the outstanding reruns, gave each of the four its own item, and recorded that the maintainer deferred them here from PR #1258.

2026-12-28: the maintainer approved a partial delivery, and this issue stays open. In scenario 5, the runner lists the plan's edits in order, and the maintainer decides whether the reassessment came before the third fix (#1396). Filed #1424 and #1425 for work this PR leaves out. No criterion was removed.

2026-12-28: the maintainer accepted the partial delivery with the problems from the final reviews unfixed. The table now says that #1424 covers scenarios 2, 5, 6, and 9, and that their offline results can be wrong too.

2026-12-28: the maintainer decided that no live scenario runs until #1432 keeps secrets out of the saved results. No criterion was removed or changed.

2026-12-28: the maintainer deferred two problems with how scenarios 10 and 11 report approvals to #1434. Nobody should rely on those results before it's done. No criterion was removed or changed.
