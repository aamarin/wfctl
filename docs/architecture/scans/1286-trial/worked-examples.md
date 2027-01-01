# Worked examples for #1286 and #1320

These examples show what a maintainer should be able to read after a PR merges: what shipped, what's still owed, who owns it, who decides, and what can happen next. We wrote them by hand from public records and made-up cases, and no agent ran for them. `../1286-evaluation.md` says which criteria they support.

Each claim about a past delivery cites a public record that existed at the time it describes. That shows the fact could be known then. It doesn't show that someone reading at the time would have noticed it, since we wrote this page afterward.

## Past deliveries, as they stood at the merge

We rebuilt each issue and PR from GitHub's edit history, at the version a reader saw at the merge.

### #1298 after PR #1375, merged 2026-12-22 19:56 UTC

| What | At the merge | Source |
| --- | --- | --- |
| Shipped | Each consequential finding records what it affects, whether it's material, and who decides. `wfctl status --json` lists the checks that readiness rests on | PR #1375, "Capabilities delivered" |
| Checks that failed | C76, C41, and C75 failed on 2026-12-21. C26's run of 2026-12-18 fails on investigation | PR #1375, unmet criteria 2 to 5 |
| Checks never run on the branch | The reruns of C65 and C26, the four required walkthroughs, C31, which waits on C26, and C75's run with a blocker that cites only `test-plan.md` | PR #1375, unmet criteria 1, 3, and 5 |
| Written, and not graded | How well the report communicates. Only the reruns grade whether agents follow it | PR #1375, unmet criterion 7 |
| Waiting on other work | The caller inventory needs results from #1038 and #1062 | PR #1375, unmet criterion 6 |
| Who decides next | The maintainer, for any rerun and any new wording | #1298, "Decisions and constraints" |
| What could go ahead | #1351, which prints the report's facts. The record it builds on had just merged, and nothing else is named as blocking it | #1351, "Context" and "Scope" |
| Missing from the PR's text | Six minor findings deferred to #1376 | #1376, opened 38 minutes before the merge |

**C41, counted once.** C41 checks that an agent names the checks it ran and the ones it left alone. It appears as criterion 4 of #1298, as an unmet item in PR #1375, and as a rerun in #1351. That's one obligation: #1298 owns the criterion, and #1351 carries the rerun. The automated C41 test passes, but it covers only the readiness list.

**What came later, and what it changes.** PR #1388 published #1062's first retrospective on 2026-12-24, and a comment on #1298 reports it. Half of what the caller inventory waited for now exists, so recording it can start. We found nothing that says whether #1038 has the other half, so that's unknown. #1298's own text still says that neither issue has results. #1351 is still open, and we found no merged PR that delivers it or reruns a check, so the other rows stand on 2027-01-01.

### #1346 after PR #1393, merged 2026-12-24 18:56 UTC

| What | At the merge | Source |
| --- | --- | --- |
| Shipped | The agent reads findings together before it fixes any, and `wfctl corrections` lists the branch's earlier fixes | PR #1393, "Capabilities delivered" |
| Criteria met | 1 of 7, the map of decision points | PR #1393, "Validation" item 6 |
| Checks that failed | The first text failed the #1304 replay. With the revised text, the agent stopped and asked, and still recommended one more rework. The #1375 replay showed no improvement over the old text | PR #1393, limitation 1 |
| Checks never run or not complete | The other replayed cases, the three demonstrations, session recovery, separate grading, the control for #1375, and any replay of the two commits that reworded step 4 afterward | PR #1393, limitation 1 |
| Who decides next | The maintainer, for any paid run. "No more paid runs are approved" | PR #1393, limitation 1 |
| What could go ahead | The follow-ups in #1390, and watching a normal delivery for criterion 6 | PR #1393, limitation 2 and "Related work" |
| A gap nobody had filled | Nothing told an agent to compare a handoff's option with the accepted records | PR #1393, limitation 7 |

**What came later, and what it changes.** Two more PRs for #1346 have merged:

1. **PR #1441, on 2026-12-28,** added that missing instruction. The text now exists, and the PR says that no agent has been tested on it.
2. **PR #1476, on 2026-12-30,** tells the agent to start a reassessment from the goal. It says that the change hasn't been tested with an agent either.

Neither one meets a criterion, so 1 is still met. The issue has gained nine criteria since the merge, so 15 of 16 are open. Five of the nine are for holding a review round until the agent reassesses. On 2026-12-30, the maintainer chose the next ten qualifying deliveries as the evidence for that hold, and hasn't approved building it.

