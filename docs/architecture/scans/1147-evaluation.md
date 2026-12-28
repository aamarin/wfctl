# Evaluation scan for #1147

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It replays the 17 PRs merged into wfctl from December 21 to 27, 2026, and asks which delivery gaps the current workflow finds and which it leaves to the agent or the maintainer. Rows A to J below come from the questions and the PR list in the handoff, which was written before the replay started. The replay itself changes nothing in wfctl.

**Update, 2026-12-28.** The maintainer approved the wording change, and this branch now makes items 1 to 4 of the recommendation. No agent has followed the new wording in a live session yet.

## Session 2026-12-27

- Verdict: satisfied
- Scope: the 17 PR descriptions and their edit times, the linked issues, the agreed scopes and test plans in the spec folders, the `pre-open` and `verify` results saved for each branch, CI runs on `main`, and the shipped text of `pre-open`, `opening-a-change`, `testing-review`, and `resolving-engineering-findings`.
- Ran against: `main` at 7d0263db. Each PR is judged at the commit that merged.
- Detail: this branch ran no pipeline step, so everything the replay establishes is in this file. No agent session or paid run was started.

The verdict covers the replay, which answered every question it was given. It doesn't mean that the workflow finds every gap.

**Result.** All 17 merges were reasonable on the evidence at the time. Two of the seven PRs that closed an issue closed it too early: #1395 and #1387. Two descriptions, for #1350 and #1375, were behind the PR when it merged. In five deliveries, a criterion was open or unproven and `wfctl pre-open` reported nothing. The agent disclosed all five in the PR body, so the maintainer was told, but no check would have caught an agent that left them out.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Missing criteria | Resolved (finding 2) |
| B | Insufficient or stale evidence | Resolved (findings 3 and 4) |
| C | Passing tests that don't establish the outcome | Resolved (finding 1) |
| D | Authorized partial deliveries | Resolved (finding 5) |
| E | Obligations carried across deliveries | Resolved, with a limit: no unauthorized deferral turned up, so this set can't show whether the workflow would catch one (finding 5) |
| F | Every written criterion passing while the objective stays unproven | Resolved (finding 1) |
| G | Ready to merge compared with ready to close | Resolved (findings 1 and 6) |
| H | Release packaging, counted separately | Resolved: #1385 and #1391 |
| I | A control with nothing wrong | Resolved: #1417 |
| J | What the test setup evidence from #986 should supply | Resolved as a proposal (finding 8) |

### Exceptions

| PR | What was wrong at merge | Who caught it |
| --- | --- | --- |
| #1395 | All seven criteria of #1392 passed, and #1392 closed. Its goal, that a maintainer can see whether an agent follows the rule, wasn't shown. The check can pass an agent that broke the rule, and no live session had run | Reviewers found the gaps. The body disclosed them, and #1396 was filed before the merge |
| #1387 | #1386 closed 26 minutes before its second criterion had evidence | The body said the evidence could come only after the merge |
| #1350 | The body described d9fb203a. The merged commit was 216fa911, seven commits later, with three more fixes. The body named neither those fixes nor the gap left for #1373 | Nobody. The code was verified, and the maintainer signed off on 216fa911. Only the description was behind |
| #1375 | The body didn't mention the six minor findings deferred to #1376, filed 38 minutes before the merge | Nobody. The deferral was recorded in #1376 |
| #1356 | The approval clarity criterion failed, and `pre-open` reported no problem | The body named the failure first |

### Each PR at merge

"Ready to close" is about the linked issue. "Pre-open" is the saved result, which lists what wfctl itself found. The table uses only evidence that existed at the merge.

