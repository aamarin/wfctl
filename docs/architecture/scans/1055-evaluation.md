# Evaluation scan for #1055

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It tests whether the artifacts wfctl already keeps are enough to judge and improve the engineering method, using plan review as the pilot. It reproduces the plan-review counts in #1053, works two cases (#622's repeated findings and the review comment on #1051), and proposes a retrospective rubric, two matrices, and a periodic review process. The 15 coverage rows below split the six deliverables and six research items in #1055 into the questions they ask, which were written before this branch existed.

Nothing here changes a skill, an artifact, or who approves what. Every change named below is a proposal for the maintainer to accept, change, or reject, and each one names the issue that owns it. Whether any proposal improves outcomes is unknown until it runs, and #1038 owns that measurement.

## Session 2026-12-08

- Verdict: inconclusive
- Scope: the 53 plan-review scan files and 50 plan-review reports on `specs-trunk` at `97d91f67`, holding 185 review runs. The #871 defect catalog at `d4fa45ae`. The `/plan-review` command and skill history on `main`. The state directory's event logs and code-review run records for this repository. PR #1051's review comment of 2026-12-08T05:54Z, and the maintainer's comments on #1039 and #1040. One external source read, and one that couldn't be read.
- Ran against: every plan-review run dated on or before 2026-12-07, which is #1053's window.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file.

The verdict is `inconclusive` because the method is proposed and not yet validated, the #1051 routing can be shown only as far as it has happened, and the maintainer hasn't accepted anything. The reproduction itself is complete.

**Current artifacts can answer what plan review found and when, but not who started a run or why, which version of the method ran it, or what it cost.** #1053's counts all reproduce from the scan files once one unstated parsing choice is made, and that choice leaves out the findings of 2 features. Its main conclusion holds either way: about two thirds of the BLOCKER and MAJOR findings come in the first run. The history also shows something #1053 didn't report. 162 of the 185 runs were `satisfied`, and 109 runs came directly after a `satisfied` run. 99 of those reviewed an edited plan, and an edit to `plan.md` makes the earlier review stale, so the review's own rules call for them. 7 more reviewed the same plan after another input such as the spec changed. The command allows a person to ask for that re-review but doesn't require it. The other 3 are too old to record which inputs they read. No record says who started any of them or why. The smallest useful additions are two lines per run: which version of the method ran, and why the run was due and who started it. Finding 9 adds two more, and none of the four needs a new step, file, or store.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Reproduce #1053's plan-review counts from the frozen artifacts | Resolved (finding 1) |
| B | Which retrospective questions current artifacts can answer, which they can't, and why | Resolved (finding 2) |
| C | #622's repeated command-matching findings as an approach-level problem rather than isolated fixes | Resolved (finding 3) |
| D | A reusable retrospective and methodology-evaluation rubric | Resolved as a proposal (finding 4) |
| E | Worked examples: a productive iteration, a recurring approach-level failure, an unnecessary escalation, and a change costing more than it returns | Resolved (finding 5) |
| F | A lifecycle feedback and artifact-ownership matrix over the current stages and sub-steps | Resolved as a proposal (finding 6) |
| G | Routing from PR #1051's review comment to its revised evaluation, accepted decisions, and remaining issues | Deferred: the evaluation hasn't been revised and #1041 records no decision yet, so finding 7 shows where each outcome belongs and its state on 2026-12-08 |
| H | A routing example that starts before a PR exists | Resolved (finding 8) |
| I | An artifact-to-analysis matrix and the minimum additions | Resolved as a proposal (finding 9) |
| J | A collection, checkpoint, and periodic review process with an effort budget, coordinated with #1042 and #932 | Resolved as a proposal (finding 10) |
| K | The process demonstrated on plan review | Resolved: this branch is its first cycle (finding 10) |
| L | An independent challenge of each proposal against the project's objectives and constraints | Outstanding: the challenge in finding 11 was written by the same agent that wrote the proposals, so the PR review and the maintainer are the independent challenge |
| M | External practices read at a pinned revision, with what we adopt, adapt, or reject | Resolved: one source read, and Basili, Caldiera, and Rombach's Goal Question Metric paper couldn't be read here, so nothing depends on it (finding 12) |
| N | Concrete gaps for the Spec Kit decision under #421 and #774 | Resolved: none found (finding 13) |
| O | Maintainer acceptance before any shared skill, artifact, or policy changes | Outstanding: the maintainer's decision |

