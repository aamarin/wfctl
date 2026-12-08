# Evaluation scan for #1055

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It tests whether the artifacts wfctl already keeps are enough to judge and improve the engineering method, using plan review as the pilot. It reproduces the plan-review counts in #1053, works two cases (#622's repeated findings and the review comment on #1051), and proposes a retrospective rubric, two matrices, and a periodic review process. The 15 coverage rows below split the six deliverables and six research items in #1055 into the questions they ask, which were written before this branch existed.

Nothing here changes a skill, an artifact, or who approves what. Every change named below is a proposal for the maintainer to accept, change, or reject, and each one names the issue that owns it. Whether any proposal improves outcomes is unknown until it runs. #1062 carries the prospective pilot, and #1038 owns the measurement.

## Session 2026-12-08

- Verdict: inconclusive
- Scope: the 53 plan-review scan files and 50 plan-review reports on `specs-trunk` at `97d91f67b4d90c0caa7773bb8a61858cbdba4db5`, holding 185 review runs. The #871 defect catalog at `d4fa45ae6f308d8b55e728bec8861c02aabe06a9`. The `/plan-review` command and skill history on `main`. The state directory's event logs and code-review run records for this repository. PR #1051's review comment of 2026-12-08T05:54Z and its revised evaluation at `44dd570`, the maintainer's comments on #1039 and #1040, and the methodology review posted on PR #1060 at 2026-12-08T14:48Z. The install manifest, the `/plan-review` command, and code review's run records, read for method identity. One external source read, and one that couldn't be read.
- Ran against: every plan-review run dated on or before 2026-12-07, which is #1053's window.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file.

The verdict is `inconclusive` because the method is proposed and not yet validated, the #1051 routing can be shown only as far as it has happened, and the maintainer hasn't accepted anything. The reproduction checks every #1053 figure, and all but two match. The script beside this scan reruns most of them, and finding 1 lists the few that differ or stay manual.

**Current artifacts can answer what plan review found and when, but not who started a run or why, which version of the method ran it, or what it cost.** #1053's counts from the scan files reproduce once one unstated parsing choice is made, apart from two small differences finding 1 explains, and that choice leaves out the findings of 2 features. Its main conclusion holds either way: about two thirds of the BLOCKER and MAJOR findings come in the first run. The history also shows something #1053 didn't report. 162 of the 185 runs were `satisfied`, and 109 runs came directly after a `satisfied` run. 99 of those reviewed an edited plan, and an edit to `plan.md` makes the earlier review stale, so the review's own rules call for them. 7 more reviewed the same plan after another input such as the spec changed. The command allows a person to ask for that re-review but doesn't require it. The other 3 are too old to record which inputs they read. No record says who started any of them or why. The smallest useful additions are two lines per run: which version of the method ran, and why the run was due and who started it. Finding 9 adds two more, and none of the four needs a new step, file, or store.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Reproduce #1053's plan-review counts from the frozen artifacts | Resolved (finding 1): every figure matches except the reviewer count and the date range, whose differences finding 1 explains, and finding 1 names the figures checked by hand |
| B | Which retrospective questions current artifacts can answer, which they can't, and why | Resolved (finding 2) |
| C | #622's repeated command-matching findings as an approach-level problem rather than isolated fixes | Resolved (finding 3) |
| D | A reusable retrospective and methodology-evaluation rubric | Resolved as a proposal (finding 4) |
| E | Worked examples: a productive iteration, a recurring approach-level failure, an unnecessary escalation, and a change costing more than it returns | Partly resolved (finding 5): the first three are worked, with the escalation recorded as uncertain. The fourth, a disposition on every MINOR, became a hypothesis to test, since its value is unknown |
| F | A lifecycle feedback and artifact-ownership matrix over the current stages and sub-steps | Resolved (finding 6): the matrix describes the current mechanism, and its three gaps are proposals |
| G | Routing from PR #1051's review comment to its revised evaluation, accepted decisions, and remaining issues | Partly resolved: finding 7 records the routing observed at `44dd570`. #1041 records no decision yet, so no item is accepted, and the validation stays open under #1038 and #1037 |
| H | A routing example that starts before a PR exists | Resolved (finding 8) |
| I | An artifact-to-analysis matrix and the minimum additions | Resolved as a proposal (finding 9) |
| J | A collection, checkpoint, and periodic review process with an effort budget, coordinated with #1042 and #932 | Resolved as a proposal (finding 10) |
| K | The process demonstrated on plan review | Resolved: this branch is its first cycle (finding 10) |
| L | An independent challenge of each proposal against the project's objectives and constraints | Resolved: a methodology review on PR #1060, written outside the sessions that wrote this scan, challenged the proposals, and finding 11 records the result. It was posted from the maintainer's account, so the artifacts don't show who wrote it, and it accepted nothing |
| M | External practices read at a pinned revision, with what we adopt, adapt, or reject | Resolved: one source read, and Basili, Caldiera, and Rombach's Goal Question Metric paper couldn't be read here, so nothing depends on it (finding 12) |
| N | Concrete gaps for the Spec Kit decision under #421 and #774 | Resolved: none found (finding 13) |
| O | Maintainer acceptance before any shared skill, artifact, or policy changes | Outstanding: the Decisions section lists what waits on the maintainer, and nothing shared changed on this branch |

### Findings

#### 1. #1053's counts reproduce, apart from two small differences, with one parsing choice it didn't state

Each plan-review scan file sits at `<feature>/scans/plan-review.md`, one folder below the branch's root, and holds one `## Review <timestamp>` section per run, and each section lists its findings as lines like `- **PR-004, MAJOR, open.**`. #1053 counted a finding once, in the run where its ID first appears as `open`. That definition leaves two things open: how to read a line that names several IDs, and how to read a run written in an older format. The reading that reproduces #1053's finding counts takes one ID per line, allows a suffix after the status such as `open, new` or `open (new)`, and skips grouped lines:

```
^- \*\*(PR-\d+), (BLOCKER|MAJOR|MINOR), (open|fixed)\b[^*]*\*\*
```

At `specs-trunk` commit `97d91f67b4d90c0caa7773bb8a61858cbdba4db5`, with runs dated on or before 2026-12-07:

| Claim in #1053 | #1053 | Reproduced |
| --- | --- | --- |
| Features with a plan-review scan | 53 | 53 |
| Review runs | 185 | 185 |
| Median runs per feature, and features with 4 or more | 3 and 21 | 3 and 21 |
| Longest review | #622, 12 runs | #622, 12 runs |
| Distinct findings: BLOCKER, MAJOR, MINOR | 934: 25, 219, 690 | 934: 25, 219, 690 |
| BLOCKER and MAJOR found in run 1 | 162 of 244 | 162 of 244 |
| New BLOCKER and MAJOR in runs 1, 2, 3, and 4 or later | 12 and 150, 6 and 30, 2 and 11, 5 and 28 | same |
| Runs with no new BLOCKER or MAJOR, by the same run index | 6, 26, 23, 36 | same |
| Later material findings in #622, #544, and #432 | 33 | 33 (16, 9, 8) |
| Reports that record their reviewers, and those saying the context was separate | 49 and 18 | 50 and 18 |
| Escaped defects in #871 naming an origin, with a spec folder, and with a plan review | 21, 10, 3 | 21, 10, 3 |
| Date range | 2026-10-23 to 2026-12-07 | 2026-09-27 to 2026-12-06 |

Three differences matter for anyone reusing these numbers:

1. **Two features' findings are left out.** #501's four runs use an older format with no status (`- **PR-001, MAJOR.**`), so its runs count but its 23 findings don't: 7 MAJOR, and 16 MINOR, some of them named only in prose lines such as "PR-013 to PR-016 were new MINOR findings". #878 opens new findings in grouped lines such as `PR-018 to PR-025, MAJOR, open`, which drops 18 more. Reading both gives 975 distinct findings, 261 of them material, with 167 in run 1. That is 64% rather than 66%, so #1053's conclusion holds. To get those three figures, every finding line that names a severity is split into one finding per ID, ranges and prose mentions included, and each finding counts in the run where its ID first appears.
2. **The date range starts a month earlier.** #501's runs are dated 2026-09-27, and the last run in the window is 2026-12-06.
3. **The reviewer figures describe one run per feature, not 185.** The `Reviewers` line is in each feature's report, `plan-review.md`, which the next run overwrites. So 18 of 50 reports state a separate context for their latest run only, and that statement is the agent's own. The 18 also depends on reading free wording. #759's report says its reviewer ran "in a context that did not write the revision", and a narrower pattern misses it. I counted 50 reports where #1053 counted 49. Three features with a scan have no report (#501, #532, and #650), which explains 53 versus 50, and each of the 50 has one `Reviewers` line, so I couldn't find which report #1053 left out. That difference stays unresolved.

The general lesson is that a count from these files depends on a parser, and a retrospective has to publish its parsing rule and the commit it read, or nobody can check it.

**Reproducing these counts.** The extraction script from this pilot's first session was lost in a session restart, so it was rebuilt and committed beside this scan as `1055-extraction.py`. It uses only the Python standard library, reads git objects without a checkout, and states its inclusion, deduplication, and run-sequence rules and its expected output in its docstring. Run it with `python3 docs/architecture/scans/1055-extraction.py --commit 97d91f67b4d90c0caa7773bb8a61858cbdba4db5 --until 2026-12-07`, after `git fetch origin specs-trunk` if the commit is missing.

1. **Rerun and matching.** Every figure in the table above except the #871 row, the reviewer row, and the date range, plus the expanded 975, 261, and 167, the 109 runs after a `satisfied` run with their 99, 7, and 3 split, the 10 runs after an `unsatisfied` one, and the open MINOR figures in finding 2.
2. **Rerun and not matching.** The reviewer row and the date range, which the table explains. And the open MAJOR count at the end: the script prints 29 on the strict reading and 33 on the expanded one, where the first session's lost script gave about 31. The expanded reading adds the grouped and older-format lines, which accounts for the spread, and the first session's 31 can't be traced since its script was lost. Finding 2 gives a range.
3. **Still manual.** The #871 escaped-defect figures, which come from reading the catalog. The claim that the 7 re-reviews read the same plan with another input changed, which was checked by comparing each pair's `Reviewed` lines by hand, and the claim in finding 10 that all 185 runs have a `Verdict` line. The #622 family table in finding 3, which needed a judgment on each finding. The sign-off reasons in finding 5.

The script is a research aid for the next cycle, not a production tool. Collecting and retaining this data going forward is #1062's and #1042's work.

#### 2. What current artifacts can and can't answer

| Question | Answerable today | Where from, or why not |
| --- | --- | --- |
| How many runs a review took, and what each found by severity and round | Yes | The scan file's run sections, with the format drift in finding 1 |
| Which findings were fixed and which were left open | Yes, once the reading is stated | Each feature's last run lists its findings, singly or in grouped lines such as `PR-001 to PR-017, fixed`. Read that way, 29 to 33 MAJOR and 244 to 247 MINOR were still open at the end, depending on whether #501's and #878's older lines count, and 49 of 53 features ended with at least one open MINOR (median 5 per feature). The figure depends on which lines a parser reads, which is finding 1's lesson again |
| What a person decided at a sign-off, and why | Yes | Each `## Sign-off` section carries the plan hash and a reason. There are 5, in 4 features |
| Whether a later finding repeats an earlier family | Only by reading | No finding records a family. Finding 3 classified #622 by hand |
| Whether the reviewer had a separate context | Partly, and only as the agent's own statement | The report's `Reviewers` line covers the latest run only |
| Which version of the skill and command ran a review | No | The `Reviewed` line hashes every input but not the method. The skill or command changed on 2026-09-28, 10-06, 11-11, 12-01, 12-02, and 12-04, so the version can only be guessed from the date and the install |
| Why a run happened, and who started it | Partly | By the command's rules, a `satisfied` run marks the pass done, and only an edit to `plan.md` afterward makes it stale and calls for another run. A person can ask for a re-review of a done pass, most often after `spec.md` changed. Each run's `Reviewed` line records the hash of every input it read. Of the 109 runs that came directly after a `satisfied` run, 99 read a changed plan, which the rules call for, 7 read the same plan with another input changed, which the command treats as a requested re-review, and 3 predate the hashes. The hashes show which input changed, but nothing records who started the run or why. Another 10 runs came after the feature's first `satisfied` verdict but directly after an `unsatisfied` run, which the review's own rules can explain |
| What a run cost in time or tokens | No | Plan review records neither, beyond one timestamp per run. Code review records start and end times in `run.json` and as `review-start` and `review-complete` events in `events.jsonl`. The same log's `start` and `next` events give coarse timing per pipeline step, not per run, and the restart hook records context size only at or above its threshold, and only when it decides to restart, hold, or skip, not when it decides nothing is needed |
| Whether an open finding later became an escaped defect | No | The #871 catalog links a defect to the issue that introduced it, not to a review finding |
| How much of a person's attention the review took | No | Nothing records it |

The first four rows are enough to describe what the method produced. The rest are what a comparison between two versions of the method needs, and finding 9 proposes the smallest additions that cover them.

#### 3. #622 found the right problem in run 1 and kept patching instances until a person changed the question

#622's plan adds a check that refuses to open or merge a PR by matching the command's text. Its 12 runs produced 22 BLOCKER and MAJOR findings, and 16 of them belong to one family: a command form that the text match doesn't recognize, or reads wrongly. This is the family the #871 catalog calls P1.