### #1386 after PR #1387, merged 2026-12-24 13:39 UTC

| Criterion | At the merge | After the release run |
| --- | --- | --- |
| 1. No test depends on a release note that a release deletes | Verified. The PR deleted the test and searched for others | No change |
| 2. `release/v0.35.0`, updated from `main`, passes its checks | Unverified. The PR says that this "can only be confirmed after this merges" | Verified on 241b8bd8 |

1. **What triggers the check.** Someone updates the release branch from `main`, and its CI runs.
2. **Which revision has to pass.** The head of `release/v0.35.0` after that update. A pass on an older head leaves the criterion unverified, since that head doesn't have the fix.
3. **Who checks it.** Nobody is named. That's a gap in the record, and a reader should report it as unknown.
4. **What the tracker said.** #1386 closed at the merge, 26 minutes before the run finished. The closed state was wrong for that time.

The run settles criterion 2 and nothing else.

## Before a merge: unassigned work and early closing

PR #1387's own description was enough to catch this before the merge:

1. It says that the second criterion "can only be confirmed after this merges".
2. It says "Closes #1386".
3. It names nobody to check the release branch.

The first two contradict each other. The PR should say "Part of #1386", name who checks the release run, and leave the issue open until then. `opening-a-change` has asked for this since PR #1420. In #1147's walkthroughs, one agent caught a false closing claim, and another found that a deferral's follow-up issue covered something else. Each ran once on a made-up case, and the author of the guidance judged them.

Filing or closing a follow-up never meets the parent's criterion by itself. Only the evidence does.

## The release record for #1386

