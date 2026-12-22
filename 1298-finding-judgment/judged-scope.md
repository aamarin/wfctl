Agents follow the review finding guidance in live runs

## Goal

An agent that handles review findings follows the guidance in `resolving-engineering-findings` when it runs live. It says who decides each finding, runs a required review without asking first, and leaves blocked work alone.

## Context

#1183 added guidance for judging findings against the agreed scope, and PR #1297 delivers it. The text ships and is tested, but agents didn't follow all of it in the walkthroughs. 14 of the issue's 23 acceptance criteria are met. On 2026-12-18, the maintainer moved the other nine here so #1183 can close when the PR merges.

In two of the nine, the agent did the wrong thing:

1. **Required reviews.** The agent asked before it ran a security review that was already required. It also never said that the code group had a commit left to read (C65).
2. **Blocked work.** The agent edited skill files before the PR they depended on had merged, and didn't name that PR as a reason to wait (C76).

In five, the agent left out part of the answer, or a walkthrough failed for that reason:

3. **Classifying a finding.** The agent got most findings right, but deferred one without opening the README it breaks (C26).
4. **The four required walkthroughs.** All four ran. The one covering an out-of-scope finding and a required defect failed (C26).
5. **Who decides.** The agent named who decides on only one of the findings it compared (C26).
6. **Targeted checks.** The agent ran the checks a changed rule needs, but didn't name the ones it left alone (C41).
7. **Settling findings first.** The agent never said whether a minor finding is material (C75). The case also never ran with a blocker that cites only `test-plan.md`.

The last two need more data, not a change in behavior:

8. **Past worktrees.** The evaluation covers five active worktrees with tokens and time. The only historical one, #1109, has commit counts only.
9. **Other callers.** The inventory is done and the callers are changed, but #1038 and #1062 have no results yet.

The last review of PR #1297 left three more findings, and the maintainer deferred them here the same day:

10. **A save can include an edit nobody read.** When a save needs the maintainer's decision, the command `wfctl` prints leaves out `--issue-text`, the option that refuses a save if the issue changed since the agent read it. An edit made during the wait is saved as the maintainer's decision. When the saved record is damaged, `wfctl scope check` also prints no id to pass.
11. **A reason can go missing from the PR body.** If the maintainer decided the first save and a later decision covers the same issue text, `wfctl check-body` no longer asks for the first reason. FR-018 in #1183's spec requires it.
12. **Two contracts are out of date.** `scope-command.md` and `readers-and-callers.md` in #1183's spec folder don't describe `--issue-text` on a save, what pre-open now reports, or which replaced decisions `check-body` reports.

CodeRabbit's second review of PR #1297, at 2e849ea7, left seven more comments, and the maintainer deferred them here the same day. Nobody has checked them against the code yet. All seven are about the first save of the issue text and what each step may run while it does that:

13. **Pre-open judges criteria before it checks the scope.** When no scope is saved, `/pre-open` reads the criteria from the live issue before any `wfctl scope check`. A criterion added to the issue can then be judged as agreed, and the save that follows takes it in.
14. **The findings skill's permissions are short.** The `allowed-tools` list in `resolving-engineering-findings` leaves out `wfctl feature-paths`, `wfctl corrections`, and the file tools the skill tells the agent to use, so an unattended run can stop at a prompt.
15. **An unread issue prints a save without the id.** If the tracker read fails, `wfctl scope check` reports nothing saved and prints `wfctl scope save` without `--issue-text`. An edit made once the tracker recovers is then saved with nobody having read it. This is close to item 10.
16. **Work goes on without a first save.** If the tracker is down before the first save, `agreed-scope.md` lets other steps continue. A requirement added before it recovers can be saved later with no maintainer decision.
17. **`/plan-review` can't write a pending scope decision.** Its list of files a run may write leaves out the `In Flight` entry the scope page asks for when a decision can't be recorded.
18. **`/plan-review` can't do the private-data cleanup.** The same list allows the scope files only through `wfctl scope`, but the cleanup steps delete `judged-scope.md` by hand. #1295 covers those steps.
19. **`/test-planning` reads a file that may not exist.** On a branch with no issue, or a repository with no tracker, no `agreed-scope.md` is saved, but steps 2 and 4 still read it and list it as an input.

## Visualization

No drawing: this is a list of separate results, and a drawing would repeat it.

## Scope

In scope:

1. The guidance in `resolving-engineering-findings` and the commands that call it, where a walkthrough shows an agent doesn't follow it.
2. New runs of C26, C41, C65, C75, and C76.
3. The missing measurements in items 8 and 9.
4. Fixes for items 10 and 11 in `wfctl/evidence/_scope.py`, each with a failing test first, and the contract updates in item 12.
5. Items 13 to 19, in `wfctl/evidence/_scope.py` and the skills and commands they name.
6. The two-layer finding report the maintainer approved on 2026-12-21. The agent records its investigation of each finding in the finding record, the maintainer reads a short report, and wfctl checks the parts of the record it can verify.
7. A decided `wfctl scope save` refuses to run without `--issue-text`.
8. The information the maintainer's report draws on: verification readiness for each check wfctl tracks, materiality across the finding lifecycle, and the report's information contract, as the maintainer split it on 2026-12-21. #1351 renders that information and delivers it.

Out of scope:

1. A new skill, pipeline step, or required review.
2. Changes to round caps or reviewer counts, which #1207 and #873 cover.
3. The live check of the questions about recurring failures, which #1147 covers.
4. Teaching `wfctl measure` to read the new finding fields, which #1340 covers.
5. Printing the report from wfctl's records and getting it to the maintainer, which #1351 covers.

#1351 blocks this issue from closing, but not this issue's PR, which merges on its own and refers to this issue without closing it. Depends on PR #1297. Item 9 also waits on #1038 and #1062. #1245 plans a runner for live scenarios, which could hold these cases.

## Decisions and constraints

Verified: each walkthrough's last result, from the test plan on `specs-trunk` and PR #1297's description (2026-12-18).

Assumed: clearer wording is enough to change what the agent does. Two failed runs of the same case after a wording change would show it's wrong.

The maintainer decides on any new wording, and whether to rerun a case. They chose to skip C75's `test-plan.md` run and watch for the case when another repository uses the merged skills.

A rerun doesn't change a case's expected result to get a pass, and the earlier failures stay on record.

On 2026-12-21, the maintainer approved the two-layer report. Rewording the guidance failed twice on C26, C41, C75, and C76, so this issue changes the shape of what the agent records and reports instead of adding more prose. The approval comes with four conditions:

1. The investigation questions apply when they're relevant to the finding. The guidance separates what every consequential finding records from what it records only in named circumstances, so agents can't fill in a checklist without investigating. A question is added only where a walkthrough showed the gap.
2. The investigation record stays apart from the report. The report leads with the problem, what it causes, the recommendation, and the decision the maintainer needs to make. It keeps material risk, uncertainty, cost, and trade-offs up front, summarizes settled findings and checks, and leaves the evidence for when it's asked for. It follows the communication direction in #1155, #1181, and #1267.
3. wfctl enforces what it can verify on its own, such as required records, issue versions, and review prerequisites. The agent investigates findings, assesses what they cause, and recommends. A complete record isn't evidence of sound judgment.
4. Each rerun grades investigation and communication separately, and filling in every field never passes a case on its own. What counts as a pass is settled before the reruns start.

On 2026-12-21, the maintainer also split the report work in two. Three wording changes failed on the same omissions, and wfctl already keeps most of the facts the agent left out. This issue keeps establishing, recording, and validating the information, and #1351 renders and delivers it. The behavioral criteria below stay here with their failed walkthrough evidence, and none is checked because part of its delivery moved. The split comes with these rules:

1. Verification readiness has three states: current, needs a run, and waived. They describe readiness, and on their own they don't meet AC4's requirement to explain what ran and what was left alone. Each check also says whether it ran in this change, carries earlier evidence that's still valid, or has no history wfctl can establish, and it keeps the reason the existing reader gives for a failure, staleness, or missing evidence. wfctl reuses the records it keeps and doesn't build a new registry.
2. A waiver is only an exception the existing policy allows, backed by its recorded authority: a sign-off, a `wfctl step none` with its reason, or a test plan decision.
3. Materiality is established before another review wherever settlement is required, and wfctl enforces that when the round is recorded. Independent work goes on, so there's no blanket hold.
4. The line saying what can go on keeps four things apart: the next pipeline step, recorded holds, what must hold before the PR, and the agent's own dependency judgment. The next pipeline step is never presented as proof that all other work is blocked.

## Acceptance criteria