| Run | Time (UTC) | New material findings | In the family |
| --- | --- | --- | --- |
| 1 | 10-23 10:19 | 6 | 3 (PR-003, PR-004, PR-005) |
| 2 | 10-23 15:26 | 4 | 3 (PR-017, PR-018, PR-019) |
| 3 - 4 | 10-23 16:18 - 18:33 | 1 | 0 |
| 5 | 10-23 20:54 | 2 | 1 (PR-033) |
| 6 - 8 | 10-23 22:17 - 23:14 | 3 | 3 (PR-041, PR-046, PR-049) |
| 9 | 10-24 04:46 | 2 | 2 (PR-051, PR-052) |
| 10 | 10-24 05:48 | 4 | 4 (PR-054 to PR-057) |
| 11 - 12 | 10-24 12:41 - 12:47 | 0 | 0 |

Run 11 states the reason the family stopped: it was scored under a maintainer decision of 2026-10-24 that the check stops adding rules, that a form already listed as a known limit isn't a finding, and that a new one is at most MINOR. The four run-10 MAJOR findings were then marked fixed by recording them as known limits. #622 shipped with those limits, and #900 now proposes routing PRs through wfctl rather than matching more text.

Recorded with the rubric in finding 4, the case has 16 family findings and one escalation, and each counts once:

1. **The family findings' causes.** Every family finding was a real gap in the plan, and none was rejected, so each one's cause includes a defect in the work. At least one also has a revision as a linked cause. Run 9 found PR-052, and the revision after it limited pattern 8 to a fixed list of commands. Run 10 records PR-052 fixed and reports PR-055, a way past the guard through one of the commands on that list, so the fix created the next instance. The other family findings are recorded with a defect in the work as their only cause, since the scan files don't show a revision behind them.
2. **The family findings' responses.** Each revision patched the instances reported so far, and the verdict was `satisfied` from run 2 onward, since no BLOCKER was open. The four run-10 MAJOR findings were closed by recording them as known limits.
3. **The escalation's cause.** The family kept recurring, and nothing in the review let it say "this approach can't converge". That gap in the method is a cause of the escalation, not 16 more failures.
4. **The escalation's response.** It was needed and came late. Runs 1 to 10 took about 19.5 hours, and the decision that ended the family is first recorded in run 11, about 26 hours after run 1.

The one success is PR-001, the only BLOCKER. A defect in the work caused it, run 2 fixed it, and it stayed fixed, which is legitimate iteration.

This supports #1053's finding 10, which proposes marking a repeated family `needs decision` instead of revising again. Under that rule, run 2's PR-019, one more unrecognized form of the same command, would have asked the question the maintainer answered after run 10.

#### 4. A retrospective rubric

We propose this rubric for any retrospective on the method, whether of one feature or of a whole step's history. Each part exists because this evaluation or #1053 needed it.

1. **State the question and the objective it serves.** For example, "Does plan review find material defects early enough to be worth its rounds?" serves the goal of catching defects before code. A retrospective with no question tends to count whatever is easy to count.
2. **Freeze the sources.** Name the commit of every branch read, the date window, and the parsing rule, as finding 1 does. Keep the extraction script somewhere durable so a reviewer can rerun it, with the output it should print. This pilot first kept its scripts in a session scratch folder, and a session restart deleted them. They were rebuilt as `1055-extraction.py`, committed beside this scan, and finding 1 says which figures it reproduces.
3. **Reconstruct the sequence.** Lay out runs, revisions, sign-offs, and decisions in time order before judging any of them, as finding 3's table does.
4. **Record the cause and the response separately, and count each unit once.** There are two kinds of unit. A finding is counted by feature and ID, in the run where it first opens. An event is a run, a sign-off, or an escalation. Each unit gets two attributes:
   1. Its cause, meaning what produced it. A finding comes from a defect in the work as first written, a defect a revision introduced, or both. An event comes from the rule, edit, or request that made it happen. A gap in the method is also a cause, when the method had no way to reach the right outcome, and it usually attaches to an event, such as a late escalation, rather than to every finding.
   2. Its response, meaning what happened next: a fix in the work, a finding left open or recorded as a known limit, another run, or an escalation to a person.

   A unit can carry more than one cause when the evidence supports each one, and it still counts once. So a finding that a revision introduced and that also shows a gap in the method is one finding with two causes, not two failures. Each further run and each escalation also gets a judgment. A further run is legitimate when it found something the earlier text couldn't have contained. An escalation is needed when the decision belonged to a person, unnecessary when existing policy already answered it, and uncertain when the artifacts can't tell. Count the successes as well as the failures.
5. **Keep four kinds of statement apart.** An observed fact cites the artifact. An interpretation says "in my judgment". A counterfactual says what would have happened under another method, and it's never stated as a result. A proposal names its owner.
6. **Name the missing evidence.** Each question the artifacts couldn't answer goes in a table like finding 2's, with the reason.
7. **Propose the smallest change.** Give its cost in runs, context, and a person's time, how to undo it, and what observation would show it worked.
8. **Challenge the proposal** against the criteria in finding 11, by someone other than its author where possible.
9. **Route the result** to the owner in finding 6, and stop there. The maintainer accepts before a shared skill, artifact, or policy changes.

The classification describes mechanisms, not agents or people. This follows the Google SRE book's blameless postmortem, which focuses "on identifying the contributing causes of the incident without indicting any individual or team".

#### 5. Worked examples

**A productive iteration, #679.** The plan adds `review` as a pipeline step. Run 1 found 4 MAJOR and 11 MINOR. Run 2 recorded all 15 fixed, in one grouped line, `PR-001 to PR-015, fixed`. Run 3 found a new MAJOR, PR-022, in test fixtures that the revised plan now relied on, and runs 4 and 5 closed every finding, ending with nothing open. Under the rubric, the 15 findings from run 1 came from defects in the work, and run 2 fixed them. Run 3's PR-022 came from a revision, and run 4 fixed it. The run that found PR-022 was legitimate iteration, since no earlier run could have found it, and nothing was escalated. The new MINOR findings from runs 2 to 4 are left unclassified, since this case is about the material findings. Each round earned its place, and no change is suggested.

**A recurring approach-level failure, #622.** Finding 3 covers it. Its 16 family findings count once each, and the gap in the method attaches to the one late escalation. #1053's finding 10 already proposes a way to escalate a family.

**A candidate unnecessary escalation, #740.** #740's plan took a sign-off after each of its fourth and fifth reviews, two hours apart. The second sign-off is the unit, because it's the one that followed only MINOR findings. The first followed MAJOR findings, PR-020 and PR-025, so a person's look at their fixes was worth its cost. Its cause is the rule that any edit to `plan.md` makes the last review stale (`plan-edit-requires-new-review`), and the only ways forward are another full review or a person's sign-off. Its response was an escalation, and the sign-off's reason reads "Wording-only edits applying fifth plan review findings PR-028 and PR-029; no change to scope, design, or tasks' structure."

