## Where this stands

As of PR #1476, merged 2026-12-30.

**Merged:**

- PR #1393: the agent reads review findings together before fixing any, and `wfctl corrections` lists the branch's earlier fixes.
- PR #1441: the agent is told to check what would make its recommendation wrong before asking you.
- PR #1476: a reassessment starts from the goal, a fix to a plan is checked before the edit, a reminder comes with each message, and live scenario 12 exists.

**Met:** AC1 (evidence in PR #1441; PR #1476 repeated the check for its own change). The goal itself is not shown: nothing yet shows that agents follow the new guidance.

**Accepted as is:**

- 2026-12-24, in session: the plan for PR #1393 was accepted without a fifth full review of its last edits.
- Date not recorded, noted in the body of PR #1476: scenario 12 arrived in one commit with its tests, as a one-time exception to test-first.

**Still owed:**

In this table, "maintainer approves runs" means that live scenario runs wait for #1432 and then for the maintainer's separate approval.

| What's owed | State | Carried by | Next step, and who has to approve it |
| --- | --- | --- | --- |
| AC2: replay the four workstream cases and the review-limit case | built but not verified | this issue | Run the cases with their controls; maintainer approves runs |
| AC3: verification proceeds while edits wait, a gap needs more work, evidence ends iteration | built but not verified | this issue | Show all three; maintainer approves runs |
| AC4: a fresh session recovers a hold and changes course with new evidence | built but not verified | this issue | Replay; maintainer approves runs |
| AC5: grade judgment, authority and first-read understanding separately | built but not verified | this issue | Grade replays and compare cost and misses; maintainer approves runs |
| AC6: show the result in a normal delivery | built but not verified (left explicitly open) | this issue | Observe a delivery; the records name no approver |
| AC7: replay #1375 and its control | built but not verified (one earlier replay did no better than the old text; control not run) | this issue | Run both on the current text; maintainer approves runs |
| AC8: replay both #1398 variants | built but not verified | this issue | Replay; maintainer approves runs |
| AC9: reassess the four major and two minor findings in that case | built but not verified | this issue | Replay; maintainer approves runs |
| AC10: hold in the original case, merge in the control | built but not verified | this issue | Replay; maintainer approves runs |
| AC11: check what would make a recommendation wrong, with a control | built but not verified | this issue | Run a checkable case and one needing approval; maintainer approves runs |
| AC12 to AC15: the hold in `wfctl review start` and its tests | not built | this issue (#1171 owns detecting the skipped reassessment) | Gather the evidence in the next row first. Before design, settle what ends the hold and amend `fix-commit-names-corrected-rule`; maintainer approves building and the amendment |
| Evidence on whether to build the hold, from the next ten qualifying deliveries | unknown | this issue | Record them by [`enforcement-evaluation.md`](https://github.com/aamarin/wfctl/blob/specs-trunk/1346-reassess-from-goal/enforcement-evaluation.md); maintainer decides on the result |
| AC16: grade the agent's judgment apart from the hold | not built | this issue | Run a shared-cause case and a control after the hold exists; maintainer approves runs |
| Grade ten consequential decision requests (six done) | unknown | this issue | Grade four more; two or more repeats of the failure prompt a look at keeping, revising or removing the text |
| A check that the agent reassesses before it edits (O18) | not built | this issue | Choose another way to evaluate it; the records name no approver |
| Run live scenario 12 | built but not verified | this issue | Run both versions; maintainer approves runs |
| Findings on a plan: read them together and fix by cause, in a small PR | not built (PR #1476 covers only checking fixes to a plan) | this issue | Open the PR ([agreed 2026-12-29](https://github.com/aamarin/wfctl/issues/1346#issuecomment-8178018470)); maintainer accepts the `findings-resolved-by-shared-method` amendment |
| Link from `delivery-assessment.md` to the asking guide, with a test | not built | this issue | Add it before the merge-recommendation replays; the records name no approver |
| Cost limit should also cover checks the agent is already allowed to run | not built | this issue | Fix if the graded requests show a check that wasn't worth its cost; a third correction of this rule needs a reassessment first |
| Ask again what answers the need before another plan review round (proposed from #1400) | not built | this issue | Decide whether to adopt it, then replay #1400 with a control; maintainer approves runs |
| Evaluation cases proposed in comments (#1267, #1350, #1370, #1384, #1245, #949) | unknown (no record of a run on the guidance) | this issue | Settle expected answers and choose which to run; maintainer approves runs |
| Check that an evaluation's objective reached the agent under test | unknown | #1245 | Confirm that #1245 covers it |
| Testing review findings left open in the test plan (eight from PR #1441, seven from PR #1476) | not built | nobody | Changing the planned part needs another testing review; TR-011's missing link has its own row above |
| Unattended reading of past fixes without a permission prompt | built but not verified | nobody | Show it in an unattended session |
| Two skill wording fixes, a `wfctl measure` commit-reading gap, and a branch-base lookup | unknown | #1390 | Check #1390 |
| Scenario 12 report and release note wording (#1466) | unknown (no record here shows the change merged) | nobody | Confirm the release note fix landed before the release that includes PR #1476 |
| "Refused" or "not run" claims in scenario 10 and the shared live report | not built | #1477 | Work #1477 |
| Release of the merged work | unknown | nobody | Check whether a release includes all three PRs |

Where the records disagree, the newest is used. On the hold, PR #1476 says it ships separately, and the [2026-12-30 decision](https://github.com/aamarin/wfctl/issues/1346) adds that evidence comes first and building isn't approved. On plan findings, scope item 7 still leaves them to `/plan-review`, but the maintainer's 2026-12-29 agreement changes that.
