# Evaluation scan for #871

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It gives the reviewer the defect history wfctl can recover, how far that history can be trusted, and a proposal for recording defects from now on. The coverage rows below come from the issue's "Research and evaluation" list and its expected outcome, and were written down before any classifier result came back. A finding that makes a proposal names the alternative it was weighed against, where one was; a finding that only measures names none.

The dataset itself is in `871-defect-catalog.md`, beside this file. Nothing here is a decision. The recording rules, the severity scale, the measurement plan, and where the catalog lives are all proposals for the maintainer to accept, change, or reject.

## Session 2026-11-29

- Verdict: satisfied
- Scope: every PR merged to `main` from 2026-08-30 to 2026-11-28, which is the 90-day window the issue proposes, ending at `ef0f26be`, the last commit on `main` before the testing intervention (#876).
- Ran against: 238 merged PRs (228 without the 10 release PRs; two of them, #157 and #417, were stacked and merged into another branch, which moves no rate by more than a point), 98 of them titled as fixes or closing an issue labeled `bug`; 332 bot review comments on 135 of those PRs; 442 review panel runs in the private agent-state repository; 142 scan files on `specs-trunk`; 311 review notes on `refs/notes/wfctl-review`.
- Detail: the dataset is `871-defect-catalog.md`. This branch ran no pipeline step, so everything else the evaluation established is in this file.

**wfctl's history supports a useful failure-pattern catalog, but not yet a clean measurement baseline.** Over the 90 days, 66 confirmed defects reached `main` and were fixed by a later PR, which is 29 per 100 merged PRs. 63 of those fixes added a regression test. Most of the defects fall into 11 recurring families. Counting all three detection stages, the largest three are a check that matches text and misses another way of writing the same thing, a check that reads silence or a missing file as success, and two components that compute the same fact and disagree. At least one defect in seven was introduced by an earlier fix in the same window.

The measurement side is weaker. The defects that review caught before merge are only partly recoverable, because what git and the review tools kept for a branch changed partway through the window, and since 2026-11-06 every branch is squashed to one commit before it merges. Two classifier agents agreed on 24 of 25 sampled PRs, but they read the same evidence under the same rubric, so that number measures how consistent the rubric is rather than how independent the judgment is.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Literature: original sources verified, their recommendations kept apart from wfctl's adaptations | Resolved: four of five sources read in full; the PSP report's defect fields stay unverified (finding 1) |
| B | Evidence inventory: sources, revision, period, selection rules, missing evidence, confidence | Resolved (finding 2) |
| C | The 90-day window holds enough comparable evidence | Resolved: enough for the catalog, not uniform for pre-merge counts (finding 3) |
| D | Intervention cutoff | Resolved (finding 4) |
| E | Historical dataset, validated against a fix, test, or reproduction, and deduplicated | Resolved: 66 post-merge, 27 bot, and 20 panel defects (finding 5) |
| F | Failure-pattern catalog: candidate patterns, recurring mechanisms, high-risk one-offs | Resolved (finding 6) |
| G | Classification agreement between two independent agents | Resolved, with a limit on what it shows (finding 7) |
| H | Recording criteria | Resolved as a proposal (finding 8) |
| I | Recurrence threshold of two, and a route for a high-risk single event | Resolved as a proposal (finding 9) |
| J | Maintenance process | Resolved as a proposal (finding 10) |
| K | Prospective measurement | Resolved as a proposal (finding 11) |
| L | Overhead, usefulness for error guessing, and historical replay | Resolved: replay tried on five defects (finding 12) |
| M | Integration with the testing strategy and feature test planning | Resolved as a recommendation (finding 13) |
| N | Where the catalog lives | Outstanding: the maintainer's decision (finding 14) |

### Findings

#### 1. The sources support the method, and the wfctl parts are adaptations

Each source was read in its original form where possible. The table separates what each one says from what this evaluation borrows.

| Source | What it says, as read | What wfctl borrows |
| --- | --- | --- |
| Chillarege et al., "Orthogonal Defect Classification", IEEE TSE 18(11), 1992 | Eight defect types (function, assignment, interface, checking, timing/serialization, build/package/merge, documentation, algorithm), each qualified as missing or incorrect. A defect trigger is "a condition that allows a defect to surface", and it gives feedback on the verification process, while the distribution of types gives "the signatures of the process". | The eight types and the qualifier as written. The trigger list is wfctl's own, since the paper's triggers are for system test and design review, and the paper notes they don't apply at unit test, "since under those circumstances, the test case is itself the trigger". |
| Humphrey, "The Personal Software Process", CMU/SEI-2000-TR-022, 2000 | Only the abstract was readable. The full report's defect log fields and its defect type standard couldn't be extracted. | Nothing that depends on the unread parts. The idea of recording the phase where a defect was injected and the phase where it was removed comes from the quality profile paper below, which describes the PSP data that way. |
| Humphrey, "The Software Quality Profile", SEI, 2009 | PSP engineers "count and record the defects they inject and remove" for each step. The profile has five limits: design time above coding time, design review above 50% of design time, code review above 50% of coding time, under 10 compile defects per KLOC, and under 5 unit test defects per KLOC. "Every organization should gather its own data and set its own" limits. | The injected and removed phases, as detection stage. Not the thresholds, which are per-engineer and per-KLOC, and wfctl's agents don't log time or count lines that way. |
| Lunney and Lueder, *Site Reliability Engineering*, ch. 15, "Postmortem Culture" | Postmortems are written on named triggers such as user-visible downtime, data loss of any kind, or a monitoring failure. They are blameless, reviewed by senior engineers ("An unreviewed postmortem might as well never have existed"), and end in action items tracked to completion. | The high-risk single-event route in finding 9, and independent review of each assessment. Not a postmortem for every defect, which the issue already rules out. |
| Herzig, Just, and Zeller, "It's not a Bug, it's a Feature", ICSE 2013 | A manual check of over 7,000 issue reports from five open-source projects found 33.8% of bug reports misclassified, and 39% of files marked defective never had a bug. The categories were BUG, RFE, IMPR, DOC, REFAC, and OTHER. | The gate that decides whether a "fix" is a defect at all. The categories map to DEFECT, ENHANCEMENT, PERFECTIVE, DOC, REFACTOR, and OTHER in the rubric. |

The pattern families, the two-occurrence threshold, the per-100-PR measures, the severity scale, and the periodic assessment agent are wfctl's proposals, not anything these sources prescribe.

The issue also cites two books, which this evaluation didn't re-read: Crispin and Gregory, *Agile Testing*, ch. 5, on lightweight defect tracking, and Myers, Sandler, and Badgett, *The Art of Software Testing*, chs. 4 and 8, the source of error guessing. The issue says their chapter mappings were checked against publisher listings. Error guessing is what finding 13's checklist puts the families to work for.

The Herzig result holds here too. Of the 98 PRs that were titled as fixes or closed a `bug` issue, 32 were not defects, which is 33%: 19 added a capability nobody had promised, 5 improved something that already worked, 7 were release, licensing, or CI work, and 1 only changed documentation. A count of PRs titled "fix" would overstate wfctl's defects by half.

#### 2. Five sources hold defect evidence, and each covers a different part of the window

1. **Merged PRs and their linked issues** cover the whole window. They are the only source for defects that reached `main`, since a later PR names the fix and usually adds the test. The `bug` label is not a reliable filter, because it was applied unevenly: 56 issues created in September carry it, 5 from October, and 8 from November. So candidates were chosen by title or by a linked `bug` issue.
2. **Bot review comments** from Codex and CodeRabbit cover the whole window and stay on GitHub after a branch is squashed. Codex rated 239 findings P1 or P2 across 132 PRs.
3. **Review panel reports** in the private agent-state repository cover only 2026-10-24 onward, which is when wfctl started keeping a run record for each review (#622). 54 branches merged in the window have reports, holding 1,370 finding lines. 759 are NITs, 5 are marked informational, and 8 carry no severity, which leaves 598 rated above NIT. The reports carry the finding, its severity, the file and line, and often the experiment that confirmed it. That makes them the best pre-merge evidence available, and they exist in only one private repository.
4. **Scan files on `specs-trunk`** record findings against specs, plans, and tasks before any code is written: 290 findings across 53 analyze sessions and 183 across 54 clarify sessions in the window, plus plan reviews whose bullet count (about 1,200) overstates their findings. These are defects in design documents, not in shipped behavior, so this evaluation inventoried them and did not classify them.
5. **Review notes** on `refs/notes/wfctl-review` say only which group reviewed a commit, or that a person signed off. They hold no findings, so they are useful as a count of reviewed changes and nothing more.

The session summaries and event logs in the agent-state repository were read only to locate the review reports. They hold no defect records of their own, and this file quotes none of them.

Confidence in the post-merge dataset is high, since every row has a fix and almost every row has a test. Confidence in the pre-merge counts is moderate, since they come from samples and the panel's finding lines repeat the same defect across reviewers.

#### 3. The 90-day window is enough for the catalog, but its pre-merge evidence comes in three periods

The window holds 228 non-release PRs and 66 escaped defects, which is enough to find recurring mechanisms. However, the evidence for defects caught before merge changes across the window:

| Period | Merged PRs | What git keeps of a branch | Panel reports |
| --- | --- | --- | --- |
| 2026-08-30 to 2026-09-07 | 63 | Usually one commit per PR, since squash and rebase merges were both still allowed. 15 PRs, all from 2026-09-05 on, were rebased and kept every branch commit | None |
| 2026-09-08 to 2026-11-05 | 140 | Every branch commit, since `main` took merge commits only | From 2026-10-24 |
| 2026-11-06 to 2026-11-28 | 35 | One commit per branch, since branches are squashed before merging (37 of the 50 November PRs have one commit) | Yes |

The merge-commit rule is often taken to mean that history keeps every branch commit, but that held only until 2026-11-06. Since then, a defect found and fixed during implementation or review leaves no trace in git, and the panel reports and bot comments are its only record.

This means escaped defects can be compared across the whole window, because their evidence is a later PR in every period. Defects caught by the review panel can be compared only from 2026-10-24 onward, which is about 35 days. Bot findings cover the whole window, since they stay on GitHub.

#### 4. The baseline ends where #876 merges

The testing intervention is the `testing-policy` record and the `testing-strategy` skill from #876. The record was accepted on 2026-11-28 in `a8f6ab5a` on the #876 branch, and it isn't on `main` yet. So the baseline cutoff is the merge of #876. This evaluation measured up to `ef0f26be`, the last commit on `main` before that. A defect counts in the period its fix merges, the same rule the measures in finding 11 use, since the introducing PR is recorded for only 21 of the 66, and only 11 of those name a merged PR. This means a defect introduced before #876 and fixed after it counts against the intervention period. That carry-over makes the first weeks after #876 look worse than they are, so finding 11 reports those defects as a separate count wherever the introducing PR is known.

One earlier rule falls inside the window. Since 2026-10-23, `design-passes` has told agents to commit a failing test before the fix. That rule changed little: 63 of the 66 escaped defects were fixed with a regression test, including those fixed in September, before the rule existed. Whatever #876 changes, it won't be the share of fixes that come with a test, since that is already near the ceiling. Instead, the measures in finding 11 look at what reaches `main` and what test planning anticipates.

#### 5. The dataset holds 111 confirmed defects from three detection stages

| Source | Candidates | Confirmed defects | Fixed on their PR with a test | Not fixed on their PR |
| --- | --- | --- | --- | --- |
| PRs that fixed a defect already on `main` | 98 | 66 | 63 | n/a |
| Bot findings, random sample | 40 of 239 | 27 | 17 | 4 |
| Panel findings above NIT, random sample | 30 of 598 | 20 | 13 | 4 |

The three sources hold 113 confirmed findings and 111 defects once two repeats are removed. #208 and #269 stay as two, since each PR fixed a case that reached `main`, though finding 9 counts them as one occurrence of P6. The two repeats are bot findings that describe defects a later PR fixed after they reached `main`:

1. B19 is D42. The speckit scripts were recorded as one directory, so a dropped script was never pruned. The bot raised it on a later PR while the defect was already on `main`.
2. B10 is D38. A declared trunk written as a revision expression, such as `main~1`, passed as a branch name. The bot raised it on #535, which merged without the fix, and #548 fixed it the same day.

A third bot finding, B7, also reached `main`: a manifest receipt missing a key crashed install, and #864 fixed it beside D66. The post-merge table has one row per fixing PR, so it counts #864 once, and its 66 understates the defects that reached `main` by at least one.

Every post-merge defect was checked against its fixing PR, its linked issue, and the test it added. Each bot and panel finding was checked against a later commit on the same PR that fixed it, or against the code when nobody fixed it. A finding nobody could confirm was left out. The issue's own example from #832, a P1 about idea-refine's questions blocking an unattended run, is one of those: it was never answered or fixed on that PR, so it stays unconfirmed. The issue's other example, a P1 on #825 about a fetch that never created the trunk's remote-tracking ref, is confirmed: the author reproduced it in a single-branch clone and fixed it on that PR. It wasn't in the random sample, so it isn't a catalog row.

About two thirds of the review findings that were sampled turned out to be real defects: 27 of 40 bot findings and 20 of 30 panel findings. Applied to the totals, that suggests about 160 real defects among the bot findings and 400 among the panel's finding lines. These totals are rough, because three panel reviewers often report the same defect and nobody has deduplicated them.

For the 66 escaped defects:

1. Severity: 8 were S1, 25 were S2, and 33 were S3. The S1s are review-gate or guard bypasses (#633, #673, #717, #668, #864, #708) and lost work (#601, #615).
2. ODC type: 29 were checking defects (44%), 12 interface, 6 build or package, 6 documentation, 5 function, 5 algorithm, 2 assignment, and 1 timing.
3. Trigger: 19 failed on the plain default path, 9 on stale state such as an old install or a renamed branch, 7 on absent state, 7 on a non-default configuration or another agent host, 6 on an alternate form of the same input, 6 on the environment, 6 on a boundary case, 4 on malformed input, 1 on a repeat run, and 1 on concurrency.
4. Who found them: 43 surfaced while someone was using wfctl on real work, 17 in a deliberate audit or sweep, 3 while reviewing a different change, 1 in a panel review, and 2 are unknown.
5. Latency: the PR that introduced the defect is recorded for 21 of the 66, and only 11 of those resolve to a merged PR. For those 11, the fix merged 0 to 17 days later, with a median of 2. That sample leans toward fixes of fixes, which are found quickly, so it doesn't say how long a typical defect sits on `main`.

At least 10 of the 66 were introduced by an earlier fix in the same window. That is a floor, not a rate: 10 of the 11 introducers that resolve to a merged PR are fixes, because a fix of a fix is the case people record. For example, #633 fixed a guard bypass that #557 created while fixing a different guard problem, and #269 finished a fix that #208 left incomplete.

#### 6. Eleven families cover 57 of the 66 escaped defects

A family is a cause that keeps producing defects, written so a test planner can ask whether a change is exposed to it. The counts are escaped defects, then bot-review findings, then panel-review findings, all from the samples in finding 5. B19, counted under P9, repeats D42. B10 repeats D38, and both are one-offs outside the table.

| Family | Escaped | Bot | Panel | Example |
| --- | --- | --- | --- | --- |
| P1. A check matches text and misses another valid way to write the same thing, or matches more than it should | 6 | 4 | 7 | #864: an ask rule ending in `:*` read its middle `*` literally, so Claude Code ran `uv run --project … wfctl auto-approve on` without asking |
| P2. Silence, a skipped step, or a missing file is read as success | 8 | 2 | 2 | #601: nothing pushed a spec folder to `specs-trunk`, and worktree removal reported it as stored, so unpushed specs were lost |
| P3. A file's presence, size, or a count stands in for the condition it was meant to show | 6 | 0 | 0 | #315: any non-empty `tasks.md` finished the tasks step, so a file with no checkbox cleared two automatic steps |
| P4. Two components compute the same fact and disagree | 8 | 4 | 4 | #557: `wfctl feature-paths` handed out a spec folder the worktree guard refused |
| P5. A gate trusts an input the actor it gates can change | 4 | 0 | 1 | #717: `review start` read reviewer commands from the branch's `wfctl.json`, which the agent under review can edit |
| P6. A fallback inherits state that belongs to something else | 2 | 0 | 1 | #208 and #269: a branch with no spec folder inherited its parent branch's, so `wfctl status` reported another feature's progress |
| P7. A shipped step can't be invoked by the agent that is told to run it | 6 | 3 | 0 | #474: seven automatic step commands refused model invocation, so unattended runs stopped at the next step |
| P8. A second agent host or shell is assumed to behave like the first | 4 | 1 | 0 | #549: a `${VAR:+--flag "$VAR"}` expansion passed one argument under zsh, so `/start-session` exited 2 |
| P9. An install leaves state behind across versions or repeat runs | 4 | 1 | 0 | #573: an earlier backup of the same path made `install-skills` crash part way |
| P10. A hand-edited or wrongly typed value crashes code that promises not to | 3 | 3 | 1 | #252: a non-string `key_pattern` raised `TypeError` from a function documented never to fail |
| P11. A skill's instructions contradict the environment, the code, or themselves | 6 | 4 | 1 | #447: `/end-session` told the agent to add an in-progress label that doesn't exist |

The other 9 escaped defects are one-offs. Two of them are high-risk: #615, where a forced worktree removal deleted a listed file with no message, and #342, where every atomic rewrite narrowed a file's permissions to 0600 and dropped the executable bit.

P1 is the family to watch. P1 and P4 are the only families that show up at all three stages in similar numbers, and P1 is where a miss costs most: more than half of its 17 members, 9 of them, are in the worktree guard and the permission rules, where a miss can be S1 and 5 of them are, and four of its six escaped defects are in the reply-shape hook. P2 and P3 together hold 14 of the escaped defects and almost none of the review findings. That suggests review is catching text-matching defects but not "silence reads as success" defects, which surface only when someone uses the tool.

#### 7. Two agents agreed on 24 of 25 PRs, which tests the rubric more than the judgment

A second agent classified a random sample of 25 of the 98 candidate PRs on its own, from the same evidence and rubric, without seeing the first classification.

| Field | Agreement | Cohen's kappa |
| --- | --- | --- |
| Defect or not | 24 of 25 | 0.91 |
| Category | 24 of 25 | 0.92 |
| ODC type, where both said defect | 13 of 16 | 0.74 |
| Qualifier | 15 of 16 | 0.87 |
| Trigger | 12 of 16 | 0.70 |
| Area | 15 of 16 | 0.92 |
| Severity, stage, and evidence | 16 of 16 | 1.00 |

The one disagreement was #380, where one agent read a takeover check that refused a returning session as a defect and the other read it as a missing feature.

Three things limit what this shows:

1. Both agents were the same model, read the same evidence pack, and used the same rubric. High agreement says the rubric is clear enough to apply the same way twice. It doesn't say a different reader, such as a person or another model, would reach the same answers.
2. The second agent ran no repository commands, so its evidence and stage fields copied the pack's signals, which is why they agree perfectly.
3. Trigger and ODC type are where the agents disagreed, and they are the fields the catalog's families depend on most.

A sample of 10 to 15 PRs classified by a person, or by a different model, would test independence. This evaluation didn't run one.

Five catalog entries were also checked by hand against their fixing commits, as finding 12 describes, and a sixth (#447) against the repository, which has no in-progress label.

#### 8. A defect qualifies when shipped behavior was wrong and someone confirmed it

The proposal is to record a defect only when all three of these hold:

1. **wfctl as shipped, or as it would have shipped without the fix, behaved contrary to its documented or plainly intended behavior.** The second case covers a defect review caught and fixed before merge. "As shipped" includes the code, the CLI output, the hooks, and the skills, commands, and templates `install-skills` puts into a project. An instruction an agent can't follow, or that contradicts the code, counts.
2. **The failure is observable.** That means a crash, wrong output, a wrong gate result, a check that lets through what it should refuse or refuses what it should allow, lost data, or a broken install.
3. **Someone confirmed it.** Confirmation is a fix with a regression test, a fix with a written reproduction, a reviewer's finding that a later commit fixed, or a reviewer's finding that still holds when someone reads the code or reproduces it. The last kind keeps the disposition "open" until it is fixed or filed. A review comment by itself doesn't qualify.

These don't qualify:

1. A test that is red on purpose in test-first work.
2. A problem found and fixed on the branch before its first review, which is ordinary implementation.
3. A PR titled "fix" that adds a capability nobody promised, or improves something that worked.

Each qualifying defect carries the rubric's fields: severity on the S1 to S4 scale, detection stage (implementation, formal review, or post-merge) and the activity that found it, the area, the ODC type and qualifier, the trigger, the mechanism in one sentence, the family, the PR or issue that introduced it when known, the regression test, and a disposition (fixed with a test, fixed without one, open, open in an issue, or an accepted risk).

Most of this already exists without anyone writing a record. A post-merge defect is a PR plus its test, and a review defect is a bot comment or a panel report plus the commit that fixed it. The assessment proposed in finding 10 derives the fields from those.

Two kinds of defect are lost today, and the proposal adds one line to the PR body that covers both. We didn't propose a defect record for every fix, which the issue rules out, since most fixes already leave a PR and a test behind:

1. **A defect fixed inside an unrelated PR.** Since branches are squashed, the fix is folded into a commit about something else, and no title or label says it was a defect. The proposed line is "Defects fixed", naming the defect and the PR that introduced it, filled in only when there is one.
2. **A defect caught by review on a branch that has no panel report,** such as a review by a person. The same line covers it.

Adding that line to the PR template is a change to wfctl's process, so it waits on the maintainer.

#### 9. "Two occurrences" only means something once the size of a pattern is fixed

The classifier agents coined about 45 pattern labels for the 66 escaped defects, and only 3 labels reached two occurrences. Grouped into the 11 families in finding 6, every family but P6 reached two distinct escaped defects. P6's two escaped entries, #208 and #269, are one defect under rule 2 below, and P6 reaches two only with the review defect from #839. The same threshold flags almost nothing at one level of detail and almost everything at the other.

The proposal is to define the family first and apply the threshold to it:

1. **A family is written down with a test for membership,** as the table in finding 6 does. A new family is proposed when a defect fits none.
2. **A family is recurring once it has two confirmed defects from different PRs within 90 days.** For this count, a fix that finishes an earlier, incomplete fix of the same defect, like #269 after #208, is one occurrence, not two. The headline counts still list it twice, since each is a PR that fixed a defect on `main`, and #269 is also counted as a defect introduced by a fix.
3. **An S1 defect gets the preventive route on its first occurrence.** It gets its own issue with a cause analysis and a check that would have caught it, in the spirit of the SRE postmortem triggers. 8 of the 66 escaped defects would have taken this route.
4. **A defect introduced by a fix is tracked as its own signal.** At least 10 of the 66 were, and the share depends on how often the introducing PR gets recorded. A rise in that share points at how fixes are reviewed, not at any one family.

Two occurrences in 90 days is a reasonable bar at this rate. With about 22 escaped defects a month across the window, a family that appears once a quarter is rare enough to wait on, and one that appears twice is common enough to plan tests against.

#### 10. A periodic assessment builds the catalog, and feature agents don't touch it

The proposal is a separate assessment, run once a month or every 50 merged PRs, whichever comes first:

1. An assessment agent, in its own worktree, collects every PR merged since the last run, the bot findings on them, the panel reports for their branches, and any "Defects fixed" lines.
2. It classifies each candidate with the rubric, confirms each against its fix, its test, or the code, and assigns a family.
3. A second agent, preferably a different model, classifies a random 20% on its own. Disagreements and every S1 go to the maintainer.
4. The run appends its rows to the catalog and opens an issue for any S1, any newly recurring family, and any real finding that was never fixed.

Five concerns shape it:

1. **Parallel worktrees.** No feature agent edits the catalog, so two branches can't conflict over it. Feature agents only fill in the "Defects fixed" line, which lives in their own PR.
2. **Deduplication.** Each row is keyed by its fixing PR or its review comment. A review finding that a later PR fixed is matched to that PR's row before anything is counted, as B10 and B19 are here. Panel findings are deduplicated by file, line, and mechanism within a run, since three reviewers often report one defect.
3. **Retention.** The panel reports exist only in the private agent-state repository. If that repository is lost, so is all panel evidence, and from 2026-11-06 onward the bot comments on GitHub would be the only pre-merge evidence left. The maintainer should decide whether that repository is the durable home for review reports, and confirm it is backed up.
4. **Sensitive data.** The agent-state repository holds session summaries and review reports that aren't public. The catalog cites PR numbers and states each mechanism in its own words. It never copies from a report.
5. **Independent validation.** The second classifier in step 3 is the check. A run where one agent classified everything hasn't been validated.

#### 11. The historical window can serve as the baseline, with a short prospective check

The issue proposes collecting a prospective baseline for 30 days before the intervention. At the current rate, that would not be enough. Over October and November, about 42 non-release PRs merged a month. At 29 per 100, 30 days would yield about 12 escaped defects, and the uncertainty on a count of 12 is roughly 6 to 21. A comparison against that could only detect the rate halving or doubling.

The proposal is to use the 90-day history as the baseline instead, since it is already free of the intervention and was classified with the same rubric the future runs will use. Then a 30-day prospective period, still before #876 merges if possible, checks one thing: whether recording live, with the "Defects fixed" line, finds the same rate as reconstructing history. If it finds more, that difference may be reporting bias, since sampling variation and audit finds can also raise the rate. Later comparisons should treat it as an upper bound on the bias, not an amount to subtract, unless the assessment can separate those effects.

| Measure | Baseline | How it is counted |
| --- | --- | --- |
| Escaped defects per 100 merged PRs | 29 (66 of 228) | Confirmed post-merge defects by the merge date of the fix, over non-release PRs merged in the same period |
| S1 and S2 escaped defects per 100 merged PRs | 14 (33 of 228) | The same, for S1 and S2 only |
| Escaped defects fixed with a regression test | 95% (63 of 66) | Share of escaped defects whose fix added a test |
| Escaped defects introduced by a fix | At least 15% (10 of 66) | Share whose introducing PR was itself a fix. A floor, since it counts only recorded introducers |
| Families addressed in test plans | Not measurable yet | Share of applicable families a feature's test plan names, once #877 adds the plan section |
| Review catch ratio | Not measurable yet | For the PRs merged in a period, the defects review found and fixed on them before merge, divided by those plus the escaped defects those same PRs introduced. A review finding fixed only after merge, like B10, counts once, as escaped. An escaped defect with no known introducing PR can't be assigned, so it is left out and reported beside the ratio as a count; in the baseline that is 55 of 66. Review findings have to be deduplicated and matched to later fixes first |

The monthly rate isn't stable: 27 per 100 in September, 41 in October, and 23 in November, all over non-release PRs. October had only 41 PRs, so a few defects move it a lot. The baseline should be reported as one 90-day figure with its range, not as a monthly trend.

Four limits apply to every measure:

1. **Escaped defects are counted when they are fixed, not when they are introduced,** since the introducing PR is recorded for only 21 of 66, and only 11 of those name a merged PR. A month of heavy use finds more defects, whatever the quality of that month's code. After #876 merges, an escaped defect whose introducing PR is known to predate #876 is also reported as its own count, so the defects the intervention inherited can be told apart from the ones it let through.
2. **43 of the 66 were found during real use, and 17 in deliberate audits.** An audit week inflates the count. Rates should be reported with and without audit finds.
3. **Candidates were chosen by title or by a `bug` label.** A defect fixed quietly inside a feature PR is missing from the baseline. A sample of feature PRs checked for hidden fixes would estimate how many, and it hasn't been done.
4. **A defect nobody noticed isn't counted.** Absent evidence doesn't mean no defect occurred.

#### 12. Replay works for defects whose test uses an interface that existed before the fix

The issue suggests replaying historical defects against the revision before the fix. Five catalog entries were replayed by running the fix's own new tests against `main` just before the fix merged, and again just after:

| Defect | Before the fix | After the fix | What it shows |
| --- | --- | --- | --- |
| #342, `write_atomic` narrowed file modes | 4 of 11 failed | 11 passed | The test reproduces the defect |
| #673, a branch rename reset the review round count | 11 of 16 failed | 16 passed | The test reproduces the defect |
| #315, prose with no checkbox finished the tasks step | 7 of 9 failed | 9 passed | The test reproduces the defect |
| #130, dev tools weren't pinned on a cold environment | 1 of 1 failed | 1 passed | The test checks configuration, not behavior |
| #864, an ask rule's middle `*` read literally | 86 errors | 86 passed | The tests call functions the fix added, so they can't run on the old code |

Three of the five tests reproduce the defect cleanly. That is enough to make replay a workable check for #877: give a planning agent the revision before the fix and the intended behavior, without the fix, and see whether the tests it plans would name the defect's family. The defects to use are the ones whose tests reach the bug through an interface that already existed.

The overhead of building this catalog was about 10 agent runs of a few minutes each, plus about two hours of a coordinating session. A monthly run covers about 30 candidates, so it is one classifier run and one validation run, plus perhaps 30 minutes of the maintainer's time on disagreements and S1s.

#### 13. Feed the families into test planning as an error-guessing checklist

The recommendation for #877 is that a feature's test plan reads the families whose area or trigger matches the change. For each one, it either plans a test or says why the family doesn't apply. The planner reads the families, not the individual defects, so the checklist stays at 11 items rather than growing with every row. The first families to carry are P1, P2, P3, P4, and P7, since they hold 34 of the 66 escaped defects and each has a clear test shape:

1. **P1:** test the alternate forms: quoted, wrapped, the short and long flag, a symlinked path.
2. **P2:** test the case where the step is skipped or the file is missing, and assert it doesn't read as success.
3. **P3:** test a file that exists but is empty or wrong.
4. **P4:** test that the two components give the same answer for the same input.
5. **P7:** test that every step the pipeline names can be invoked by the agent that is told to run it.

This branch doesn't wire the catalog into planning. That is #877's work, built on the policy contract #876 defines.

#### 14. Where the catalog lives is the maintainer's decision

The catalog is in `871-defect-catalog.md`, beside this file, under `scans/`. That keeps it out of the architecture records, because `wfctl arch context` reads only the top level of the architecture root, and the other readers skip the folders on `_paths.non_record_subtrees`, which already lists `scans/`. That location suits a one-off evaluation but not a catalog that a monthly assessment appends to. The scan describes one evaluation on one date, and a table that keeps growing beside it would drift from it.

The issue defers any new storage mechanism until the method is accepted. These are the options for the maintainer:

1. Keep the catalog under `scans/` and accept that it is a snapshot. Each assessment then writes its own dated file.
2. Move it to its own folder under the architecture root, outside `scans/`, which would have to be added to `_paths.non_record_subtrees`.
3. Keep it in the private agent-state repository beside the review reports it is built from, and publish only the family table.

The first option needs no change and is where the catalog stays until the maintainer decides.

### Follow-ups

Eight review findings in the samples were real and never fixed on their PR. Each was checked against `main`:

1. The worktree guard lets a dry run piped into `csh` or `tcsh` through. This is filed as #895.
2. Bob installs get a restart hook that may never act, since Bob's `Stop` payload may not carry a transcript path. This is filed as #896.
3. The guard refuses a quoted heredoc holding a dollar sign. This was already open as #804.
4. A manifest receipt missing a key crashed install. #864 fixed it later, for #859.
5. The speckit scripts were recorded as one directory. #566 fixed it, and it is the same defect as D42.
6. A zsh `(N)` glob qualifier can disguise a merge command from the guard. #622 recorded disguised merges as a known limit, which the required `review` CI check covers.
7. `wfctl review start` reads reviewer commands through the local trunk ref, which an agent can move. The `review-commands-from-trunk` record names this limit.
8. A declared trunk written as a revision expression passed as a branch name. #548 fixed it the same day #535 merged, and it is the same defect as D38.

Items 6 and 7 are what #900 proposes to close, by opening and merging PRs only through wfctl.