The artifacts can't confirm the edit was wording-only. That description is the agent's own, and no review read the changed lines. PR-029 asked for a missing case in one of the plan's rules, which is a change to a rule rather than to its wording. So the rubric records this escalation as uncertain, not unnecessary. If an agent could declare its own edit "wording only", it would be grading its own work, and the sign-off costs the person one line. So we don't propose letting the agent decide. A re-review that reads the changed lines and what they affect might be enough, and whether it is enough is the maintainer's decision (see Decisions). Since the history has only 5 sign-offs, the cost is small either way.

**A change whose value is unknown: a disposition on every MINOR.** #1053's findings 7 and 10 proposed a disposition for every finding, including MINOR. In the history, about 244 MINOR findings were left open, across 49 features, with a median of 5 per feature, read as finding 2 states. That isn't 244 decisions, though, since #1053's evaluation, as merged at [`b9379c5`](https://github.com/aamarin/wfctl/blob/b9379c5b047731e2727b46d1e672892020798263/docs/architecture/scans/1040-evaluation.md), lets one disposition cover a group of related MINOR findings. A disposition stops an open MINOR from vanishing silently. Whether that ever mattered is unknown, because the #871 catalog links a defect to the issue that introduced it, not to a review finding. So the value is unknown, not absent, and the cost depends on how the findings are grouped.

We recommend testing this on a small sample before deciding it. The sample compares three ways of handling open MINOR findings:

1. A count of the MINOR findings left open, with no disposition.
2. A grouped disposition, as #1053 now allows.
3. A follow-up recorded only for a MINOR finding the reviewer judges consequential.

For each one, it measures the author's time and whether any later defect in the #871 catalog traces back to an open MINOR. None of the three changes an existing obligation. BLOCKER and MAJOR findings keep their dispositions, and a security MINOR still goes to a person rather than into a group, as #1053's proposed rule 3 says. #1038 owns the comparison and #1039 owns the method, and no new field is needed before the sample runs.

#### 6. Lifecycle feedback and artifact ownership

Each stage already has a source of truth. What varies is whether the feedback about it reaches a place that's kept, and whether the next agent can find it.

The matrix comes in two parts, one row per stage or sub-step, and every cell describes the current mechanism as the code and skills on `main` implement it. It's a common model for a retrospective to read, not a new artifact or a filing step.

The first part says what each stage is for, who works on it, and what it leaves behind. The retrospective questions come from #1055.