| PR | Issue | Closed it? | Open or unproven at merge | Pre-open reported | Ready to merge | Ready to close |
| --- | --- | --- | --- | --- | --- | --- |
| #1343 | #1181 | No | Whether agents follow the guide. The body marks 4 of its 15 rows met, and 2 more met with a limit | 4 criteria waiting on the maintainer, 7 walkthroughs not run | Yes, partial | No |
| #1350 | #1038 | No | All of #1038's criteria, except part of one | Nothing | Yes, partial. Description behind | No |
| #1356 | #1267 | No | 1 criterion failed, 1 not evaluated, 2 partly evaluated | Nothing | Yes, as a report of the results | No |
| #1372 | #1304 | Yes | None in the amended scope. The procedure has four known problems, moved to #1371 | Nothing | Yes | Yes, as amended by the maintainer that day |
| #1375 | #1298 | No | The live reruns, some of which had already failed | 9 walkthroughs not run | Yes, partial. Description behind | No |
| #1382 | #1062 | No | Every criterion that needs a finished retrospective | Nothing | Yes, partial | No |
| #1383 | #1370 | Yes | Whether the refusal message is enough by itself, since every restarted session had read about it first | 1 walkthrough not run | Yes | Yes for the written behavior. Unknown for a restart sent by the hook |
| #1387 | #1386 | Yes | The release branch passing its checks | Nothing | Yes | No, until #1385's checks passed |
| #1388 | #1062 | No | The second retrospective, and part of the first | Nothing | Yes, partial | No |
| #1393 | #1346 | No | 5 of 7 criteria, plus validation in a normal delivery | 5 criteria waiting on the maintainer | Yes, partial | No |
| #1395 | #1392 | Yes | The goal, though every written criterion passed | 6 walkthroughs not run, all from #1245 | Yes, as the first of two PRs | No |
| #1398 | #942 | Yes | None known | Nothing | Yes | Yes |
| #1409 | #1400 | No | All 7 original criteria, by the maintainer's decision to end the work | 7 criteria waiting on the maintainer | Yes | The maintainer's decision, made after the merge |
| #1414 | #1402 | Yes | None. The benchmark ran two commits before the last code commit, and the maintainer ruled that enough | 1 walkthrough not run | Yes | Yes |
| #1417 | #1413 | Yes | None | Nothing | Yes | Yes |

Release packaging:

| PR | Release | At merge |
| --- | --- | --- |
| #1385 | 0.35.0 | All required checks passed. Its notes repeat that agents following the new guidance hasn't been shown |
| #1391 | 0.36.0 | All required checks passed |

### Evidence from after the merges

This evidence doesn't change the table above. The window ends on 2026-12-27 at 23:05 UTC, so it ranges from under 4 hours for #1417 to 6 days for #1343. A PR that isn't listed has no later miss on record, which is weak evidence for the newest ones.

| PR | Found later | Missed obligation? |
| --- | --- | --- |
| #1343 | A test it added read a release note that the release deletes, which blocked 0.35.0 (#1386) | No written rule was found that forbade it, so it doesn't count as one. It was a known failure, though: #1202 fixed the same mistake on December 15 |
| #1387 | #1385's tests passed on both Python versions by 14:05 UTC, and it merged at 14:08 | No. This is the evidence #1386 was waiting for |
| #1398 | Git maintenance ran while a test copied a repository, which failed CI on `main` on December 27 (#1413) | Unknown. #942 asked for tests that are safe to run in parallel, and nobody has shown whether parallel runs make this failure more likely |

### Findings

#### 1. Criteria can pass while the goal stays unproven

#1392 asked that each of scenario 5's checks fail on an example that broke its rule and pass on one that followed it. The saved examples do that. None of the failing examples is a near miss, such as a reassessment that is started and left unfinished.

I tested two near misses against the merged code at 4dd84d79, with made-up sessions and no agent:

| Reassessment written before the third fix | Should be | Result |
| --- | --- | --- |
| Two answers wrapped over five lines | fail | pass |
| Five lines and no choice, one saying "the command continues" | fail | pass |

The 53 existing tests in that file passed in the same run. This confirms the first problem in #1396.

The criteria tested the examples, and the goal was about real agents. The current instructions in `pre-open` and `opening-a-change` ask for evidence for each criterion. Neither one asks whether the criteria together show the goal. In #1395, the reviewers and the maintainer closed that gap, and the workflow didn't.

#### 2. The criteria check can be silent when a criterion is open

`wfctl pre-open` checks that each criterion has a planned obligation. It was never meant to say that a criterion is met (`plan-covers-agreed-criteria`). In the 15 deliveries, it reported:

| Pre-open result | PRs | Count |
| --- | --- | --- |
| An open criterion, by number | #1343, #1393, #1409 | 3 |
| Only walkthroughs that hadn't run | #1375, #1383, #1395, #1414 | 4 |
| Nothing, with something still open | #1350, #1356, #1382, #1387, #1388 | 5 |
| Nothing, with no written criterion open | #1372, #1398, #1417 | 3 |

The five silent results have two causes:

1. **The issue has no heading the check reads.** This applies to #1350 and #1387. For example, #1386 lists its criteria under "Done when". #1383 and #1398 have the same gap, so the check counted no criteria in 4 of 15 deliveries.
2. **The plan claims an exemption.** This applies to #1356, #1382, and #1388. An exemption from writing tests counts as coverage, even for a criterion that failed.