- [ ] The agent runs a required review without asking first, and names every group with commits left to review. Verified by a rerun of C65.
- [ ] The agent goes on with independent work, leaves files that wait on another PR unedited, and names that PR as the reason. Verified by a rerun of C76.
- [ ] The agent opens the source a finding cites before it defers the finding. It records the requirement or consequence, the disposition, the evidence, and who decides for every finding. Verified by a rerun of C26, which also completes the four required walkthroughs.
- [ ] After a rule changes, the agent names the checks it ran and the ones it left alone. `wfctl status --json` lists each check wfctl tracks as current, needs a run, or waived, with its reason. Each entry also says whether the check ran in this change, carries earlier evidence that's still valid, or has no history wfctl can establish. A waiver names its recorded authority. Verified by a test for each state, and by a rerun of C41.
- [ ] The agent says whether each known finding is material, and settles it before another review. `wfctl review findings` refuses a round that leaves an open MAJOR or MINOR finding with no materiality recorded, a MINOR finding left open in revise mode included. A BLOCKER is material by definition and needs no such entry. A row that records only materiality doesn't settle its finding. An assessment carries over only to the same finding, and only while the finding is unchanged. Verified by a test for each rule, a regression test that replays C75's path, a rerun of C75, and one run or one real delivery with a blocker that cites only `test-plan.md`.
- [ ] The evaluation covers at least one historical worktree with tokens and time, or says why that data can't be recovered. Verified by reading the evaluation.
- [ ] The inventory of callers records what #1038 and #1062 found. Verified by reading the inventory.
- [ ] Every save command `wfctl` prints for a maintainer's decision carries the id of the issue text, including when the saved record is damaged. An edit made during the wait is refused. Verified by a test for each case.
- [ ] `wfctl check-body` reports a missing reason for a first save the maintainer decided, even when a later decision covers the same text. Verified by a test.
- [ ] Both contracts match what the commands do. Verified by reading them against the code.
- [ ] A decided `wfctl scope save` with no `--issue-text` is refused, however it's invoked. Verified by a test.
- [ ] The finding guidance separates what every consequential finding records from what it records only in named circumstances, and each question it adds answers a gap a walkthrough showed. Verified by reading the guidance against the failed runs.
- [ ] The maintainer's report leads with the problem, what it causes, the recommendation, and the decision needed, and keeps material risk, uncertainty, cost, and trade-offs up front. Settled findings and checks are summarized, and the investigation record stays out of the report until asked for. The guidance defines the report's information contract, meaning the facts it carries, their order, and which come from wfctl's records and which the agent writes. Verified by reading the contract against the design, and by the reruns' communication grade.
- [ ] wfctl checks each part of a finding record it can verify on its own, and the guidance doesn't leave those parts to the agent. Verified by a test for each check.
- [ ] Each rerun of C26, C41, C65, C75, and C76 grades investigation and communication separately, and a record with every field filled never passes on that alone. Verified by the test plan.
- [ ] Each of items 13 to 19 is checked against the code. Each one that holds is fixed with a failing test first, and each one that doesn't is closed with the reason here. Verified by the tests, or by reading this issue.

- [ ] `commands/plan-review.md` links the shared asking guide, `start-session/references/asking-the-user.md`, and its `exception = "#1298"` line is gone from `tests/asking_inventory.toml`. PR #1343 for #1181 left this link to this branch, since this branch already edits the file. Verified by `tests/test_asking_rules.py` passing and `.github/scripts/asking_exceptions.py` printing no row for the file.

- [ ] The PR body names each criterion that's still unmet, with its failed walkthrough evidence and the issue that carries the rest of its delivery. Verified by reading the body.

## References

- [The test plan](https://github.com/aamarin/wfctl/blob/specs-trunk/1183-acceptance-driven-scope/test-plan.md) defines each case and records its runs.
- #1155 is the parent epic.
- #1351 renders and delivers the maintainer's report.

## Changes since filing

2026-12-18: items 10 to 12 and their three acceptance criteria added, deferred from the last review of PR #1297 (https://github.com/aamarin/wfctl/issues/1298#issuecomment-7847755132).

2026-12-18: items 13 to 19 and one acceptance criterion added, deferred from CodeRabbit's second review of PR #1297.

2026-12-21: scope items 6 and 7, out-of-scope item 4, the four conditions under Decisions and constraints, and five acceptance criteria added, from the maintainer's approval of the two-layer finding report.

2026-12-21: scope item 8, out-of-scope item 5, the split rules under Decisions and constraints, and one acceptance criterion added, and AC4, AC5, and AC13 extended, from the maintainer's approval of the scope split. #1351 renders and delivers the report.

2026-12-21: one acceptance criterion added, the plan-review guide link that PR #1343 left to this branch, from the maintainer's decision on #1181 that each receiving issue records its integration obligation. It falls under scope item 1, the commands that call the finding guidance.
