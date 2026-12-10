# Evaluation scan for #1062

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It runs the bounded pilot #1062 describes: participating branches record method identity, run trigger, and reviewer composition at review steps they were going to run anyway, and two retrospectives decide whether each field is worth keeping. The convention they follow is [`1062-convention.md`](1062-convention.md), and its fields come from finding 9 of [`1055-evaluation.md`](1055-evaluation.md). The coverage rows below were written at setup, before any branch recorded a note, and updated as this branch's own review produced findings. They split the six acceptance criteria in #1062 and the three the maintainer added into the questions they ask.

Nothing here changes a skill, a command, a gate, a review cap, an approval rule, or a retention policy. The pilot's proposals go to #1039 and #1057 once both retrospectives are done, and the maintainer accepts or rejects them there.

## Session 2026-12-08

- Verdict: inconclusive
- Scope: setup, and this branch's own code review. The `/plan-review` command and its input check, the test plan's contract for planning files, wfctl's code that lists a spec folder's files, `wfctl store specs`, the install manifest, and code review's `run.json` and review events, all on `main` at `60a3fbb7`. The maintainer's [comment on #1062](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7520659384) and the [methodology review on PR #1060](https://github.com/aamarin/wfctl/pull/1060#issuecomment-7520649761). This branch's security and code runs, from their `run.json` files and reports in the state directory.
- Ran against: this branch's own code-review entries in its `pilot-1062.md`, one for each of its review runs. The pilot starts at `c6df6f4f`, the commit that added `1062-convention.md`.
- Detail: this branch ran no pipeline step, so everything the pilot establishes is in this file.

The verdict is `inconclusive` because no other worktree has recorded a note yet. This branch settled where the note goes, committed the convention, and wrote notes for its own review runs, so row E is resolved for it. Rows D and F to J still need notes from other worktrees and the two retrospectives.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Where the note lives, and that writing it changes no input a review hashes | Resolved (finding 1) |
| B | The convention is committed, and its commit marks the pilot start and method revision | Resolved (finding 2) |
| C | The maintainer accepts the pilot scope and the cohort, recorded on #1062 | Resolved: approved in the `main` session on 2026-12-08, and recorded on #1062 in [this comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7533563550), which an agent posted on the maintainer's instruction |
| D | A current worktree and a new one each use the convention at their next review step, with no extra review run and no approval change | Outstanding: #1057 and #1009 received the convention on 2026-12-08, and no note has come back yet |
| E | At least one code-review entry exists in cycle 1 | Resolved for this branch: one entry for each of its own security and code runs (finding 5). An entry from another worktree is still outstanding under row D |
| F | A sample shows method identity, trigger, reviewer context, and feedback links can be recovered from kept records, with each `unknown` and its reason stated | Outstanding |
| G | `1055-extraction.py` reads the notes, with its input commit and expected output stated | Outstanding |
| H | Retrospective 1 reruns from the script over frozen evidence, separates legitimate re-review from unnecessary iteration, and compares cost with value | Outstanding |
| I | Retrospective 2 is challenged by someone other than its author, and routes what remains to the owning issues | Outstanding |
| J | A decision per field (adopt, revise, or drop), sent as a proposal to #1039 and #1057 | Outstanding |
| K | No change to review caps, approval authority, or private evidence exposure | Clear for this session: it adds two files under `scans/` and a release note. Each retrospective checks again |

### Findings

#### 1. The note goes in the branch's spec folder, as `pilot-1062.md`

The note needs a place that survives worktree removal, isn't on one machine only, and doesn't change anything a review hashes. The spec folder meets all three:

1. **No review reads it.** `/plan-review` checks only the rows of its own `Reviewed inputs` table, and the test plan treats a file as a planning input only if it is one of `design.md`, `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, or a file under `contracts/` (`test-planning/references/plan-contract.md`). In wfctl's code, the files read from a spec folder by name, such as the scan files and `plan-review.md`, have other names, and the one pattern is in `_design_exceptions.py`, which globs `*.*.md` inside `exceptions/`. So nothing picks up `pilot-1062.md`. The other two listings take every file: `wfctl store specs`, below, and the copy-out that saves the folder when a worktree is removed (`session/_copy_out.py`), so both carry the note along.
2. **It's kept.** `wfctl store specs` runs `git add -A -- <dir>` over the branch's whole folder (`_spec_store.py`), so the note reaches `specs-trunk` the same way the scan files do.
3. **Every branch has one.** A branch on the no-spec route still has a spec folder, since `wfctl spec none` writes its answer to `exceptions/spec.md` there. This branch's folder was created that way in this session.

We didn't choose two other places:

1. **The review's own scan file.** wfctl reads every scan file for its `- Verdict:` line and coverage rows, and `1055-extraction.py` reads plan-review scans by their section headings. Extra lines there would mix the pilot's notes into a format both readers depend on.
2. **The state directory.** It survives worktree removal but stays on one machine, and whether it is kept anywhere else is #1042's and #932's decision.

#### 2. The pilot starts at the convention's commit, against #1055's frozen baseline

The pilot start and the convention's first revision are `c6df6f4fe9ee90cf8dcf6220108bfbd0dc7e4b2b`, the commit on this branch that added `1062-convention.md`. Until this branch merges, a participating worktree reads the convention at the commit in the link it was sent. The baseline is #1055's data at `specs-trunk` `97d91f67b4d90c0caa7773bb8a61858cbdba4db5`, read with `1055-extraction.py`, so the retrospectives compare runs before and after the start with one script.

From the fourth revision on, each note names the revision it followed in its Method line, so a retrospective can tell which version of the convention each note used. #1057 and #1009 were sent the first revision, so their notes won't carry that line. A retrospective reads them against `c6df6f4f`, and checks their Reviewers and Time fields against the state directory, since finding 4 shows the first revision gets both wrong.

#### 3. Method identity needs the bundle hash, not only the version

The Method field copies the wfctl version, `content_hash`, and `installed_at` from `.wf-skills-manifest.json`, and for code review the blob ID of the trunk's `wfctl.json`. The version alone isn't enough. In this repository, `uv run wfctl install-skills` installs the working tree's bundle and a bare `wfctl install-skills` installs the released one, and both record `0.31.0` with different hashes.

This session met the same gap from another direction. The branch was created from a local `main` 315 commits behind `origin/main`, missing #1060, so its first install was of an older bundle under the same version. The branch had no commits of its own and was fast-forwarded before any work. A note written before that would have carried the older `content_hash`, which is the case the field exists for.

The `wfctl.json` blob changes when any key changes, not only `review`, so it can report a configuration change that didn't touch review. We chose it over a hash of the `review` key alone because it takes one git command and no script. A retrospective that sees two blobs differ diffs them to check what changed. The convention's third revision, `26bff8d34fdcf9839489c20d7122fdc9f156b998`, reads the blob from `origin/HEAD` instead of `origin/main`. In this repository the two name the same branch, so notes from either revision compare directly.

The trunk's blob doesn't identify the reviewers on its own. wfctl takes the command that starts each model, the round cap, and the first group from the trunk's `wfctl.json`, and each group's skill and reviewers from the working tree's copy when it lists the group, committed or not (`_review_groups_or_exit` in `cli.py`). The fourth revision records the working tree's blob too whenever it differs from the trunk's, so a branch that edits its own reviewer list doesn't look unchanged.

#### 4. A code-review note needs entries for runs that never complete, and its stand-ins are the agent's word

The first revision read the end time and each reviewer's model from `run.json`. The #1048 case study on #1062 and this branch's own code review showed neither holds there:

1. **End time.** wfctl sets `completed_at` only when `wfctl review check` finds every expected report. A run closed by a sign-off or replaced by the group's next run has none, and every run of #1048 ended that way. The first revision also wrote an entry only once a run completed, so those runs got no entry at all. Two of this branch's code reviewers counted 369 of the 958 `run.json` files in this repository's part of the state directory with no `completed_at`, and this session didn't recount them. So #1048 is not typical, but runs like its are the long review loops the pilot exists to study.
2. **Stand-ins.** `wfctl relay` saves the report of a reviewer that couldn't write it, and every Codex reviewer is relayed because it runs in a read-only sandbox. The report's `Relayed` line, a `review-relay` event in `events.jsonl`, and the roster all record the relay, while `run.json` still lists the reviewer as `expected`. None of them records who wrote the report. When another model stands in, only the agent that dispatched it knows.

The second revision, `668bd37d13bf081bae36c0824e79c5db8cf50351`, tried to fix both from the events and got both wrong: it took the last relay's time as the end, and it wrote `relayed` in place of the model, which would have erased every real Codex report. The fourth revision, `2bc4b92e39562ed077959cd27b9f2af8f916da93`, writes an entry for every run once it ends, records `end unknown` with the newest report's time beside it when `completed_at` is empty, keeps the model and adds `relayed` as its state, and records a stand-in as `[agent]`.

Seven more revisions followed from this branch's later review rounds and the PR's review:

1. The fifth, `97b820dcbc66a06e56815d89c21aa9f53aa5d032`, keeps tokens, command lines, and private paths out of every field, since the note is pushed to `specs-trunk`.
2. The sixth, `2aa868ca4db92bd32e26e3c1e4eeedf633ec870c`, has the agent write a run's entry before starting the group's next run, because `wfctl review check` shows only the latest run.
3. The seventh, `ef027a9e5915aa5cc9a5cb7c02b46a6fffcc5391`, gives the Record field a value for a run that never completed, says that a field explaining why part of it is missing doesn't count toward the stop rule, and takes the reviewer state from the check the review already ran, since a second check can complete the run and push its note.
4. The eighth, `304739aa78496cb30ad70954db1c47e57fd3afdc`, makes the example entry follow those rules, says that only a person's sign-off or the group's next run ends an unfinished run, and marks a Feedback link `[tool]` and any words about it `[agent]`.
5. The ninth, `a7c5c656f6f1df4c837c9f925fcaeacc894fe055`, records how an unfinished run ended, either replaced by the group's next run or approved by a person, with the time wfctl kept for it, instead of `end unknown`.
6. The tenth, `6da40cacfc98c57fdc5a6ddfe6e30a7ff5ef3bdb`, copies the roster before the group's next run starts and finishes the entry after it, since the Time field needs that run's `started_at`. Finding 6 explains why it fixes one of the PR review's two findings and not the other.
7. The eleventh, `6248254f89ec9db70dce399293d9639a08f8ada9`, takes a sign-off's time from the first `review-sign-off` event after the run started, since `reviews/sign-off.json` keeps only the latest one. It finishes an entry after the next run starts only when that run replaced it, and reads the branch's `wfctl.json` blob at the run's `head`.

#### 5. This branch's own notes show what an unfinished run looks like

This branch is in the cohort, so it wrote an entry for each of its review runs. As of `cd4e7fb5`, that was four security runs and four code runs, and none of them completed. Codex was out of credits and Copilot over its monthly quota, so one Claude reviewer stood in for one Codex slot in each group and the other slot stayed empty. With a slot always empty, no run can complete, so each round reviewed every commit since the branch started, from 6 commits in the first security run to 16 in the fourth code run.

The first five entries were written after the fact, and each later one as its run ended, from `run.json`, the report files' times, and the commits. Every counted field has a value, so no entry hit the stop limit. Each took about 2 minutes, within the 5-minute budget. They show the case the second retrospective needs: the round cap counts these rounds, so a branch whose panel can never be full spends its rounds re-reviewing the same commits until a person approves it.

#### 6. Nothing weighs a review finding against the review round its fix triggers

This branch's review groups fixed every finding they raised except one nit, which asked to drop a repository name that is already public. The convention went through eleven revisions, and several of them corrected text an earlier revision wrote. For example, the second revision got both the end time and the stand-in fields wrong, and the fourth undid it. The [design reassessment comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7531874379) reports the same pattern in #1030 and #1048, where more than half of the code findings trace to text that earlier fixes wrote.

Each fix is a new commit, and each new commit sends both review groups around again to review the text the fix just wrote. As a result, a finding that is cheap to fix still costs a full review round. When the agent decides whether to fix a finding, it weighs the cost of the edit and not the cost of the review round that follows.

The PR's review shows the difference. CodeRabbit raised two findings on the convention:

1. An unfinished run's entry was due before the group's next run started, but its Time field needs that run's `started_at`. The convention contradicted itself, and every branch following it meets the contradiction the first time a run doesn't complete, so the tenth revision fixes it.
2. The `wfctl.json` blob IDs are taken when the entry is written, so a fix committed between the run and the entry would name a configuration the run never used. We first declined it, because taking the blob at every run start adds a step to every review. The code review panel that followed showed the premise was wrong for the branch's copy: `run.json` already records the run's `head`, so the blob can be read there afterward at no cost. The eleventh revision does that. The trunk's blob is still read when the entry is written, and an edit left uncommitted during the run is in no commit, so neither case is covered.

The second finding shows that the cost of a fix needs checking as much as the finding does. The agent declined it on an estimated cost, and a second reading found a fix with no extra step.

Retrospective 1 tests this under row H. For each fix in a participating branch, it records whether the finding would have caused a wrong note or a wrong decision, and how many review rounds the fix's commit triggered.

### Cohort

The maintainer approved the scope and a first cohort on 2026-12-08, and the same day said any wfctl worktree can join. That replaces the rule in the [17:26 decision comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7525194337) that only worktrees created after it join. A running worktree keeps the instructions it installed, and the Method field's `content_hash` shows which version each note ran under, so a retrospective can still separate the two.

1. **Joining at their next normal review step:** #1057 and #1009, which received the convention on 2026-12-08, this branch, and any other wfctl worktree the maintainer picks. None reopens a finished step or reruns a review to produce a note.
2. **Retrospective cases, not cohort:** #879 and #880. The maintainer cited their PRs, #1030 and #1048, on #1062 as PRs whose review ran far longer than it should have, which is the problem the pilot is meant to analyze. #1048 merged before any note, and #879 doesn't get the convention when #1030 merges.
3. **Left out:** #1041, which is waiting on a sign-off, so joining would mean another review; and PFMS, since a repository other than wfctl needs the maintainer's authorization.

The convention reaches a participating worktree as a link in a message or its handoff, not through an installed skill. Sending it to a worktree's agent waits on the maintainer's approval.

### Retrospective inputs

The comments on #1062 hold four inputs the retrospectives read. Each is linked here and not copied:

1. **[The #1048 case study](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7526765664).** 13 security runs and 11 code runs before the last sign-off, 7 sign-offs, and a finding ledger kept in the private state repository at `f1f32fe0`.
2. **[The #1030 case study](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7528129153).** 46 review runs, 137 reviewer reports, and 149 distinct code findings. Its token totals are measured from session records rather than estimated, so they're a candidate data point for cost.
3. **[The design reassessment comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7531874379).** In both case studies, more than half of the code findings trace to text earlier fixes wrote. The comment routes the controlled comparison to #1038, the earlier plan challenge to #1039, and testing effectiveness to #881.
4. **[Three consuming-repository candidates](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7532202974).** Cases A, B, and C come from a private repository, so a retrospective uses only the anonymized observations in that comment, and collecting anything more needs the maintainer's authorization.

The 17:26 comment's third decision, one finding ID per line in new scan entries, is authoring guidance for scan files and isn't this pilot's to apply.

### Budget

One session to set up, at most 5 minutes and about 10 lines per note, and one session per retrospective. The retrospectives run monthly for two cycles, as the 17:26 comment decided, since at #1053's pace 20 merged features takes about a month anyway. A branch stops early when a note takes longer, or when more than two of its six counted fields come back `unknown`.

### Follow-ups

The approval comment on #1062 lists #879 and #880 in the cohort and a budget of 20 merged features or 4 weeks, and [this comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7534255099) corrects both. Rows D and F to J stay `Outstanding` until other worktrees' notes arrive, and retrospective 1 extends `1055-extraction.py` to read them.

## Session 2026-12-10

- Verdict: satisfied
- Scope: the "Opt-in engineering measurement (2026-12-09)" section of #1062 and its acceptance list. `tok3.py` and `tok4.py`, the scripts behind #1101's retained `metrics.md`. The extraction scripts and summaries that PRs #1114, #1115, #1117, and #1120 stored on `specs-trunk` before this session reached them. Claude Code's transcript layout under `~/.claude/projects/`, wfctl's event log and review runs in the state directory, and how `wfctl status --session` prints the issue, all on `main` at `c45d4750`.
- Ran against: `1062-measure.py` beside this file, run on this branch while enrolled, on a branch that isn't enrolled, and as a recovery over #878, #1088, and the four PRs' branches.
- Detail: this branch's enrolled summary is `measurement.md` in its spec folder, which `wfctl store specs` keeps on `specs-trunk`.

The maintainer asked to see a design for measuring selected deliveries before anything changes how wfctl runs. This session tests whether a label on the issue and one shared script can do it with no new command, configuration key, or hook. The rows below come from the issue's acceptance list and the seven cases the delivery's handoff named before the work started. The verdict is `satisfied` because every case ran and gave the expected result. Row L stays `Outstanding` until the maintainer picks a design.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | `tok3.py` is checked for what can be reused, and for whether its totals double-count | Resolved (finding 1) |
| B | The maintainer can select and deselect work, measurement is off by default, and the selection survives a session restart and shows up at the agent's normal checkpoints | Resolved (finding 3) |
| C | An enabled case and a disabled control | Resolved (finding 4) |
| D | Enrollment partway through, with no work before it counted | Resolved (finding 4) |
| E | A session restart while enabled | Resolved on recovered evidence (finding 4). This branch's enrolled interval had no restart |
| F | A second extraction over the same evidence, and a copied session, count nothing twice | Resolved (finding 2) |
| G | Usage that isn't available is reported as unknown, with the reason | Resolved (finding 5) |
| H | Usage split by planning, implementation, verification, review, and correction, with the coordinating agent and its subagents kept apart | Resolved, with the limits in finding 6 |
| I | Collection overhead, against the pilot budget | Resolved (finding 7) |
| J | A recovery sample from PRs #1114, #1115, #1117, and #1120 | Resolved (finding 8) |
| K | How `writing-an-issue` and `opening-a-change` point at the convention without repeating it | Resolved as a proposal (finding 9). The PR side waits on #1109 |
| L | The maintainer decides between the recommended design and its alternatives | Outstanding |
| M | No change to review caps, approval authority, or private evidence exposure | Clear: this session adds a script and this section, and the summaries hold counts only |

### Findings

#### 1. `tok3.py` counts correctly within a file, but skips the coordinating agent and counts forked copies twice

The handoff flagged a `pass` in `tok3.py`'s first loop where a skip belongs. That loop doesn't add to the totals, since its one update is guarded by `if False`, so it only collects timestamps. The totals come from the second loop, which keeps the last usage record per message ID within each file. That rule is right, and `1062-measure.py` keeps it.

The script has two other gaps:

1. **It reads only subagent transcripts.** It walks the `.meta.json` files, which only subagents have, so it never reads the coordinating agent's own session. #1101's `metrics.md` has main-session rows, so they came from a step that wasn't kept, and nobody can rerun them.
2. **It deduplicates within a file, not across files.** When a session is branched or forked, Claude Code copies the earlier messages into the new session's file. #878's transcripts have 112 such copies. Counting per file gives 4,177,276 output tokens and 759,267,247 cache reads, against 4,127,473 and 747,794,295 counted once per message across the folder.

Summing every record instead of every message is a larger error. Claude Code writes one record per content block and repeats the message's usage on each one. Over #1080, #1088, and #878, a record sum gives 2.0 - 2.9 times the output tokens.

`1062-measure.py` keeps `tok3.py`'s rule and fixes both gaps. It also leaves out the `<synthetic>` records Claude Code writes without an API call. They carry zero usage, but they would add 860 messages to #1088's counts. `tok4.py` matched reviewer subagents to runs by start time, and the new script doesn't need that, since each reviewer subagent's description names its group and slot.

#### 2. A second extraction gives the same digest, and so does a copied session

The script hashes the counted message IDs and their usage into a digest line. Three runs over #1080's transcripts printed the same digest, `f38440d7`, and the same totals:

1. A first run.
2. A second run that wrote its summary to the same file twice. The file held one summary, since `--out` replaces the file instead of appending to it.
3. A run over a scratch copy of the transcript folder, with one session and its subagents copied in under a new name. The script reported 713 copies and counted none of them.

The script also reproduces two summaries that other scripts wrote:

1. **#1101.** On #1088's 15:22 - 17:01 interval, the subagent rows match #1101's `metrics.md` to the token: 548 messages and 106,762 output tokens in the retrospective, and 1,348 and 344,433 in the review panel. The coordinating agent's output in that summary, 164,010 tokens, falls between this script's 158,373 and 166,565 for intervals ending at 17:01:00 and 17:02:00. So the difference comes from where the retained interval ended inside that minute.
2. **#1120.** On #1042's branch, the reviewer output matches #1120's summary at 179,837 tokens, and so does the commit count, 6 with 4 after the first review run.

#### 3. The maintainer selects work with a `measure` label on the issue

The label is the whole selection mechanism:

1. **The maintainer controls it.** Adding the label starts measurement, and removing it stops it. With no label, nothing is measured and the agent has nothing to do.
2. **It records its own interval.** GitHub's issue timeline keeps the time of every add and remove. The script reads those times and counts only messages inside them, so a branch enrolled partway through, or paused and resumed, is measured only while the label was on. That makes the interval a `[tool]` value, not the agent's word.
3. **It survives a restart without any state of its own.** The label lives on the issue, not in the session. `wfctl status --session` prints every non-empty field of the issue, labels included, so every session sees `labels: measure` when `/start-session` runs, including after a restart.
4. **It needs no change to wfctl.** No configuration key, state file, command, or hook is added.

It has two limits:

1. **An agent can add or remove it too.** Agents run `gh` under the maintainer's account, so the timeline can't tell the maintainer's change from an agent's. The convention handles this the same way it handles closing an issue: an agent never adds or removes the label on its own.
2. **It depends on GitHub's labels.** A tracker backend without labels, such as Gerrit, has nothing to read. wfctl's own pilot runs on GitHub, so this matters only if the method spreads to other repositories.

We didn't choose four alternatives:

1. **A list in the trunk's `wfctl.json`.** The agent can't edit the trunk, so this is maintainer-controlled too. But each enrollment would be a merged PR with a full review panel, and the change would record when the PR merged, not when measurement started.
2. **A flag in `mode.json`, set by a new `wfctl measure on|off` command.** This works with any tracker, and the event log would record the interval. But it adds a command and a persisted contract, and it widens a file whose module calls it the one per-feature setting. The maintainer would also have to run the command on the machine that holds the worktree. This is the path to propose if the method spreads to a repository without labels.
3. **A line in the pilot convention or the handoff.** The agent writes both, so neither is under the maintainer's control.
4. **A per-issue instruction, as #1101, #1110, and #1106 had.** This is the status quo the issue asks to replace. Each issue asked for a different level of detail, so the three results can't be compared.

#### 4. The enabled case, the disabled control, late enrollment, and a restart

1. **Enabled, with late enrollment.** The maintainer approved adding the label to #1062 during this session, and it went on at 2026-12-10T01:31:55Z. An extraction right after counted 1 message and listed the 47 before it as messages before the interval. Everything this branch did after that point, including its review panel and fixes, is in its `measurement.md`, extracted at pre-open. The label comes off after that extraction, which closes the interval.
2. **Disabled control.** #1065 has never had the label, so for `1065-refinement-scope` the script printed that the branch isn't enrolled, wrote nothing, and exited 0. The branch had no new step to take.
3. **Restart.** No restart happened during this branch's enrolled interval, so the restart case comes from recovered evidence. #1108's branch restarted twice and #1080's once. Each restart starts a new session file in the same transcript folder, and the script read all of them: 3 sessions for #1108 and 2 for #1080. Since the label stays on the issue, a restart while enrolled doesn't change what is selected.

A recovery is labeled as one. `--recover START END` measures an interval chosen afterward, and the summary's Mode line says `recovery` and marks the interval `[agent]`. That keeps prospective and recovered summaries apart, and work done before enrollment never counts toward a prospective measurement.

#### 5. Unknown usage is named, with the reason

The script reports three kinds of unknown:

1. **Codex reviewers.** #1080's, #1108's, and #1042's branches each had 16 Codex slots across their 8 runs. Codex runs outside Claude Code, so its usage isn't in these transcripts. A Claude subagent standing in for a Codex slot is counted under review.
2. **A branch with no transcripts.** On this machine, 68 branches have review records and no transcript folder, and no transcript is older than 2026-12-04T13:23Z. `cleanupPeriodDays` isn't set, so Claude Code's documented default of 30 days should apply, and what removed them is unknown. For #947's branch, the script reports all Claude Code usage as unknown and still counts its 28 Codex slots from the review records.
3. **Reviews wfctl didn't record as runs.** #1065's branch ran its plan and pre-code testing reviews as subagents and no code review group, since #1111 had used the issue's round cap. wfctl records only code review groups as review runs. The script reports the mismatch, and says that fixes after those reviews count as implementation.

Claude Code also keeps its own running tally in each session's `cost-state` record. It differs from the transcript count by 1 - 5% in both directions, and #1120's summary found `claude-haiku-5-5` calls in the tally that no transcript holds. The two are different measures, so the script never adds them together.

The missing transcripts change when extraction has to run. If the branch waits for the monthly retrospective, the evidence may be gone, so an enrolled branch extracts at pre-open.

#### 6. The stage split is a rule, not a measurement

The token counts are what the host recorded. The stage each message falls in is the script's classification, and the summary says so. The rules are in the script's docstring, and they apply in this order:

1. A reviewer subagent is review.
2. A message that runs `wfctl verify`, `wfctl pre-open`, `wfctl arch check`, pytest, ruff, or mypy is verification.
3. After the first review run, an edit or a commit is correction, and so is any other subagent's work. The coordinating agent's other messages are review.
4. Before the first review run, the pipeline step wfctl last recorded decides between planning and implementation.

We chose shared rules over the hand-written stage boundaries in #1065's, #1042's, and #1108's scripts. Hand-written boundaries describe one branch well, but each branch draws them differently, so no two summaries can be compared. #1080's script stayed local because it held private paths, so its numbers can't be rerun either.

The rules have three known limits:

1. **wfctl records a step when it's asked, not when work moves.** #1080's branch recorded `brainstorm` at its first start and `implement` only after its review, so its drafting counts as planning.
2. **Verification counts only the message that runs the command.** The reasoning before it and the reading of its output fall in the surrounding stage.
3. **Human effort isn't extracted.** #1120's summary counted typed user turns from the transcripts, and the next script revision can take that rule from it.

#### 7. Collection costs one command per enrolled branch

The script read each branch in 0.01 - 0.29 s. An enrolled branch runs it once at pre-open, and again if work continues after that, so the agent's cost is one command and its output file. That is well under the pilot's budget of 5 minutes and about 10 lines per note, and a branch that isn't enrolled pays nothing.

Building and checking the method took this session, which isn't a recurring cost. The recurring cost of the status quo shows in the recovery sample: the agent on each of the four PRs wrote its own extraction script for the same question. Three of them stored theirs, between 103 and 134 lines each, and #1080's stayed local.

#### 8. The recovery sample

These are recoveries, from each worktree's first event to 2026-12-10T00:59Z, and nobody enrolled the branches beforehand. The table shows output tokens, and the full summaries hold input, cache writes, and cache reads by stage. Each was extracted with `1062-measure.py`, and the raw transcripts stay on this machine.

| PR | Coordinator output | Subagent output | Review runs (security, code) | Commits after the first review run | Active minutes | Restarts |
| --- | --- | --- | --- | --- | --- | --- |
| #1114 | 150,752 | 86,059 | none recorded | unknown, 4 commits in all | 46.4 | 0 |
| #1115 | 83,436 | 248,451 | 4, 4 | 6 of 7 | 37.0 | 1 |
| #1117 | 174,250 | 160,141 | 4, 4 | 5 of 8 | 45.0 | 2 |
| #1120 | 121,274 | 179,837 | 4, 4 | 4 of 6 | 46.4 | 1 |

Active minutes count the gaps of up to 5 minutes between messages, so time spent waiting on the user isn't included.

The handoff asked to message each PR's agent and ask it to keep its measurements. By the time this session reached them, the agents on #1114, #1115, #1117, and #1120 had already stored summaries on `specs-trunk`, and every transcript was still on this machine. So no message was sent.

#### 9. Issues and PRs point at the convention, and neither repeats it

1. **`writing-an-issue`.** An ordinary issue says nothing about measurement, since the label selects it. A research issue still states its own experiment criteria, and it can ask the maintainer for the label instead of describing how to measure. The skill needs one sentence saying so, under #1057.
2. **`opening-a-change`.** If the issue has the label, the PR body links the branch's `measurement.md` on `specs-trunk`. Without it, the PR follows the existing process. #1109 is rewriting the PR body around value and evidence, so this sentence goes to #1109 and isn't edited here.
3. **The convention.** `1062-convention.md` gets a short section on the label, the command to run at pre-open, and where the summary goes. That keeps the instructions in one place both skills can link to.

### Recommendation

The smallest design that meets the acceptance list is the label and the script, with no change to wfctl:

1. The maintainer adds `measure` to an issue to measure its branches, and removes it to stop.
2. When the issue has the label, the agent runs `1062-measure.py <branch> --out <spec folder>/measurement.md` at pre-open, and `wfctl store specs` keeps the summary.
3. The convention, `writing-an-issue`, and `opening-a-change` each get one sentence, as finding 9 describes.

If the method outlives the pilot or spreads to another repository, the next step is a `wfctl measure` command that reads the selection through the tracker backend. It would come with tests over fixture transcripts covering repeated records, forked copies, synthetic records, and missing usage. That is a new command and a persisted contract, so it needs its own issue and the maintainer's approval, and this evaluation doesn't build it.

The maintainer decides under row L. Until then, the `measure` label exists on GitHub with no issue carrying it, and the script stays here as the pilot's tool.