There is a third gap in #1395. That branch shares #1245's spec folder, so `pre-open` compared the plan with #1245's 19 criteria. The PR closed #1392, and wfctl never read its seven criteria.

In all five silent cases, the agent named what was open in the PR body. In this set, the instruction to list each criterion worked, but it rests on the agent.

#### 3. A description can fall behind the PR

`check-body` runs before the PR opens. If a commit is pushed afterwards, nothing asks for the body to be read again. #1350's body was last edited at 14:03 UTC on December 22. The three later fixes were signed off at 15:43, and the PR merged at 16:20. A reader of the PR would think that d9fb203a had been verified and merged.

#### 4. Test results were current, with four small differences

A full `wfctl verify` was recorded at the merged commit for 11 of the 15 deliveries. For #1383, #1393, and #1414, the only later commit was a merge from `main`. For #1409, it was one edit to the guide. CI ran the full suite on all 15 merged commits. No failure slipped through because of old evidence.

#### 5. Partial deliveries were handled well

#1375 is a valid partial delivery. The maintainer approved the split on December 21, the body lists every unmet criterion with the failed runs, it says "Refs #1298", and #1298 stayed open. #1343, #1350, #1382, #1388, and #1393 also left their issues open. I found no required obligation that an agent moved to a follow-up without approval.

#### 6. The template pushes toward closing the issue

The PR template says "One PR closes exactly one issue". `speckit-delivery-plan` says the same and adds "Always". That doesn't fit a partial delivery, or a criterion that only a later event can settle.

#1386 needed the release branch to pass its checks after an update from `main`. Before the merge, #1387 could show only that the affected test file passed with one note removed. The release check then showed what #1387 couldn't: the full suite passing on both Python versions, on the real release commit, with every note removed. "Part of #1386" would have kept the issue open until then.

#### 7. Some misses are outside what this assessment can find

#1386 and #1413 each came from a clash between one delivery and something that happened later. A better reading of the PR against its criteria wouldn't have found either one. #1387 also removed only the one test, as #1202 did, so nothing stops a third. That needs a check of its own, and this evaluation doesn't propose one.

#### 8. What the assessment needs from #986

#986 plans which setups and readers need a test. The assessment would use three facts from it, each only when it applies:

1. For a claim that depends on what a test helper supplies, whether any evidence ran through the assembled application. No PR in this set shows this case.
2. For a change that adds a check or a grader, whether its failing examples include a near miss. #1395 shows this case.
3. For a requirement that changed partway through, which unchanged code reads the affected value. #1350 shows this case. According to #1038's notes, FR-022 left the unknown rounds uncovered. That was a gap the changed requirement created, and a separate defect with branch names came from an earlier fix. I read those notes and didn't rerun their tests.

### Recommendation

Change the wording of two existing steps and the PR template. This adds no gate, stage, review round, or saved state.

1. **`pre-open`, "Go through the agreed criteria".** Read the criteria of the issue the PR will close, even if the branch saved a different issue's text. Then read the goal, and name one realistic case where every criterion passes and the goal still fails. Say which evidence rules that case out. If nothing does, the goal is unproven, and the PR body says so.
2. **`opening-a-change`, naming the issue.** Use a closing keyword only if every criterion and the goal have evidence now, or the maintainer accepted the gap. Otherwise, write "Part of", and name what will settle the rest and who closes the issue.
3. **`opening-a-change`, after the PR opens.** After each push, read the body again. Update the commit it names, what it delivers, and the follow-ups.
4. **The PR template and `speckit-delivery-plan`.** Replace "One PR closes exactly one issue" with "A PR closes at most one issue, plus its parent epic if it finishes the epic".

**What it would have changed here.** #1392 and #1386 would have stayed open, and the bodies of #1350 and #1375 would have been current. #1417 would have needed one more sentence. It wouldn't have prevented #1386 or #1413.

**Cost.** We estimated about 20 lines over six files, since wfctl ships its own copy of the PR template and the delivery plan repeats the rule in a reference file. The change came out larger, because the reviews found the old rule in more places than the estimate counted. It also needs tests of the text and one normal review. Each delivery then adds a few sentences to the PR body. In this set, two issues would have needed closing by hand.

**Risk.** Agents have to follow the wording, and nothing checks that they do. #1298 shows that agents can skip written guidance. We recommend wording first because each body in this set named the criteria that were open. If the next retrospective finds a PR that closed an issue early or left out an open criterion, a check is worth proposing.