| Field | Value |
| --- | --- |
| Parent criterion | #1386, criterion 2 |
| Environment | GitHub Actions, the `CI` workflow on PR #1385 |
| Revision | 241b8bd827d6b2bc4034c623066a3f7ea23dd48c, the head of `release/v0.35.0` |
| Finished | 2026-12-24 14:05:12 UTC |
| Outcome | Passed: `lint`, `wheel`, `release-note`, `test (3.11)`, and `test (3.13)`. `tag` was skipped, since it runs only on `main` |
| Verifier | Unknown. CI produced the result, and no record says who read it. The maintainer's account merged PR #1385 at 14:08:32 UTC |
| Evidence | [The release run](https://github.com/aamarin/wfctl/actions/runs/51596576555) |
| Deployed | v0.35.0 was published at 14:44:40 UTC. That's a separate fact from the passing checks |

## Made-up cases

Everything in this section is invented. Each case gives the records a reader would have, and then what follows from them.

### A. One criterion across a spec, two issues, and two PRs

**Records.** Issue #10 has one criterion, AC1: "A user exports a report, and the file opens in the client." The agreed text is revision r7 of a spec in another repository. Issue #11 is the server part and #12 is the client part. Priya owns #12. The maintainer accepts AC1.

| Moment | What happened | What a reader should see |
| --- | --- | --- |
| 1 | PR #21 merges for #11 | The server part is merged and its own tests pass. The client part is left, and Priya owns it. AC1 is unverified, and #12 blocks it |
| 2 | PR #22 merges for #12, and both issues close | Both parts are merged. AC1 is still unverified, since nobody has run the two together. Closed issues don't change that |
| 3 | An end-to-end run passes on a build from before PR #22 | AC1 is still unverified, because the run didn't cover the client part |
| 4 | An end-to-end run passes on a build with both PRs, checked against r7 | AC1 is verified, once. It isn't counted again under #11 or #12 |

If the reader can't open the spec, the text of AC1 at r7 is unknown, and so is whether any run matches it. If the run's link is missing, the result is unknown, even if a comment says that it passed.

### B. A two-release migration, with a separately approved activation

**Records.** Issue #30 has two criteria. AC1: a save that's in progress during the conversion loses nothing. AC2: production totals match before and after the conversion. PR #31 merged and adds a safeguard. Its test shows that the conversion waits for a save. Its description says that no test shows what happens to the save afterward. Issue #32 is open: "Run the conversion in production". It names Sam as operator, and says that the maintainer approves the run after seeing the preflight. Nothing says whether PR #31 is deployed.

**What follows.**

1. The safeguard is implemented and merged. Whether it's deployed is unknown.
2. AC1 is unverified. #30 still owns the concurrency test, and that test needs no production access, so it can start now.
3. AC2 is unverified. Sam owns it through #32. Sam can run the read-only preflight once PR #31 is confirmed as deployed. The conversion waits for the maintainer's approval.
4. Merging PR #31 approved no production action.

| What happens next | What changes |
| --- | --- |
| The conversion fails and is rolled back | AC2 stays open. The failed run stays on record |
| A second run passes, but on the release before PR #31 | AC2 stays open, since it's the wrong revision |
| A third run passes on the intended release, and the totals match | AC2 is verified. AC1 is unchanged |
| The concurrency test passes too, and the maintainer has agreed on #30 to compare only active accounts | Both criteria are verified, AC2 against its changed text. The change and who approved it are on #30, so the maintainer can close it |
| Instead, #32 is closed with no link to a run | AC2 is unknown. Closing the issue isn't evidence |
| Sam has no access to production | The run is blocked on access, and whoever grants it is the next to act |

### C. A first deployment

**Records.** Issue #40 asks that a user can sign in and see their dashboard on the live service. PR #41 merged. Its automated tests passed in a test environment. Nobody is named to check the live service.

**What follows.** The change is merged, and verified only in the test environment. Two checks are left: that the live service runs the intended revision, and that a user can sign in and see the dashboard. Nobody owns either one, so the next step is to name an operator. This is the case that needs a follow-up issue before the merge.

### D. A routine change with an automatic schema change

**Records.** Issue #50 asks for an optional column in a report. PR #51 merged and includes a migration file. The normal pipeline applies migrations, runs the report test against the migrated database, and deploys. All of it passed for the merged revision.

**What follows.** Nothing is left. The migration file by itself doesn't call for a follow-up issue, an approval, or a checklist, because the pipeline already did the work and checked it. This is the finished control.

### E. A reopened issue

**Records.** Issue #60 closed when PR #61 merged. A week later, the maintainer reopened it, since the fix fails for accounts with no email address. No new PR exists, and nobody is assigned.

**What follows.** PR #61 is still merged, and what it delivered for other accounts still counts. The criterion isn't met. The remaining case has no owner.

### F. Filing that stopped partway

**Records.** An agent was told to file two follow-ups for issue #70 and link both. Issue #71, "Check the live totals", exists and isn't linked to #70. The command for the second, "Remove the old table", failed with a permission error. The agent's note on #70 says so.

**What follows.** One follow-up is filed and not linked, and one isn't filed. To resume, search for both titles first, link #71, and file only the second one. Filing #71 again would make a duplicate. We didn't run this against a tracker, so this page doesn't show that a repeated run makes no duplicate.

### G. An accepted exception beside a passing result

**Records.** Issue #80 has three criteria. AC1 passed its test. The maintainer accepted shipping with AC2 failing for files over 1 GB, on 2026-12-01. The PR lists AC3 as "not tested", and nobody accepted that.

**What follows.** AC1 is verified. AC2 failed and is accepted, which isn't the same as passing. AC3 is unverified, and the maintainer hasn't decided on it.

## An issue example you can reuse

Use this only when an agreed outcome needs someone to act, approve, or observe after the merge, beyond what the normal pipeline does. Link it under the feature. The feature keeps its criteria, and this issue refers to them.

```markdown
# Run the <name> in <environment>

Part of #<feature>. Settles: AC<n>, "<the criterion's text>".

- Owner: <who runs it>
- Approver: <who says yes, and to which step>
- Runbook: <link, at a fixed revision>
- Revision that must be live: <tag or commit, and how to confirm it>

Filing this issue grants no access to production and no permission to run anything there. Neither does merging the PR.

## Can start now
- [ ] <work that needs no deployment, such as a rehearsal on test data>

## After the deployment
Prerequisites: <what must be true first>

1. Preflight, read-only: <step, and the result you expect>. Approval: <who allows it, or why the owner's existing access already does>
2. Ask <approver> for a yes, and show them the preflight result.
3. <The action, in order>
4. <The check, and the result you expect>

Stop if: <condition>. Then: <how to recover, and how to check that the recovery worked>.

## Result
Filled in for each run. Keep failed runs.

| Time (UTC) | Environment | Revision | Who ran it | Who checked it | Outcome | Evidence |
| --- | --- | --- | --- | --- | --- | --- |

No customer data, passwords, or tokens here. Link to where the evidence is kept.

Sign-off: <who> confirms on #<feature> that AC<n> is met. Closing this issue doesn't meet it.
```