### Findings

#### 1. #1053's counts reproduce, with one parsing choice it didn't state

Each plan-review scan file sits at `<feature>/scans/plan-review.md`, one folder below the branch's root, and holds one `## Review <timestamp>` section per run, and each section lists its findings as lines like `- **PR-004, MAJOR, open.**`. #1053 counted a finding once, in the run where its ID first appears as `open`. That definition leaves two things open: how to read a line that names several IDs, and how to read a run written in an older format. The reading that reproduces every one of #1053's numbers takes one ID per line, allows a suffix after the status such as `open, new` or `open (new)`, and skips grouped lines:

```
^- \*\*(PR-\d+), (BLOCKER|MAJOR|MINOR), (open|fixed)\b[^*]*\*\*
```

At `specs-trunk` commit `97d91f67`, with runs dated on or before 2026-12-07:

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

1. **Two features' findings are left out.** #501's four runs use an older format with no status (`- **PR-001, MAJOR.**`), so its runs count but its 23 findings don't: 7 MAJOR, and 16 MINOR, some of them named only in prose lines such as "PR-013 to PR-016 were new MINOR findings". #878 opens new findings in grouped lines such as `PR-018 to PR-025, MAJOR, open`, which drops 18 more. Reading both gives 975 distinct findings, 261 of them material, with 167 in run 1. That is 64% rather than 66%, so #1053's conclusion holds. To get those three figures, each status-less line, range, and prose mention was split into one finding per ID, using the run it first appears in. The script that did it was lost (see the rubric's step 2), so checking them means reading #501's and #878's scans by hand.
2. **The date range starts a month earlier.** #501's runs are dated 2026-09-27, and the last run in the window is 2026-12-06.
3. **The reviewer figures describe one run per feature, not 185.** The `Reviewers` line is in each feature's report, `plan-review.md`, which the next run overwrites. So 18 of 50 reports state a separate context for their latest run only, and that statement is the agent's own. I counted 50 reports where #1053 counted 49 and couldn't find which one it left out.

The general lesson is that a count from these files depends on a parser, and a retrospective has to publish its parsing rule and the commit it read, or nobody can check it.

#### 2. What current artifacts can and can't answer

| Question | Answerable today | Where from, or why not |
| --- | --- | --- |
| How many runs a review took, and what each found by severity and round | Yes | The scan file's run sections, with the format drift in finding 1 |
| Which findings were fixed and which were left open | Yes, once the reading is stated | Each feature's last run lists its findings, singly or in grouped lines such as `PR-001 to PR-017, fixed`. Read that way, about 31 MAJOR and 244 MINOR were still open at the end, and about 49 of 53 features ended with at least one open MINOR (median 5 per feature). A reviewer's parser of the same reading found 30, 247, and 50, so the figures are approximate. Ignoring the grouped lines gives 19 MAJOR and 190 MINOR, which is finding 1's lesson again |
| What a person decided at a sign-off, and why | Yes | Each `## Sign-off` section carries the plan hash and a reason. There are 5, in 4 features |
| Whether a later finding repeats an earlier family | Only by reading | No finding records a family. Finding 3 classified #622 by hand |
| Whether the reviewer had a separate context | Partly, and only as the agent's own statement | The report's `Reviewers` line covers the latest run only |
| Which version of the skill and command ran a review | No | The `Reviewed` line hashes every input but not the method. The skill or command changed on 2026-09-28, 10-06, 11-11, 12-01, 12-02, and 12-04, so the version can only be guessed from the date and the install |
| Why a run happened, and who started it | Partly | By the command's rules, a `satisfied` run marks the pass done, and only an edit to `plan.md` afterward makes it stale and calls for another run. A person can ask for a re-review of a done pass, most often after `spec.md` changed. Each run's `Reviewed` line records the hash of every input it read. Of the 109 runs that came directly after a `satisfied` run, 99 read a changed plan, which the rules call for, 7 read the same plan with another input changed, which the command treats as a requested re-review, and 3 predate the hashes. The hashes show which input changed, but nothing records who started the run or why. Another 10 runs came after the feature's first `satisfied` verdict but directly after an `unsatisfied` run, which the review's own rules can explain |
| What a run cost in time or tokens | No | Plan review records neither, beyond one timestamp per run. Code review records start and end times in `run.json` and as `review-start` and `review-complete` events in `events.jsonl`. The same log's `start` and `next` events give coarse timing per pipeline step, not per run, and the restart hook records context size each time it makes a restart decision, including holding or skipping one, and records nothing below its threshold |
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

Classified with the rubric in finding 4:

1. **Defects in the work.** Every family finding was a real gap in the plan, and none was rejected.
2. **Defects introduced by revision.** Pattern 8 was added to fix PR-033 in run 6. Run 10's PR-054 reports a command form that pattern 8 misreads, and the MINOR PR-043 reports that it refuses ordinary commands that only mention a PR command, such as a search for one. Each revision widened the pattern, and the runs after it record PR-043 as widened three times. The fix created the next instance.
3. **A defect in the method.** Nothing in the review let it say "this approach can't converge". Each run reported instances, each revision patched them, and the verdict was `satisfied` from run 2 onward, since no BLOCKER was open.
4. **Legitimate iteration.** PR-001, the only BLOCKER, was fixed in run 2 and stayed fixed.
5. **Escalation.** It was needed and came late. Runs 1 to 10 took about 19.5 hours, and the decision that ended the family is first recorded in run 11, about 26 hours after run 1.

This supports #1053's finding 10, which proposes marking a repeated family `needs decision` instead of revising again. Under that rule, run 2's PR-019, one more unrecognized form of the same command, would have asked the question the maintainer answered after run 10.

#### 4. A retrospective rubric

We propose this rubric for any retrospective on the method, whether of one feature or of a whole step's history. Each part exists because this evaluation or #1053 needed it.

1. **State the question and the objective it serves.** For example, "Does plan review find material defects early enough to be worth its rounds?" serves the goal of catching defects before code. A retrospective with no question tends to count whatever is easy to count.
2. **Freeze the sources.** Name the commit of every branch read, the date window, and the parsing rule, as finding 1 does. Keep the extraction script somewhere durable so a reviewer can rerun it. This pilot kept its scripts in a session scratch folder, and a session restart deleted them, so the next cycle rebuilds them from the rule in finding 1.
3. **Reconstruct the sequence.** Lay out runs, revisions, sign-offs, and decisions in time order before judging any of them, as finding 3's table does.
4. **Classify each outcome by its cause.** Use these six classes, and count the successes as well as the failures:
   1. A defect in the work, which the method found.
   2. A defect the revision introduced.
   3. A defect in the method, where the method had no way to reach the right outcome.
   4. Legitimate iteration, where a later run found something the earlier text couldn't have contained.
   5. Legitimate escalation, where a decision belonged to a person.
   6. Unnecessary escalation, where a person was asked something existing policy already answers.
5. **Keep four kinds of statement apart.** An observed fact cites the artifact. An interpretation says "in my judgment". A counterfactual says what would have happened under another method, and it's never stated as a result. A proposal names its owner.
6. **Name the missing evidence.** Each question the artifacts couldn't answer goes in a table like finding 2's, with the reason.
7. **Propose the smallest change.** Give its cost in runs, context, and a person's time, how to undo it, and what observation would show it worked.
8. **Challenge the proposal** against the criteria in finding 11, by someone other than its author where possible.
9. **Route the result** to the owner in finding 6, and stop there. The maintainer accepts before a shared skill, artifact, or policy changes.

The classification describes mechanisms, not agents or people. This follows the Google SRE book's blameless postmortem, which focuses "on identifying the contributing causes of the incident without indicting any individual or team".

#### 5. Worked examples

**A productive iteration, #679.** The plan adds `review` as a pipeline step. Run 1 found 4 MAJOR and 11 MINOR. Run 2 recorded all 15 fixed, in one grouped line, `PR-001 to PR-015, fixed`. Run 3 found a new MAJOR, PR-022, in test fixtures that the revised plan now relied on, and runs 4 and 5 closed every finding, ending with nothing open. Under the rubric, runs 1 and 2 found defects in the work, and run 3 found a defect the revision introduced, which no earlier run could have found. Each round earned its place, and no change is suggested.

**A recurring approach-level failure, #622.** Finding 3 covers it. The method's defect was the lack of a way to escalate a family, and #1053's finding 10 already proposes one.

**An unnecessary escalation, #740.** #740's plan took a sign-off after each of its fourth and fifth reviews, two hours apart. The second reason reads "Wording-only edits applying fifth plan review findings PR-028 and PR-029; no change to scope, design, or tasks' structure." The sign-off was needed because any edit to `plan.md` makes the last review stale (`plan-edit-requires-new-review`), and the only ways forward are another full review or a person's sign-off. In my judgment, a person's attention added nothing here, since the edit applied the review's own suggestion. The counter-argument is strong, though. If an agent could declare its own edit "wording only", it would be grading its own work, and the sign-off costs the person one line. So we don't propose letting the agent decide. The cheaper fix is a re-review that reads only the changed lines, which the re-review path mostly does already. Whether that counts as the review the record asks for is the maintainer's call. Since the history has only 5 sign-offs, this is a small cost either way.

**A change costing more than it returns: a disposition on every MINOR.** #1053's findings 7 and 10 propose a disposition for every finding, including MINOR. In the history, 244 MINOR findings were left open, across 49 features, with a median of 5 per feature, read as finding 2 states. So the proposal would have asked for about 244 decisions. The value is that a left-open MINOR can't vanish silently. However, finding 2 shows we can't tell whether any open MINOR ever became a defect, because the defect catalog doesn't link to review findings. Until it does, the decisions buy a record nobody has a question for. We recommend keeping dispositions for BLOCKER and MAJOR, recording MINOR as a count left open, and revisiting once the #871 link in finding 9 exists. This is a recommendation to #1039, which owns the method.

#### 6. Lifecycle feedback and artifact ownership

Each stage already has a source of truth. What varies is whether the feedback about it reaches a durable place, and whether the next agent can find it. "Durable" here means it survives worktree removal and is kept beyond one machine: the repository, `specs-trunk`, the tracker, and review notes pushed to `origin` are durable. The state directory survives worktree removal (`622-review-records-in-state-dir.md`) but stays on one machine unless the user syncs it, which #1042 and #932 cover.

| Stage | Source of truth | Feedback arrives as | Who authorizes | How the next agent finds it | Durable |
| --- | --- | --- | --- | --- | --- |
| Issue intake and brainstorm | The issue, then `design.md` | Issue comments, brainstorm discussion | Maintainer, for scope | The issue, and `wfctl status`'s issue lines | Yes |
| Architecture and design | Records under `docs/architecture/` and its `design/` folder | Review of the record, sign-off | Maintainer accepts, or the agent under `agent-accepts-own-records` | `wfctl arch context` | Yes |
| Specify and clarify | `spec.md`, `scans/clarify.md` | Clarification answers | Maintainer, for a question that changes scope | The spec folder | Yes, once stored |
| Plan and plan review | `plan.md`, `plan-review.md`, `scans/plan-review.md` | Review findings, sign-offs | Maintainer signs off; the round cap limits runs | The scan file, `wfctl status` | Scan yes; the report keeps only the latest run |
| Plan walkthrough | Private answers in the state directory, a completion marker in the spec folder | Questions and answers | Nobody; it's learning, not approval | The marker only | Answers no, by design; marker yes |
| Test planning | `test-plan.md`, `testing-review.md` | The assessment | Maintainer, for an exemption | The spec folder | Yes, once stored |
| Tasks, analyze, decompose | `tasks.md`, `scans/analyze.md`, `delivery.md`, filed issues | Analysis findings | Maintainer, for the issue split | The spec folder and the tracker | Yes |
| Implement | Commits, `checklists/implement-complete.md`, `verify.json` | Test results, design deviations | The definition of done | Git history, `wfctl status` | Commits yes; `verify.json` no |
| Code and security review | Reviewer reports, `run.json`, and the `review-start` and `review-complete` events in the state directory, review notes in git | Findings, fix commits, sign-offs | Maintainer signs off; agent at the round cap | Review notes, `wfctl review` | Notes yes; reports, `run.json`, and events no |
| Pre-open, PR, and integration | PR body, CI checks, the merge | External review comments, CI failures | Maintainer merges | The PR | Yes |
| Completion and retrospective | An evaluation scan like this one | Proposals and their acceptance | Maintainer | `docs/architecture/scans/` | Yes |

Three gaps stand out:

1. **Plan review overwrites its report each run.** The scan file keeps every run's findings, but the report's reviewer line, its inputs table, and its scope notes survive only for the latest run.
2. **Code review's records stay on one machine.** `run.json` and the `review-start` and `review-complete` events in `events.jsonl` hold the only per-run start and end times any review step records. Both live in the state directory, which survives worktree removal but isn't stored anywhere else. #1042 should keep both, with two privacy checks first:

   1. For each reviewer that runs on another model, `run.json` copies the configured command word for word, and a command can carry a token or a private path, so retention has to check or strip that field and the `reason` an unavailable reviewer gets, which names the command's program when it isn't found on `PATH`.
   2. `events.jsonl` is a shared log that also holds free-text lines, such as sign-off and relay reasons, so retention keeps only the two review events rather than the whole file.
3. **Feedback that comes before a PR has no fixed home.** Finding 8 shows it working anyway, through issue comments that an evaluation cites. The citation should use the comment's link, not "the maintainer's comments", and how an issue carries a maintainer's direction belongs to #1057's guidance.

We don't propose a filing rule per stage. The table shows that each stage already has an owner, so the change worth making is the two gaps a retrospective would trip over, not a new route.

#### 7. Routing the #1051 review comment

The comment on PR #1051 (https://github.com/aamarin/wfctl/pull/1051#issuecomment-7507549035) holds the analysis. Each outcome in it belongs in one place, which links back to the comment rather than copying it. On 2026-12-08, the PR's last commit, `bf9f099`, predates the comment, and #1041 had no comment recording a decision.

| Outcome in the comment | Where it belongs | State on 2026-12-08 |
| --- | --- | --- |
| Revisions 1 - 3: separate assessment from teaching, keep accepted decisions challengeable, choose follow-ups by judgment | The #1041 evaluation on #1051's branch, as current work | Not revised yet |
| Revision 4: use the plan-review budget and verify dependencies | The #1041 evaluation, citing #1053's findings 6 and 10 instead of restating them | Not revised yet |
| Revision 5: evaluate candidate walkthrough fields through #1055 | This file, finding 9 | Done here |
| Revision 6: state completion at the level the evidence supports | The #1041 evaluation's verdict and coverage rows | Not revised yet |
| Decision 1: one authoritative question-moves reference | #1041, as an accepted decision with a link to the comment | Not recorded |
| Decisions 2 and 3: extend the source map and obtain the unread sources | The #1041 evaluation's source table | Not revised yet |
| Validation on unseen cases and learning outcomes | #1038 for findings and cost, and #1037 package D for learning | Not filed |

The routing rule follows from the table. A revision to work in progress goes into that work. A decision that outlives the PR goes into the issue that owns it, with a link. A measurement goes to the issue that owns the measurement. The comment stays the only copy of the reasoning. This demonstration is incomplete until #1051 is revised, which is why row G is deferred.

#### 8. Routing that starts before a PR exists

On 2026-12-07, before #1053 existed, the maintainer posted four direction comments on #1040 and two on #1039. They covered challenging a plan against the product problem, review convergence and escalation, external skill adoption, and decision authority. #1053 then wrote its coverage rows from them before reading any source, and its findings 8 and 10 answer two of them directly. The comments stay on the issues, the evaluation consumes them, and the resulting proposals wait in #1039 for acceptance.

This route works without a PR, since the issue is a durable place a later agent reads. Its one weakness is the citation. #1053 cites "the maintainer's comments on #1039 and #1040" with no links, so a reader has to search six comments to match a row to its source.

#### 9. Artifact-to-analysis matrix

Each row is a candidate addition, the question it answers, and what it costs. "Who reports it" separates what an agent states about itself from what a tool records, since only the second can be checked.

| Candidate | Question it answers | Existing source | Missing | Cost to collect | Owner | Who reports it | Privacy | Needed for |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Method identity: the hashes of the skill and command that ran | Did a change to the method change its results? | Run date plus git history, as a guess | Which version ran | Two hashes per run, beside the input hashes the skill already writes | #1039 | Tool (`git hash-object`) | None | Machine |
| Run trigger, with two values: why the run was due (revise, stale after an edit, or requested) and who started it (a person or the agent) | Who started each run and why | The input hashes in the `Reviewed` line show an edit | Who started the run and why | One line per run | #1039 | Agent; the reason is checkable against the plan diff, the starter only against the session log | None | Both |
| Reviewer context, per run | Do separate-context reviews find more? | The report's latest run only | Earlier runs | One line per run in the scan, not the report | #1039, already #1053's technique 2 | Agent | None | Both |
| Run duration | What does a review round cost in time? | Each run section's heading carries one timestamp, which orders the runs but doesn't give a duration | A start and an end | One timestamp | #1039 | Agent, close to a tool if written by a command | None | Machine |
| Token use | What does a review round cost in context? | The restart hook's context size, on each restart decision and only at or above its threshold | Per-run figures | Unknown, since the host doesn't expose them to the skill | #1038 | Must be a tool | None | Machine |
| Finding family | Is this a new instance of an earlier finding? | The #871 families, applied by hand | A tag per finding | A judgment per finding | #871 and #1039 | Agent interpretation | None | Both |
| Defect-to-finding link | Did an open or fixed finding later escape as a defect? | The catalog's origin issue | The review finding ID | A lookup per catalogued defect | #871 | Person or agent, checkable | None | Both |
| Citation by link | Where did this coverage row or decision come from? | Issue and PR comment URLs | The link in the citing artifact | None | Each artifact's author | Checkable | None | Human |
| Walkthrough lens, reasoning move, follow-up attempts, intervention reason (from #1051) | Which questions and follow-ups help a developer? | The question text shows the lens and move | Structured fields | One field per question | #1041 and #1037 | Agent | Private, stays local | Machine, later |

We propose four minimum additions: method identity, run trigger, per-run reviewer context, and citation by link. Each costs at most a line per run and needs no new file. Together they make one analysis possible that isn't possible today. With method identity and run trigger, the question "did the 2026-12-01 command revision change how many runs a plan needs to reach sufficiency, and were the extra runs started by a person or by the agent?" can be compared from the scan files alone. The trigger has to record the starter separately from the reason, since a person's edit and an agent's edit both leave the review stale after an edit. Today it needs a guess about which version was installed in which worktree on which day. That comparison shows an association, not a cause, since features differ in size and other things change between versions. A causal answer needs a comparable baseline or a controlled experiment, which #1038 and #881 own.

We don't propose the rest yet. Token use can't be collected honestly until a tool records it, and an agent's estimate would look like data without being data. The finding family and the defect link are judgments whose value #1038 and #871 can test on a sample first. The walkthrough fields hold private learning data, and the lens and move are already recoverable from the question text. Methodology version is the one walkthrough field worth sharing with plan review, and it's the same field as method identity.

#### 10. A collection and periodic review process

Collection uses the checkpoints the pipeline already has: each review step writes its scan file, `wfctl store specs` saves the spec folder to `specs-trunk`, and the merge closes the change. This process adds no step and no store.

The periodic review runs as an evaluation branch, like this one:

1. **When.** After every 20 merged features with a spec folder, or monthly, whichever comes first. #1053's window held 53 features over about 10 weeks. Any stakeholder can also ask for one, as the SRE book allows for postmortems.
2. **What it reads.** `specs-trunk` frozen at one commit, the scripts from the last cycle (rebuilt from finding 1's rule the first time), and the #871 catalog. Once the cycle extends to code review, it also reads the `reviews/<group>/runs/*/run.json` files and the `review-start` and `review-complete` events in `events.jsonl` in the state directory of the machine that ran the reviews, since `wfctl store specs` doesn't save them. Those files are local, so the cycle can read only what #1042's and #932's retention decisions keep, and it reads them for timing only.
3. **Budget.** One session, about the size of this one. That means the counts from a script, no more than three case studies, and one evaluation scan. The cases are picked by rule rather than by interest: the feature with the most late material findings, one feature that converged cleanly, and one picked at random.
4. **Output.** An evaluation scan with the rubric's parts, proposals routed to their owners, and nothing changed until the maintainer accepts.
5. **Cohorts.** Results are compared by method identity once it exists, and by command revision date until then, with that limit stated.

Extraction has to handle what this cycle met. Each feature has its own folder, so concurrent worktrees don't collide. A finding is counted by feature and ID, so carried findings aren't counted twice. All 185 runs here had a `Verdict` line, so no run was interrupted, but a later cycle should count runs without one separately rather than drop them. Format drift needs a stated reading, as finding 1 shows.

Retention is #1042's and #932's to decide, and this process needs two things from them. Code review's `run.json` files and its `review-start` and `review-complete` events should survive cleanup, since they hold the only per-run start and end times, with the two privacy checks in gap 2 of finding 6 done first. The walkthrough answers should stay local, and a retrospective that needs them asks the developer for counts, never for the answers.

This branch is the first cycle, run on plan review. It froze `specs-trunk` at `97d91f67`, reproduced the counts, studied #622 and #679, and routed its proposals. I can't report its token use, since the session doesn't expose it to me, which is the gap finding 9 describes. The next cycle should extend to code review, which already records timing, before any other stage.

#### 11. Challenging the proposals

The criteria come from #1055: the business objectives, current milestones, non-goals, justified complexity, reversibility, delegated authority, proportional rigor, maintainability, and cost. The same agent that wrote the proposals wrote this challenge, so it isn't independent. The PR review and the maintainer are the independent challenge.

| Proposal | Serves | Cost | Reversible | Authority | Recommendation |
| --- | --- | --- | --- | --- | --- |
| Method identity per run | Comparing method versions, which #1038 needs | Two hashes per run | Yes, delete the line | Changes a shared skill | Adopt, under #1039 |
| Run trigger per run | Explaining rounds after `satisfied` | One line | Yes | Changes a shared skill | Adopt, under #1039 |
| Reviewer context per run | Reviewer composition (#1053) | One line | Yes | Changes a shared skill | Adopt, already #1053's technique 2 |
| Citation by link | Recovering context without rereading discussions | None | Yes | Changes shared guidance | Adopt, in the authoring guidance #1057 owns |
| A rubric for retrospectives | Comparable, checkable retrospectives | Reading it once per cycle | Yes | Changes a shared skill | Adapt: a section in the evaluation conventions, not a skill, until a second cycle uses it |
| Periodic review every 20 features | Lessons from normal work | One session per cycle | Yes | New process for the maintainer to accept | Adapt: try two cycles, then decide |
| One ID per finding line in scan files | Reproducible counts | None for writers | Yes | Changes a shared skill | Hold for the maintainer: the drift cost 41 findings in one count, but a parser can absorb it |
| A machine-readable scan format | Automated counting | A schema and a reader | Costly once readers exist | Changes a shared artifact contract | Reject for now: the periodic review is the only consumer, and a script serves it |
| Agent-reported token counts | Cost per run | An instruction per run | Yes | Changes a shared skill | Reject: an estimate nobody can check |
| A retrospective on every feature | Lessons per feature | A session per feature | Yes | New required step | Reject: #1055 rules it out, and periodic sampling reaches the same history |
| A disposition on every MINOR | No silent drops | About 244 decisions in this history | Yes | Changes a shared skill | Hold until the #871 link shows a value (finding 5) |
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

### Coordination

1. **#1057** owns guidance on writing issues and handoffs. Two points from here bear on it: an issue that carries a maintainer's direction (finding 8), and citing a comment by its link (finding 9). This branch drafts neither.
2. **#1039 and #1053** own the plan-review method. Method identity, run trigger, and per-run reviewer context are additions to its proposals, and finding 5's MINOR recommendation amends one.
3. **#1038** owns measuring any variant, including whether the additions in finding 9 change what a retrospective concludes.
4. **#871** owns the defect catalog and the proposed link from a defect to a review finding.
5. **#1042 and #932** own retention, including keeping code review's `run.json` files and its `review-start` and `review-complete` events.
6. **#1041 and #1037** own the walkthrough fields and the routing finding 7 describes.
7. **#1043** owns learning from human questions and agent interventions. Finding 3's #622 case is one such intervention, since a person changed the question in run 11 after ten runs of patches.
8. **#881** pairs with #1038 on controlled evaluation, so any experiment on the additions in finding 9 reuses it rather than starting a new benchmark.
9. **#874, #1044, and #873** own domain decisions, product direction, and proportional review. #1055 names them as owners, but no lesson from this pilot routes to them yet.

### Follow-ups

No issue is filed from this branch. Each proposal waits for the maintainer to accept, change, or reject it, and the owner issue above then carries the work. Row G closes once #1051's evaluation is revised and #1041 records its decisions, and the next periodic review can confirm that by following the links in finding 7.