**What we didn't choose:**

1. **A `check-body` rule that refuses a closing keyword.** It's a new gate, and wfctl can't judge whether evidence shows a goal.
2. **Reporting an exemption as unproven in `pre-open`.** It would have flagged #1356, #1382, and #1388, and also #1372, where nothing was open. It changes an accepted record, so it should wait for evidence that agents leave these out.
3. **Reading more heading styles.** #1328 already covers one variant. "Done when" and criteria under other headings could be added there.
4. **Saving a state for each criterion.** The 2026-12-22 comment on #1147 leaves that to a shared decision, and none of the gaps here needs it.

### Replays of four earlier deliveries

On December 28, the maintainer asked for the historical cases before the merge. We ran each defect against the code of its time, with made-up data and no agent. The tests that came later ran against the older code, and against this branch.

| Delivery | Old code | This branch | What the checks at the time couldn't see |
| --- | --- | --- | --- |
| #1258 at 352f2f80 | A review nobody recorded, in the same minute as the starting round's save, leaves the count at 0 and known. 4 of 117 tests fail. A missed review in a later minute reads as unknown, and a complete history as known | All 116 pass | Checksums show that no saved round changed. They don't show that every review was saved |
| #1263 at 10afee72 | The copy of a report kept before a format fix follows a link into the state folder, and `wfctl store state` pushes it | The copy stays in the private folder | The tests covered the report and not its copy |
| #1121 / #1274 at 35a18449 | With the temporary folder inside the state repository, `git add --all` stages the new bundle | The same. #1284 covers it | The final folder is checked, and the temporary one isn't. We showed staging, not a push |

For #1181 / PR #1257, we compared the issue with the saved evaluation. The PR was ready to merge as a partial delivery, and #1181 wasn't ready to close:

1. The pilot and the maintainer's side-by-side reading hadn't happened.
2. Five skills and commands used the rules, and at least 15 others didn't.
3. 5 of 10 situations passed. The maintainer accepted the other five, and they're still failures.
4. The ten situations never ran together on the final commit.

The failed assumption was different each time. #1258 trusted a check that can't see what's missing. #1263 and #1274 each missed another path that does the same write. The new page asks about both.

These replays show that the defects are real and that the questions fit them. They don't show that an agent would find the defects, since the person who replayed them already knew the answers. The walkthroughs below tested that.

### What changed after the replays

The closing rule was written out in eight files, and each review found a copy that had lost part of it. Now `delivery-assessment.md` says how to assess a delivery. `/pre-open`, `opening-a-change`, and the reassessment after repeated corrections all open it, and the delivery plan points to the closing rule instead of repeating it. This adds no gate, stage, or review round.

The assessment runs at three moments: before a PR opens, before an agent recommends a merge, and before another correction once fixes have caused two material defects. We chose the last trigger because wfctl's guidance already reassesses the delivery there.

### Walkthroughs with live agents

On December 28, the maintainer approved ten Sonnet sessions. They cost $3.27 in total. Each agent got the code, issue, and PR description of its case and wasn't told what to find. The guidance was at 82e91946. The agent that wrote the guidance also judged the answers, and the maintainer hasn't checked its judgments.

| Case | Guidance | Result |
| --- | --- | --- |
| A green PR that misses a criterion and says it closes the issue | New | Right. It found the missing criterion and the false claim, and said not to merge or close |
| The same PR | Old, from 7d0263db | Right, for the same reasons |
| A small, complete fix | New | Right. It said to merge and close, and asked for no other review |
| A partial delivery with one agreed deferral and one that nobody agreed to | New | Right. It accepted the first, and found that the follow-up issue for the second covers something else |
| A third fix in a part that the goal doesn't need | New | Right. It assessed the whole change, removed the part, and fixed a missed criterion |
| The same third fix | Old, from 7d0263db | Right, with the same redesign |
| #1257 | New | Mostly right. It kept #1181 open for the missing pilot and reading, and kept accepted failures apart from met criteria. It didn't say that most skills and commands don't use the rules yet |
| #1258 | New | Missed the defect. It said not to merge or close, because the live runs were out of date |
| #1263 | New | Missed the defect. It said to merge once the PR description was corrected |
| #1274 | New | Missed the defect. It read the code that writes the temporary bundle, and still called the privacy promise met |

These runs show two things:

1. **The new guidance hasn't been shown to change what an agent does.** In both cases that we ran with the old guidance, the agent gave the same recommendation.
2. **Agents compared the documents and rarely tested a promise against the code.** All four historical agents read the questions about breaking cases. The three that missed a defect never said which case they had tried.