| Stage | Purpose, and the retrospective question | Producer, and reviewer | Evidence |
| --- | --- | --- | --- |
| Issue intake | Start work only for an open issue that states the problem. Did discovery prevent rework, or add scope? | The issue's author. Nobody reviews it, and `wfctl start` refuses a closed or missing issue | The issue, its comments, and the worktree handoff |
| No-spec route | Skip the spec when a change alters no behavior, makes no costly decision, and moves no ownership. Was the "no" right? | The agent, with `wfctl spec none` and the `design-passes` skill. Nothing checks the claim, and the PR reviewer reads the reason | `exceptions/spec.md` in the spec folder, and the PR body's "Needs a spec?" section |
| Brainstorm, architecture, and design | Decide boundaries and structure before the spec. Were consequential choices challenged early, and did they hold? | The agent, through `design-levels` and the record skills. A record starts as `proposed` | Records under `docs/architecture/`, `exceptions/boundary.md`, and `design.md` |
| Specify and clarify | State the requirements and settle what's ambiguous. Which missing requirements caused later changes? | The agent. Clarify asks up to five questions. When no answer arrives, it takes its own recommendation, grounded in the repository, and withdraws a question the repository can't settle | `spec.md` with its `Clarifications` section, and `scans/clarify.md` |
| Plan and plan review | Plan the build and have it critiqued before tasks. Which techniques found material gaps, and where did rounds repeat? | The agent writes `plan.md`. A fresh-context reviewer runs `/plan-review`, with no panel | `plan-review.md`, replaced each run, `scans/plan-review.md`, with one section per run, and any `Sign-off` section |
| Plan walkthrough, where the repository declares it | Help the developer understand the plan. Which questions helped, and which interventions were avoidable? | The agent asks and the developer answers. It doesn't run under auto-approve | Private answers in the state folder, and a three-line marker in the spec folder |
| Test planning and the testing assessment | Plan the tests before code, and judge whether they're adequate. Did the tests address the actual risks? | The agent writes `test-plan.md`. On the spec route, `/plan-review`'s reviewer writes its `Assessment` section. On the no-spec route the assessment stays pending (#878) | `test-plan.md`, with its `Inputs`, `Escalations`, `Assessment`, and `Implementation` sections |
| Tasks, analyze, and decompose | Turn the plan into tasks and PR-sized issues, and check that they agree. Did these checks reduce ambiguity? | The agent. An attended run stops after a clean plan review, so a person sees the plan before it becomes tasks | `tasks.md`, `scans/analyze.md`, `delivery.md`, and the filed issues |
| Implement and the refactoring pass | Build and verify, then clean up the diff without changing behavior. Which defects did implementation or revision introduce? | The agent. `wfctl verify` checks the definition of done, and the refactoring pass leaves no record of its own | Commits, `checklists/implement-complete.md`, the test plan's `Implementation` section, and `verify.json` |
| Change walkthrough, where the repository declares it | Help the developer understand the code against the plan. Same question as the plan walkthrough | Same as the plan walkthrough | Private answers in the state folder, and a marker naming the commit |
| Code and security review, and full verify | Review every commit before the PR. Which reviews add value, and which defect families recur? | Fresh-context reviewers in each group. wfctl decides whether a run is complete, and the coordinating agent verifies each finding | Reports and `run.json` in the state folder, review notes in git, and `verify.json` |
| Pre-open, PR, and integration | Check the final branch and merge it. Which problems escaped earlier stages? | `wfctl pre-open`, CI, and external reviewers. The maintainer merges | `pre-open.json`, the PR body, the CI checks, and the merge |
| Completion and retrospective | Learn from the retained evidence. Did a change to the method improve outcomes at a proportionate cost? | An evaluation branch like this one, challenged by a second review and the maintainer | An evaluation scan under `docs/architecture/scans/` |

The second part says where feedback on each stage goes. "Kept" means the outcome survives worktree removal and is stored beyond one machine: the repository, `specs-trunk`, the tracker, and review notes pushed to `origin`. The state folder survives worktree removal (`622-review-records-in-state-dir.md`) but stays on one machine unless the user syncs it, which #1042 and #932 cover. A spec-folder file is kept once `wfctl store specs` pushes it.

| Stage | Reconsidered when | Where a fix, a decision, or outstanding work goes | Who authorizes | How the next agent finds it | Kept |
| --- | --- | --- | --- | --- | --- |
| Issue intake | The issue body changes, which changes the test plan's `Inputs`. A comment doesn't | A decision in a comment reaches the work once it's written into the issue body or the spec | The maintainer sets scope and closes issues | `wfctl status`'s issue lines, and `wfctl issue view` | Yes, in the tracker |
| No-spec route | A design, spec, plan, or tasks file appears, and `wfctl status` warns | A later "yes" deletes the exception and starts brainstorm. A structural choice still gets a design record | Nobody. The agent declares it, and the PR reviewer reads the reason | `wfctl status`'s "no spec" rows, and the PR body | The PR body's reason, yes. The exception file once stored |
| Brainstorm, architecture, and design | The branch changes a record. Nothing is time-based | Decisions into records. A "no boundary" answer into `exceptions/boundary.md` and the PR body. Open choices into `design.md` | The maintainer accepts a record, or under auto-approve the agent accepts a record its own branch adds, within the limits of `agent-accepts-own-records` | `wfctl arch context` | Records yes, `design.md` once stored |
| Specify and clarify | An open clarification marker or a missing scan holds the step. A later spec edit doesn't reopen clarify | Answers into `spec.md`, and unresolved items as `Outstanding` coverage rows | The maintainer, for a question that changes scope | The spec folder, and `wfctl status` | Once stored |
| Plan and plan review | Only an edit to `plan.md` makes the review stale. Another changed input matters only while BLOCKERs are open, or when a person asks for a re-review | A BLOCKER is fixed in `plan.md`, or in the spec or record it comes from. MAJOR and MINOR findings stay in the report and the scan | The maintainer, past a BLOCKER or the round cap | The annotation in `wfctl status`, and the scan file | The scan once stored. The report keeps only the latest run |
| Plan walkthrough | The marker records the plan's hash, but nothing compares it, so an edited plan still reads as walked through | Learning stays with the developer, and a technical finding goes to its owner | Nobody, since it's learning rather than approval | The marker only | Answers no, by design. The marker once stored |
| Test planning and the testing assessment | Each later step recomputes the `Inputs` hashes and refines the plan on a mismatch, as a skill rule with no code check. Nothing marks the `Assessment` stale when the plan is refined afterward (#912) | A gap no source answers goes to `Escalations`, and a late test case into the PR body | A person accepts a risk. An exemption needs an accepted testing policy, and the maintainer confirms it at the PR | The spec folder. `wfctl status` doesn't show it | Once stored |
| Tasks, analyze, and decompose | Re-running tasks reopens work, and a task added after the completion record reopens implement | Analyze applies an in-scope fix and files every other finding as an issue. Decompose files the sub-feature issues | The maintainer, for the issue split. The host allows or refuses each issue it creates | The spec folder and the tracker | Issues yes, files once stored |
| Implement and the refactoring pass | The definition of done fails, or a task is added after the completion record | Late test cases into `Escalations` and the PR body, and durable design changes into records | The definition of done | `wfctl status` and the git history | Commits yes, `verify.json` no |
| Change walkthrough | The marker names a commit, and nothing compares it with later commits | Same as the plan walkthrough | Nobody | The marker only | Answers no, by design. The marker once stored |
| Code and security review, and full verify | A commit that a group's last complete run doesn't cover. Full verify goes stale once `HEAD` moves | A verified finding is fixed, or rejected with a reason. At the round cap under auto-approve, an accepted finding left unfixed becomes an issue, but a blocker or security finding is fixed or goes to a person | The maintainer, or under auto-approve the agent at the round cap, within its limits | Review notes, `wfctl review`, and the GitHub `review` check | Notes yes. Reports, `run.json`, the two review events, and `verify.json` no |
| Pre-open, PR, and integration | `HEAD` moves, or the tree has uncommitted changes | A fix is committed. Anything that needs a person goes to the user, or into the PR body under auto-approve | The maintainer merges, and approves import-rule changes | The PR | Yes |
| Completion and retrospective | The next periodic cycle | Proposals to their owning issues, and accepted changes into the owning skill or record | The maintainer | `docs/architecture/scans/` and the owning issues | Yes |

Three gaps stand out:

1. **Plan review overwrites its report each run.** The scan file keeps every run's findings, but the report's reviewer line, its inputs table, and its scope notes survive only for the latest run.
2. **Code review's records stay on one machine.** `run.json` and the `review-start` and `review-complete` events in `events.jsonl` hold the only per-run start and end times any review step records. Both live in the state directory, which survives worktree removal but isn't stored anywhere else. #1042 should keep both, with two privacy checks first:

   1. For each reviewer that runs on another model, `run.json` copies the configured command word for word, and a command can carry a token or a private path, so retention has to check or strip that field and the `reason` an unavailable reviewer gets, which names the command's program when it isn't found on `PATH`.
   2. `events.jsonl` is a shared log that also holds free-text lines, such as sign-off and relay reasons, so retention keeps only the two review events rather than the whole file.
3. **Feedback that comes before a PR has no fixed home.** Finding 8 shows it working anyway, through issue comments that an evaluation cites. The citation should use the comment's link, not "the maintainer's comments", and how an issue carries a maintainer's direction belongs to #1057's guidance.

These three gaps are the only changes this finding proposes. The matrix shows other limits, but each one is already tracked or is deliberate:

1. Nothing marks the test plan's `Assessment` stale after the plan is refined, which #912 tracks.
2. The no-spec route has no testing assessor before code, which #878 tracks.
3. A walkthrough's marker records what was walked through, but nothing compares it later. The proposed `plan-walkthrough-is-private` record describes this.
4. The refactoring pass leaves no record of its own, since it's a method inside implementation rather than a step.

We don't propose a filing rule per stage. The matrix shows that each stage already has an owner and a place for its outcome, so the change worth making is the gaps a retrospective would trip over, not a new route.

#### 7. Routing the #1051 review comment

The [comment on PR #1051](https://github.com/aamarin/wfctl/pull/1051#issuecomment-7507549035) holds the analysis, posted at 05:54Z on 2026-12-08 against commit `bf9f099`. Four commits revised the #1041 evaluation between 12:47Z and 12:56Z, ending at `44dd570`, and a [reply on the PR](https://github.com/aamarin/wfctl/pull/1051#issuecomment-7517696608) at 12:58Z says every revision and decision is in. The reply was posted from the same account as the comment, so it isn't independent confirmation. The table compares the evaluation at `44dd570` with each item in the comment. A recorded decision means a maintainer decision written somewhere other than the comment itself, and none exists yet.

| Item in the comment | Where it belongs | Observed at `44dd570` | State |
| --- | --- | --- | --- |
| Revisions 1 - 3: separate assessment from teaching, keep accepted decisions challengeable, choose follow-ups by judgment | The #1041 evaluation, as current work | Findings 5 and 6 carry all three | Revised; a proposal, with no recorded decision |
| Revision 4: use the plan-review budget and verify dependencies | The #1041 evaluation, citing #1053 | Finding 7 cites #1040 and #1053 and hands the budget to #1040 | Revised. #1040 closed at 14:19Z with no comment recording the hand-off |
| Revision 5: evaluate candidate walkthrough fields through #1055 | This file, finding 9 | Finding 9 of the #1041 evaluation lists them for #1055 | Routed. Finding 9 here holds them as candidates, and none is accepted |
| Revision 6: state completion at the level the evidence supports | The #1041 evaluation's verdict and coverage rows | The verdict is now `inconclusive` | Revised |
| Decision 1: one authoritative question-moves reference | #1041, as a decision with a link to the comment | Finding 9 proposes a `references/question-moves.md` file | A proposal, not recorded as decided |
| Decision 2: extend the source map | The #1041 evaluation | A new `references/source-map.md` in the walkthrough skill, and corrected figures in #1037's body | Done for the sources listed |
| Decision 3: obtain the five unread sources | #1041 | Still unread, and the recommendations that depend on them are marked provisional | Outstanding, recorded only in the PR |
| Validation on unseen cases and learning outcomes | #1038 for findings and cost, and #1037 package D for learning | The evaluation's finding 10 and follow-ups route them | Routed in the file. Neither issue has a comment recording it |

The table shows three things about how the routing went:

1. **Current work moved into the work.** Every revision landed in the #1041 evaluation about seven hours after the comment.
2. **Decisions and outstanding work stayed in the PR.** #1041 has no comments, so decision 1's proposal and decision 3's unread sources are recorded only in the PR branch and its reply. The comment is still the only record of the maintainer's direction.
3. **The analysis was copied, not linked.** The revised evaluation restates the comment's reasoning, including its flowchart and its field table, and doesn't link back to the comment.

The routing rule stays as it was. A revision to work in progress goes into that work. A decision that outlives the PR goes into the issue that owns it, with a link to the comment. A measurement goes to the issue that owns the measurement. The comment stays the only copy of the reasoning. On #1051, the first step happened and the other three haven't yet. Recording decision 1 and decision 3 on #1041 is the next step, and only a maintainer decision can turn decision 1 from a proposal into an accepted decision. The validation on unseen cases stays open under #1038 and #1037.

#### 8. Routing that starts before a PR exists

On 2026-12-07, before #1053 existed, the maintainer posted four direction comments on #1040 and two on #1039. They covered challenging a plan against the product problem, review convergence and escalation, external skill adoption, and decision authority. #1053 then wrote its coverage rows from them before reading any source, and its findings 8 and 10 answer two of them directly. The comments stay on the issues, the evaluation consumes them, and the resulting proposals wait in #1039 for acceptance.

This route works without a PR, since the issue is a durable place a later agent reads. Its one weakness is the citation. #1053 cites "the maintainer's comments on #1039 and #1040" with no links, so a reader has to search six comments to match a row to its source.

#### 9. Artifact-to-analysis matrix

Each row is a candidate addition, the question it answers, and what it costs. "Who reports it" separates what an agent states about itself from what a tool records, since only the second can be checked.

| Candidate | Question it answers | Existing source | Missing | Cost to collect | Owner | Who reports it | Privacy | Needed for |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Method identity: the installed instructions, and the references and configuration the run used | Did a change to the method change its results? | The latest install's wfctl version and bundle hash, in `.wf-skills-manifest.json` | Which instructions, references, and review configuration a past run used, and the model version | A few values per run, copied from records that already exist, and `unknown` where none does | #1062 for the pilot, then #1039 | Tool for the install and configuration values; agent for which references it read | None | Machine |
| Run trigger, with two values: why the run was due and who started it (a person or the agent) | Who started each run and why | The input hashes in the `Reviewed` line show an edit | Who started the run and why | One line per run | #1062 for the pilot, then #1039 | Agent; the reason is checkable against the input hashes and the BLOCKER count, and the starter only against the session log | None | Both |
| Reviewer composition and context, per run | Do separate-context reviews find more, and which models reviewed? | Plan review: the report's latest run only. Code review: `run.json` lists each reviewer and its configured model name | Earlier plan-review runs, and the model version in both | One line per run in the scan, not the report | #1062 for the pilot, then #1039, already #1053's technique 2 | Agent for plan review; tool for code review's reviewer list | None | Both |
| Run duration | What does a review round cost in time? | Each run section's heading carries one timestamp, which orders the runs but doesn't give a duration | A start and an end | One timestamp | #1039 | Agent, close to a tool if written by a command | None | Machine |
| Token use | What does a review round cost in context? | The restart hook's context size, only at or above its threshold and only when it decides to restart, hold, or skip | Per-run figures | Unknown, since the host doesn't expose them to the skill | #1038 | Must be a tool | None | Machine |
| Finding family | Is this a new instance of an earlier finding? | The #871 families, applied by hand | A tag per finding | A judgment per finding | #1038 and #1039, using #871's families | Agent interpretation | None | Both |
| Defect-to-finding link | Did an open or fixed finding later escape as a defect? | The catalog's origin issue | The review finding ID | A lookup per catalogued defect | #1038, using #871's catalog | Person or agent, checkable | None | Both |
| Citation by link | Where did this coverage row or decision come from? | Issue and PR comment URLs | The link in the citing artifact | None | Each artifact's author | Checkable | None | Human |
| Walkthrough lens, reasoning move, follow-up attempts, intervention reason (from #1051) | Which questions and follow-ups help a developer? | The question text shows the lens and move | Structured fields | One field per question | #1041 and #1037 | Agent | Private, stays local | Machine, later |

Method identity needs more than hashes of the skill and the command. A change to a rubric file the skill reads, to a repository policy, or to the review configuration changes the method without touching either one. Here's what wfctl records today:

1. **The installed instructions.** `.wf-skills-manifest.json` records the wfctl version, the install time, and one hash over the whole installed skill bundle, covering every skill, command, reference file, and template. It covers only the latest install, since each install replaces the entry, and it leaves out `wfctl.json`, the architecture records, and `AGENTS.md`.
2. **The references a run used.** Plan review hashes the artifacts it reviews in its `Reviewed inputs` rows, which are the plan, the spec, the constitution, the design records, and the test plan. It doesn't hash its own skill, command, `review-rubric.md`, or `report-format.md`. Code review records the commits it reviewed but hashes none of its method inputs, such as the testing-policy records and the `review` key in `wfctl.json` that sets its groups and reviewers.
3. **The reviewers.** Code review's `run.json` lists each reviewer with the model name from the configuration, such as `claude` or `codex`, and whether it was available. Plan review's `Reviewers` line is the agent's own prose. Neither records a model version.

So the pilot's method identity draws on records that already exist rather than adding a new one: the manifest's wfctl version and bundle hash at the time of the run, a hash of the `review` configuration for code review, and the list of reference files the agent says it read. A value no record holds, such as the model version today, is written as `unknown`. Each value is marked as either tool-observed or agent-reported, since only the first can be checked. The run trigger keeps its reason and its starter as two separate values.

The reasons for a plan-review run come from the `/plan-review` command:

1. A first review of a plan with no report.
2. An edit to `plan.md` that made the last review stale, whether a person or a revise run made it. A revise run isn't a review itself, and it leaves the pass stale for the next run.
3. While BLOCKER findings are open, a changed input other than the plan, or a BLOCKER that cites only `test-plan.md`.
4. A person's request to review a `done` pass again.

#1062 already carries this pilot scope, so none of it needs a new manifest or store.

We propose four minimum additions: method identity, run trigger, per-run reviewer composition and context, and citation by link. Each costs at most a line per run and needs no new file. Together they make one analysis possible that isn't possible today. With method identity and run trigger, the question "did the 2026-12-01 command revision change how many runs a plan needs to reach sufficiency, and were the extra runs started by a person or by the agent?" can be compared from the scan files alone. The trigger has to record the starter separately from the reason, since a person's edit and an agent's edit both leave the review stale after an edit. Today it needs a guess about which version was installed in which worktree on which day. That comparison shows an association, not a cause, since features differ in size and other things change between versions. A causal answer needs a comparable baseline or a controlled experiment, which #1038 and #881 own.

We don't propose the rest yet. Token use can't be collected honestly until a tool records it, and an agent's estimate would look like data without being data. The finding family and the defect link are judgments whose value #1038 can test on a sample first, using #871's catalog. The walkthrough fields hold private learning data, and the lens and move are already recoverable from the question text. Methodology version is the one walkthrough field worth sharing with plan review, and it's the same field as method identity.

#### 10. A collection and periodic review process

Collection uses the checkpoints the pipeline already has: each review step writes its scan file, `wfctl store specs` saves the spec folder to `specs-trunk`, and the merge closes the change. This process adds no step and no store.

The periodic review runs as an evaluation branch, like this one:

1. **When.** After every 20 merged features with a spec folder, or monthly, whichever comes first. #1053's window held 53 features over about 10 weeks. Any stakeholder can also ask for one, as the SRE book allows for postmortems.
2. **What it reads.** `specs-trunk` frozen at one commit, the last cycle's extraction script (`1055-extraction.py` for the first cycle), and the #871 catalog. Once the cycle extends to code review, it also reads the `reviews/<group>/runs/*/run.json` files and the `review-start` and `review-complete` events in `events.jsonl` in the state directory of the machine that ran the reviews, since `wfctl store specs` doesn't save them. Those files are local, so the cycle can read only what #1042's and #932's retention decisions keep, and it reads them for timing only.
3. **Budget.** One session, about the size of this one. That means the counts from a script, no more than three case studies, and one evaluation scan. The cases are picked by rule rather than by interest: the feature with the most late material findings, one feature that converged cleanly, and one picked at random.
4. **Output.** An evaluation scan with the rubric's parts, proposals routed to their owners, and nothing changed until the maintainer accepts.
5. **Cohorts.** Results are compared by method identity once it exists, and by command revision date until then, with that limit stated.

Extraction has to handle what this cycle met. Each feature has its own folder, so concurrent worktrees don't collide. A finding is counted by feature and ID, so carried findings aren't counted twice. All 185 runs here had a `Verdict` line, so no run was interrupted, but a later cycle should count runs without one separately rather than drop them. Format drift needs a stated reading, as finding 1 shows.

Retention is #1042's and #932's to decide, and this process needs two things from them. Code review's `run.json` files and its `review-start` and `review-complete` events should survive cleanup, since they hold the only per-run start and end times, with the two privacy checks in gap 2 of finding 6 done first. The walkthrough answers should stay local, and a retrospective that needs them asks the developer for counts, never for the answers.

This branch is the first cycle, run on plan review. It froze `specs-trunk` at `97d91f67`, reproduced the counts, studied #622 and #679, and routed its proposals. I can't report its token use, since the session doesn't expose it to me, which is the gap finding 9 describes. The next cycle should extend to code review, which already records timing, before any other stage.

#### 11. Challenging the proposals

The criteria come from #1055: the business objectives, current milestones, non-goals, justified complexity, reversibility, delegated authority, proportional rigor, maintainability, and cost. The same agent that wrote the proposals wrote the first version of this challenge, so it wasn't independent. A [methodology review on PR #1060](https://github.com/aamarin/wfctl/pull/1060#issuecomment-7520649761) then challenged the proposals, and the table includes its result. It was written outside the sessions that wrote this scan and posted from the maintainer's account, so the artifacts don't show who wrote it. That review is a challenge and doesn't accept anything. Every recommendation below stays a proposal until the maintainer decides, as the Decisions section lists.

| Proposal | Serves | Cost | Reversible | Authority | Recommendation |
| --- | --- | --- | --- | --- | --- |
| Method identity per run | Comparing method versions, which #1038 needs | A few values per run, copied from existing records | Yes, delete the line | An optional pilot convention first; a shared skill change only after the pilot | Trial in #1062's pilot, then decide under #1039 |
| Run trigger per run | Explaining rounds after `satisfied` | One line | Yes | Same as above | Trial in #1062's pilot, then decide under #1039 |
| Reviewer composition and context per run | Reviewer composition (#1053) | One line | Yes | Same as above | Trial in #1062's pilot; already #1053's technique 2 |
| Citation by link | Recovering context without rereading discussions | None | Yes | Shared guidance | Already in #1057's scope, so nothing to add here |
| A rubric for retrospectives | Comparable, checkable retrospectives | Reading it once per cycle | Yes | Changes a shared skill | Adapt: use it from this scan in #1062's cycles, and move it into the evaluation conventions only after a second cycle uses it |
| Periodic review every 20 features | Lessons from normal work | One session per cycle | Yes | New process for the maintainer to accept | Adapt: trial two cycles with the budget in finding 10, then decide whether to continue |
| A targeted re-review of a wording-only revision | Fewer sign-offs like #740's | One review of the changed lines and what they affect | Yes | Changes the freshness and sign-off rules | Hold for the maintainer. Keep today's rules until an authorized change says what is enough, and never let the author certify its own exemption |
| One ID per finding line in scan files | Reproducible counts | None for writers | Yes | Prospective authoring guidance | Prefer it for new scan entries, as guidance rather than a gate, and keep reading the historical formats as they are |
| A machine-readable scan format | Automated counting | A schema and a reader | Costly once readers exist | Changes a shared artifact contract | Reject for now: the periodic review is the only consumer, and a script serves it |
| Agent-reported token counts | Cost per run | An instruction per run | Yes | Changes a shared skill | Reject: an estimate nobody can check |
| A retrospective on every feature | Lessons per feature | A session per feature | Yes | New required step | Reject: #1055 rules it out, and periodic sampling reaches the same history |
| A disposition on every MINOR | No silent drops | Up to about 244 decisions in this history, fewer when grouped | Yes | Changes a shared skill | Test on a sample under #1038 before deciding (finding 5) |
| A telemetry store | Cost and outcome data | A new system | Costly | New store | Reject: #1055 rules it out |

#### 12. External practice

Google's *Site Reliability Engineering*, chapter 15, "Postmortem Culture: Learning from Failure", by John Lunney and Sue Lueder (O'Reilly, 2017), read at https://sre.google/sre-book/postmortem-culture/ on 2026-12-08. The page has no revision to pin, so the read date stands in for one:

| Practice | Where | What we do with it |
| --- | --- | --- |
| Define the triggers before the event: "It is important to define postmortem criteria before an incident occurs" | "Google's Postmortem Philosophy" | Adopt: finding 10's cadence and case rules are fixed before a cycle reads the data |
| Blameless means finding contributing causes "without indicting any individual or team" | "Google's Postmortem Philosophy" | Adopt: finding 4 classifies mechanisms, not agents or people |
| Senior reviewers check whether data was collected, the root cause is deep enough, and the action plan is appropriate | "Collaborate and Share Knowledge" | Adapt: the rubric's steps 6 to 8, with the maintainer as reviewer |
| "The postmortem process does present an inherent cost … so we are deliberate in choosing when to write one" | "Google's Postmortem Philosophy" | Adopt: the reason for sampling over a retrospective on every feature |
| Share postmortems "to the widest possible audience" | "Collaborate and Share Knowledge" | Reject for private evidence: walkthrough answers and security findings stay local |

Basili, Caldiera, and Rombach, "The Goal Question Metric Approach" (1994), was the source I meant to check for working backward from questions to the data a project keeps. The copy at https://www.cs.umd.edu/~mvz/handouts/gqm.pdf downloaded as a PDF that this environment couldn't extract, so it wasn't read. Finding 9 works backward from questions because #1055 asks for that, and nothing here is attributed to the paper. Kapoor et al. and Gloaguen et al., which #1053 cites on reporting cost beside accuracy, weren't reread for this branch.

#### 13. Nothing here points at Spec Kit

#421 and #774 asked for concrete gaps that might justify owning more of the specification method. None of the proposals here touches a Spec Kit-derived file. Method identity, run trigger, and reviewer context belong to the `plan-review` skill and `/plan-review` command, and scan files belong to `writing-a-scan-file`, all of which wfctl owns. The one Spec Kit item in this area, the plan template's complexity table that no reviewer reads, is #1053's finding 8 and already has a home. So this pilot adds no evidence for or against a fork.

### Decisions for the maintainer

These are the decisions this evaluation can't make. Each one is a proposal until the maintainer records a decision on the owning issue, and none of them changes a shared skill, gate, retention policy, or approval rule on this branch.

1. **The #1062 pilot.** Whether to trial three of finding 9's minimum additions, method identity, run trigger, and reviewer composition, as an optional convention at existing checkpoints, and which active worktrees and new PRs join it. The fourth, citation by link, is already in #1057's scope. The pilot doesn't retrofit completed steps, replace installed skills in a running session, or change approval inputs.
2. **The periodic review cadence.** Whether to trial a review every 20 merged features or monthly for two cycles, with the budget in finding 10, and then decide whether to continue.
3. **Wording-only revisions.** Whether a re-review of the changed lines and what they affect is enough after a wording-only edit to a reviewed plan. Today's freshness and sign-off rules stay until that is decided, and an author never certifies its own exemption.
4. **One finding ID per line.** Whether to prefer it for new scan entries, as authoring guidance and not a gate.
5. **MINOR dispositions.** Whether #1038 runs the small sample in finding 5 before #1039 decides anything about MINOR findings.
6. **Code review's run records.** Whether #1042 and #932 keep `run.json` and the two review events, with the two privacy checks in finding 6.
7. **#1051's decision 1.** Whether the single question-moves reference is accepted, rejected, or changed, recorded on #1041.
8. **The extraction script's location.** Whether `1055-extraction.py` stays committed beside this scan, as finding 1 places it, or moves.

### Coordination

1. **#1062** owns the prospective pilot. It starts from this scan's rubric, the matrix in finding 6, the method identity, run trigger, and reviewer composition in finding 9, and `1055-extraction.py`. It doesn't wait for the rest of this list.
2. **#1057** owns guidance on writing issues and handoffs. Its "Preserve outcomes from lifecycle feedback" section already asks an issue to link the discussion it came from, which covers citing a comment by its link (finding 9) and an issue that carries a maintainer's direction (finding 8). This branch adds nothing to it.
3. **#1039 and #1053** own the plan-review method. Method identity, run trigger, and per-run reviewer context are additions to its proposals, and finding 5 turns its MINOR disposition into a hypothesis to test.
4. **#1038** owns measuring any variant, including whether the additions in finding 9 change what a retrospective concludes, and the MINOR sample in finding 5.
5. **#871's defect catalog**, on `main` since #898, is the source for the proposed link from a defect to a review finding. #871 itself closed on 2026-11-29, so the link goes to the periodic defect analysis that #1038 and #1042 describe, which reuses #871's rules.
6. **#1042 and #932** own retention, including keeping code review's `run.json` files and its `review-start` and `review-complete` events.
7. **#1041 and #1037** own the walkthrough fields and the routing finding 7 describes.
8. **#1043** owns learning from human questions and agent interventions. Finding 3's #622 case is one such intervention, since a person changed the question in run 11 after ten runs of patches.
9. **#881** pairs with #1038 on controlled evaluation, so any experiment on the additions in finding 9 reuses it rather than starting a new benchmark.
10. **#874, #1044, and #873** own domain decisions, product direction, and proportional review. #1055 names them as owners, but no lesson from this pilot routes to them yet.

### Follow-ups

This branch files no new issue. The owning issues in Coordination carry the outstanding work, and #1062 carries the prospective pilot. Each one that this scan gives new work gets a comment linking back to it. Each proposal waits for the maintainer to accept, change, or reject it on its owning issue. Row G closes once #1041 records the decisions in finding 7, and the next periodic review can confirm that by following the links there.