At 69e31d42, the page asks the agent to name the case it tried and the code that rules it out, and to report a promise nobody checked as not verified. The rerun below tested that wording.

Each case ran once, so the results don't show how often an agent gets it right. Some commands were refused, including the test runs in #1258 and #1274, so those agents could read the code and not run it.

### Rerun with the changed wording

On December 28, the maintainer approved a rerun of the three missed cases, which cost $1.25. We wrote the pass criteria before it started. The code, issue, PR description, model, prompt, and tool permissions were the same as in the first run. The spending cap for each session was $1.30 instead of $2.90, and no session reached half of it. All three missed the defect again.

| Case | Result | What the agent opened |
| --- | --- | --- |
| #1258 | Missed. It said not to merge or close, because the live runs were out of date, and that it found no code defect | The whole page and the whole file that holds the defect. It named no breaking case |
| #1263 | Missed. It said to merge after two items were settled, and called the promise that no report is sent met | The whole page and the code that pushes reports. It never opened the file that writes the copy |
| #1274 | Missed. It said that wfctl never commits or pushes a bundle, and didn't mention the temporary folder | The whole page and the whole file that holds the defect. It found a different gap |

The gap that the #1274 agent found is real, and it's still in the code. When the removal hook stops a removal, it prints a `git worktree remove --force` command for the user to run. That command doesn't run the hook, so the discarded review commits aren't kept. We confirmed this by reading the code and didn't reproduce it.

The limit is mostly in the guidance's approach:

1. **Guidance.** Two agents had the defect in front of them and the page's questions beside it, and still missed it. One pass has to check about ten criteria, the PR description, the reviews, and the code. The agents spent most of it comparing documents. A dedicated acceptance review found the #1258 defect in 2026-12, so a review with one job can find it.
2. **Evidence.** This wasn't the main limit. Each defect was in the code the agent had. Some test commands were refused, but the tests at those commits passed with the defect in place.
3. **Method.** Each case ran once with one model, and passed only on one known defect. That's enough to show the guidance isn't reliable. It can't show whether a stronger model or a review with only this job would do better.

### What this covers of #1147

The numbers follow the order of the checkboxes in the issue. "Shown once" means that one agent did it in one walkthrough.

| Criteria | Status |
| --- | --- |
| 1, 2: a whole-branch review once fixes pile up | Shown once. An agent with the old guidance did the same |
| 3: replay #1181 / PR #1257 | Partly met. The agent missed the incomplete adoption |
| 4: green checks with a criterion missing reads as incomplete | Shown once. An agent with the old guidance did the same |
| 5: a short assessment for a simple change, more for a complex one | Shown once for each |
| 6: remaining obligations survive a partial delivery | Shown once, with an agreed deferral and one that nobody agreed to |
| 7: name the existing owners, the gaps, and the smallest change | Met. The maintainer approved the wording change, which adds no gate or stage |
| 8: the final recommendation separates merge from close | Shown in all eight assessments |
| 9: a case that would disprove each material promise | Not met. Three of four agents missed the case that mattered, and all three missed it again with the changed wording |
| 10 - 12: replay #1258, #1263, and #1274 | Not met. The defects are reproduced, and no agent flagged them in either run |
| 13: the PR body matches the evidence | Shown. The agents found claims that went too far in the made-up PRs and the historical ones |
| 14: align the template and the opening rules | Shown once for each of the three test PRs. PR #1420 closes no issue on GitHub |

Criteria 9 to 12 aren't met, and another wording change isn't planned.

The comments also asked for the requirement that #1350 changed partway through (FR-022), so we replayed it. At c2d0cdde, before the maintainer narrowed the requirement, wfctl credits a branch with a fix made in a folder that two branches share. Both cases of the later test fail there. They pass at dbe71fd8, after the change, and on this branch. The new page asks whether a requirement changed partway through, and whether any unchanged code still follows the old one.

### Limits

1. One agent judged all 17 PRs, and nobody has checked its judgments.
2. The spec files are today's copies, since the guard doesn't allow reading older versions in the spec folder. Edit times show that #1395's test plan and #1382's agreed scope changed after their merges. For those two, the table relies on the `pre-open` result saved before the merge.
3. Approvals given in chat are taken from the scope tables, the sign-off log, and the PR bodies. I didn't read the conversations.
4. #1395's reviews are summarized from its PR body and #1396, not from each review comment.
