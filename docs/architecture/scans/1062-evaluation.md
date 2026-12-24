# Evaluation scan for #1062

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It runs the bounded pilot #1062 describes: participating branches record method identity, run trigger, and reviewer composition at review steps they were going to run anyway, and two retrospectives decide whether each field is worth keeping. The convention they follow is [`1062-convention.md`](1062-convention.md), and its fields come from finding 9 of [`1055-evaluation.md`](1055-evaluation.md). The first retrospective is under "Session 2026-12-24, first retrospective", which opens with what we should change. The coverage rows below were written at setup, before any branch recorded a note, and updated as this branch's own review produced findings. They split the six acceptance criteria in #1062 and the three the maintainer added into the questions they ask.

Nothing here changes a skill, a command, a gate, a review cap, an approval rule, or wfctl's retention policy. With the maintainer's approval, the 2026-12-23 session changed two of their personal settings: how long Claude Code keeps transcripts, and the reply settings, which were restored. The pilot's proposals go to #1039 and #1057 once both retrospectives are done, and the maintainer accepts or rejects them there.

## Session 2026-12-08

- Verdict: inconclusive
- Scope: setup, and this branch's own code review. The `/plan-review` command and its input check, the test plan's contract for planning files, wfctl's code that lists a spec folder's files, `wfctl store specs`, the install manifest, and code review's `run.json` and review events, all on `main` at `60a3fbb7`. The maintainer's [comment on #1062](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7520659384) and the [methodology review on PR #1060](https://github.com/aamarin/wfctl/pull/1060#issuecomment-7520649761). This branch's security and code runs, from their `run.json` files and reports in the state directory.
- Ran against: this branch's own code-review entries in its `pilot-1062.md`, one for each of its review runs. The pilot starts at `c6df6f4f`, the commit that added `1062-convention.md`.
- Detail: this branch ran no pipeline step, so everything the pilot establishes is in this file.

The verdict is `inconclusive` because no other worktree had recorded a note when this session ended. This branch settled where the note goes, committed the convention, and wrote notes for its own review runs. Notes from other worktrees arrived later, and the first retrospective updated rows D to H on 2026-12-24. Rows I and J still need the second retrospective.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Where the note lives, and that writing it changes no input a review hashes | Resolved (finding 1) |
| B | The convention is committed, and its commit marks the pilot start and method revision | Resolved (finding 2) |
| C | The maintainer accepts the pilot scope and the cohort, recorded on #1062 | Resolved: approved in the `main` session on 2026-12-08, and recorded on #1062 in [this comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7533563550), which an agent posted on the maintainer's instruction |
| D | A current worktree and a new one each use the convention at their next review step, with no extra review run and no approval change | Resolved: notes came back from #1057, #1079, #1088, and #1370, with no extra review run for them. #1370 started after the convention merged |
| E | At least one code-review entry exists in cycle 1 | Resolved for this branch: one entry for each of its own security and code runs (finding 5). Other worktrees wrote theirs too, as row D says |
| F | A sample shows method identity, trigger, reviewer context, and feedback links can be recovered from kept records, with each `unknown` and its reason stated | Resolved, with a limit: nearly every entry has the first three. #1370's notes link no feedback |
| G | `1055-extraction.py` reads the notes, with its input commit and expected output stated | Not done: two readers read the 33 notes by hand, so sorting the runs doesn't rerun from a script |
| H | Retrospective 1 reruns from the script over frozen evidence, separates legitimate re-review from unnecessary iteration, and compares cost with value | Resolved, with a limit: defect origins rerun from `1088-extraction.py` over frozen evidence. Separating the repeat runs is one reader's judgment |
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

## Session 2026-12-10, shared extractor

- Verdict: satisfied
- Scope: #1114's updated baseline on `specs-trunk` at `1118e52a`, with its `metrics-extract.py` (version `1065-2`) and `metrics-data.json`. The earlier approaches it builds on: `tok3.py` from #1101 and #1115's `metrics.md`, whose script stayed local. Every Claude Code transcript on the maintainer's machine, read on 2026-12-10, and the evaluations on `main` and the summaries on `specs-trunk` that cite a subagent's token figure.
- Ran against: `1062-measure.py` version 2, run as a recovery over #1114's and #1115's branches, and on this branch while it carries the `measure` label.
- Detail: the corrections went to #1038 in [this comment](https://github.com/aamarin/wfctl/issues/1038#issuecomment-7572248205), and the install record is #1125.

The maintainer asked for one extractor that every worktree uses, rather than a new script per branch, with a record format that doesn't depend on Claude Code. This session merges #1114's additions into `1062-measure.py`, checks #1114's finding about subagent totals, and measures what the first version left out: compaction, the skills in use, people's time, and the cost of measuring. The verdict is `satisfied` because each row ran and gave the expected result. Row D's remaining part is #1125, and the previous session's row L is still open.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | #1114's updated baseline, script, and data are read beside #1101's and #1115's approaches | Resolved (finding 1) |
| B | A subagent's reported token total is checked against its transcript, and the documents that relied on it are found and sent to #1038 | Resolved (finding 2) |
| C | Compaction usage is counted | Resolved (finding 3) |
| D | The skill bundle in use before a reinstall is kept | Reported, not kept (finding 4). Keeping it is #1125 |
| E | Prompts from people, waiting time, and agent time are kept apart, and a person's active effort isn't estimated | Resolved (finding 5) |
| F | The cost of measuring is counted on its own | Resolved, with the limit in finding 6 |
| G | Extraction makes no model call and gives the same result twice | Resolved (finding 7) |
| H | One extractor serves every worktree, through a record format another agent's reader can write | Resolved (finding 7) |
| I | No change to review caps, approval authority, or private evidence exposure | Clear: this session changes the script and this file, and the records hold counts and flags only |
| J | A session restart while enabled, on this branch's own interval | Resolved (finding 8) |

### Findings

#### 1. #1114's script adds four readers, and its stage boundaries only fit one branch

`metrics-extract.py` version `1065-2` derives from `tok3.py` and counts calls the same way `1062-measure.py` does, once per message ID. It adds four things version 1 of this script didn't read:

1. The compaction call's usage, from the session's `subagents/model-calls/*.record` files.
2. Claude Code's token figure for each finished subagent, from the notification the coordinator receives.
3. Each prompt, whether the restart hook sent it, and the wait before it.
4. The install lines and the Claude Code version from the transcripts.

Its stages after 21:57Z come from seven timestamps written into the script for that branch. We didn't keep that part, because no other branch can use those timestamps, and finding 6 of the previous session already chose shared rules for the same reason. Version 2 of `1062-measure.py` takes the four readers and keeps its own stage rules. #1042's and #1108's scripts derive from the same two sources and add nothing the merge lacks.

Over #1114's branch from 20:46:48Z to 01:31:00Z, version 2 counts 458 calls, of which 110 are subagent calls, and one compaction with 6,088 output tokens. That matches #1114's tables for the subagents and the compaction exactly. The coordinator count is 6 lower than #1114's, from calls just after 01:31:00Z, which #1114's last row includes. Over #1115's branch from 21:19:48Z to 01:19:37Z, version 2 gives the same totals as #1115's `metrics.md` to the token: 759 calls, 331,887 output tokens, and 75,827,445 cache reads, with 1h 05m 21s waiting on the maintainer.

#### 2. A subagent's reported total is its last call, and six documents read it as usage

When a subagent finishes, Claude Code reports a token figure for it. #1114 found that the figure equals the token count of the subagent's last call. This session checked every notification on the machine: all 2,196 equal the last call exactly, and none equals the sum of the subagent's calls. The figure is the size of the subagent's final context plus its reply, so it understates usage by a factor of 4 - 18 in the cases checked.

Six documents read it as usage:

1. **#881's evaluation, finding 3.** It says the plan-first method used at most 1.5 times the current method's tokens. Counted from the transcripts, plan-first used 87,715 output tokens and 5,265,086 in all, and the current method 32,125 and 1,730,105. That's about 2.7 times the output and 3.0 times all tokens. This changes a conclusion, not only a number.
2. **#1101's `metrics.md`.** Security and code run 5 are reported as 515,352 tokens. Not recomputed yet.
3. **#1115's `metrics.md`.** Its 25 subagents are reported as 2,296,974 tokens, and they used 42,466,935.
4. **#1040's evaluation.** It cites #696's 67,000 - 70,000 tokens per code reviewer, probably the same figure.
5. **#1079's and #150's evaluations.** Each says a subagent "used" the figure. #150's transcripts are gone, so its usage stays unknown.

#1088's evaluation and #1114's and #1120's baselines count from transcripts and need no change. #1038 owns the comparisons that would use these numbers, so the list went there, and #1038 decides how each document is corrected. Version 2 prints the figure as final context size beside the counted usage and never adds the two.

#### 3. Compaction usage is recorded from 2026-12-08 on

Claude Code writes a compaction call's usage to the session's model-call records. On this machine, those records start at 2026-12-08T01:50Z and hold 201 compactions. The transcripts hold 538 compaction summaries from 2026-12-04 on, so most older compactions have no recorded usage. Version 2 counts a recorded compaction in its own row. It reports a compaction with only a summary as unknown usage, and matches the two records of one compaction when they fall within a minute of each other in the same session.

#### 4. The skills in use before a reinstall are lost, and the summary says so

`install-skills` overwrites `.wf-skills-manifest.json` on every install, and the install output prints the version and where the skills came from, but not the content hash. Version 2 reads the manifest and lists every install the transcripts show in the interval. When the manifest's install time falls inside the interval, it reports the hash of the earlier bundle as unknown. On #1114's branch, it lists the 20:49Z and 01:22Z installs, both from the working copy, and reports the earlier bundle's hash as unknown.

Keeping the earlier hash needs wfctl to record each install where a later one can't overwrite it. That's a code change, so it is #1125, not part of this evaluation.

#### 5. People's prompts, waiting, and agent time are counted apart

Claude Code marks a typed prompt with `origin.kind` set to `human`, and a message from another session with a `body` in its origin. Version 2 sorts each turn's opening message by sender:

1. **Person.** A typed prompt, unless it arrived within 3 seconds of wfctl's restart hook typing into the pane.
2. **Hook.** The restart hook's prompts, and the auto-continue hook's "Stop hook feedback" messages.
3. **Agent.** A message another session sent.

Records written before Claude Code recorded an origin are sorted by their shape, and the summary says how many were.

It then reports three times:

1. **Agent time** runs from each prompt to the coordinator's last call before the next prompt. It includes tool runs and permission prompts.
2. **Waiting on the person** runs from the agent's last message to the person's next prompt. It includes the time the person spent reading.
3. **Idle until a hook** is the waiting before a hook's prompt, when nobody was at the prompt.

On #1114's branch, that's 22 prompts from the person and 4 from hooks, 56m 19s of agent time on the delivery, and 3h 40m 14s waiting on the person over 17 of the 22 prompts. The other 5 each opened a session, so no earlier message marks when the wait began.

No log records when a person was reading or working, so a person's active effort stays unknown. Waiting time is an upper bound on it, and the summary says so. This replaces version 1's active minutes, which counted every gap of up to 5 minutes as active and didn't say whose time it was.

#### 6. The cost of measuring has its own row, counted by turn

A coordinator turn that runs the extractor, or one of the per-branch scripts written before it, is a measurement turn. Its calls are left out of the delivery stages and reported in their own row, and the summary prints how long the script itself ran. On #1114's branch, 61 calls fall in measurement turns, against the 82 that #1114 counted by hand across its three measurement rows. The difference comes from turns that wrote or stored the summary without running a script.

The script can't split a turn, so a turn that also did other work counts as measurement in full. This session's own turn built the extractor and ran it in the same turn, so this branch's summary counts that work as measurement. An enrolled branch runs the script at pre-open in a turn of its own, which keeps the row exact.

#### 7. One extractor and one record format

Version 2 has two layers:

1. **A reader** turns one agent's logs into measurement records, one JSON object per line. Each record is a model call, a prompt, a compaction, a subagent's final context size, an install, or the agent's version. A record holds counts, timestamps, and flags, such as whether a call ran a verify or a commit, and no message text, command, path, or subagent description.
2. **The summary** reads only those records and wfctl's event log.

Claude Code's reader is the only one today. Another agent needs a reader that writes the same records, and `--from-records` summarizes them with no change to the summary. `--records` writes the Claude Code reader's output, and its header line names the format and counts what the reader skipped.

The script makes no model call. Three runs over #1114's branch gave the same summary and the same digest: one from the transcripts, one that also wrote the records, and one from the records file. The extraction took 0.36 s.

Every worktree runs the same script by branch name, so no branch needs its own copy. The previous session's finding 7 counted the per-branch scripts this replaces: four PRs, three stored scripts of 103 - 150 lines each, and one kept local.

#### 8. Two restarts fell inside this branch's enrolled interval

This closes the gap the previous session left in its row E, where the restart case came from recovered evidence only. The label went on at 01:31:55Z, and wfctl restarted the agent's session at 01:35 and again at 01:58. Both new sessions saw `labels: measure` in the report `/start-session` prints.

The extraction read all 3 session files and reported 2 restarts. After the label came off, it closed the interval at 02:28:07Z with 117 calls, 26 on delivery and 91 in measurement turns. The measurement row includes the turns that built the extractor (finding 6), so it isn't the cost of collecting.

The stored `measurement.md` is the run from 02:24, taken while the interval was still open.

The run also found a limit in `--out`. If the spec folder is its own checkout, the worktree guard refuses a script that writes there. Write the summary outside the spec folder, then copy it in with `cp`.

### Recommendation

The previous session's recommendation stands, with version 2 of the script in place of version 1. An enrolled branch runs `1062-measure.py <branch> --out <file>` at pre-open, in a turn of its own, and copies the file into its spec folder as `measurement.md`. #1038 decides how the six documents in finding 2 are corrected, and the script can recompute #1101's rows when it does. #1125 keeps the skill bundle's hash across reinstalls. Until #1125 lands, the summary reports that hash as unknown whenever a reinstall falls inside the interval.

## Session 2026-12-23, measurement gaps

- Verdict: inconclusive
- Scope: what wfctl measures today, which evidence is being lost, and the smallest changes that close the gaps. It covers the merged PRs since 2026-12-04, their stored measurements on `specs-trunk`, the local Claude Code and Codex logs, and #1370 as the active case. Later the same day, it grew to cover whether that evidence can judge #1155's enhancements, an independent challenge, and a rated sample of applied fixes.
- Ran against: `main` at `b57892d5`, read on 2026-12-23. The numbered findings were read between 15:29Z and 15:33Z, and the later parts after that, up to 22:20Z. Some counts were corrected on 2026-12-24 during this branch's review. The limits in finding 1, the measurement policy, and #1088's open work were added later that day. No other worktree was changed, and no other branch's review or paid controlled run was started. The later parts used one agent as a challenger and two as raters.
- Detail: the evidence behind the private figures stays in local logs. This section holds counts, conclusions, and short paraphrases, with no quoted messages.

The verdict is `inconclusive` because we can measure what a delivery cost, but we can't yet say which methodology change caused a difference. Each numbered finding says whether it was observed or is an agent's judgment, and names what is unknown.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | What is measured today | Resolved (finding 1) |
| B | What evidence is being lost | Resolved (findings 2 - 5) |
| C | Whether #1370 can serve as the prospective case | Resolved, with a limit (finding 6) |
| D | The smallest changes that close the gaps | Resolved: the maintainer approved them on 2026-12-23, as recorded under "Decision and method" |
| E | Which methodology changes speed up delivery | Outstanding: needs comparable deliveries |
| F | Whether the evidence can judge each of #1155's enhancements | Resolved, with a limit: it can show one that isn't working, not one that made delivery faster |
| G | An independent challenge of that assessment | Resolved: its corrections are in the text |
| H | Whether the fixes agents applied were needed | Resolved, with a limit: 36 findings, rated by two agents on one model |
| I | A baseline for #1346 before its guidance changes | Resolved: frozen at 16:32Z |
| J | No change to review caps, approval authority, or private evidence exposure | Clear: in the repository, this session changes only this file and adds a release note. It read private deliveries with the maintainer's permission, and names none of them |

Rows A to E were written at the start. Rows F to J were added as the session grew.

### Findings

#### 1. wfctl already records most of the cost and review facts

Observed. `wfctl measure` records tokens by model and stage, agent time, waiting time, restarts, review rounds, findings and their dispositions, sign-offs, and the hash of each installed skill bundle. 35 of the 84 non-release PRs merged since 2026-12-04 have a stored measurement in wfctl's current format. The other 49 don't, and for 43 of those the transcripts are still on this machine.

This section counts only the current format, so its counts of measured deliveries can be rerun from one kind of file. Each file is matched to its PR by the branch it records, since two PRs can share a spec folder. A few of the 49, such as PRs #1134, #1164, and #1165, have a summary that an earlier script wrote.

Totals taken from the stored measurements, such as prompts, review entries, and decisions, cover 36 branches: the 35 merged ones, and #1370, which hasn't merged.

No second mechanism is needed. Since #1287, removing a worktree measures its branch before the specs are stored, whether or not the issue has the `measure` label. This doesn't cover every delivery. A delivery can still end with no final measurement, or an incomplete one:

| When | What happens | What to do |
| --- | --- | --- |
| The spec folder is inside the worktree | `workmux remove` skips the measurement and prints the two commands that keep one | Before the removal, run `wfctl measure <branch>`, then `wfctl store specs --overwrite` |
| wfctl finds no spec folder for the branch | `workmux remove` measures nothing and says only that there's no spec folder | After the removal, run `wfctl measure <branch>` from the `main` checkout |
| The measurement fails | `workmux remove` prints a warning and goes ahead, so only an earlier measurement is kept, if there is one | After the removal, run `wfctl measure <branch>` from the `main` checkout |
| The issue once had the `measure` label | Only the time the label was on is counted, plus any range someone recovered earlier. #1062 had the label for 56 minutes on 2026-12-10, before this branch made any calls, so this session was measured only through `--recover` | Run `wfctl measure <branch> --recover START END` with the delivery's start and end times. Work after `END` isn't counted, so run it again with a later end time if work continues |
| The installed wfctl is older than #1287, or the repository's `pre_remove` hook doesn't run wfctl's | Nothing is measured. No release includes #1287 yet, so this applies to every wfctl installed from a release | After the removal, run `wfctl measure <branch>` from the `main` checkout |

`wfctl cleanup --remove` is stricter. It keeps the worktree if the measurement fails or doesn't reach the spec store's remote.

Measuring after a removal works only under two conditions. The branch's transcripts must still be on the machine (finding 2), and wfctl must be able to find them. It looks in a folder named after the branch, beside each worktree that still exists. If no other worktree is left in the removed one's parent folder, or the removed folder had a different name, wfctl leaves the transcripts out. A count of output tokens doesn't show that the recovery worked, even when it isn't 0 or has gone up. When an earlier measurement exists, wfctl keeps its calls and doesn't say that the later transcripts are missing. Check two things instead:

1. The branch's transcripts are still there. They're in the folder under `~/.claude/projects/` whose name is the worktree's path with each character other than a letter, digit, or hyphen replaced by a hyphen.
2. The counted calls cover the delivery. In the measurement's `measurement-records.jsonl`, compare the earliest and latest `ts` on the lines with `"kind": "call"` with when the delivery started and ended. A gap in the middle still wouldn't show, so if the delivery had several sessions, check that each one has calls.

We checked recovery on 2026-12-24 with `988-late-test-plan-case-escalation`, whose worktree is gone, and got the same 214,536 output tokens as the table under "A small historical baseline is enough". The recovered measurement stays on the machine, because `wfctl store specs` stores only the current branch's folder.

#### 2. Claude Code deletes the transcripts after 30 days

Observed. `cleanupPeriodDays` isn't set, and Claude Code's documentation gives a default of 30 days. The oldest transcripts date from 2026-12-04, so the first ones become eligible for deletion around 2027-01-03.

This matters most for judgment and communication. A stored measurement keeps the time of each prompt but not its text, so nobody can tell a correction from an approval once the transcript is gone.

#### 3. The prompt count overstates maintainer effort

Observed. The `prompts` figure includes hooks, task notifications, and the session commands that a restart types into the pane. A script sorted the prompts that Claude Code marks as human by their opening text:

| Branch | `prompts` in the summary | Typed, pasted, or relayed messages |
| --- | ---: | ---: |
| 1298-finding-judgment | 180 | 64 |
| 1038-delivery-measurements | 186 | 80 |
| 1181-decision-communication | 134 | 76 |
| 1304-history-selection | 119 | 45 |

The right-hand column still mixes approvals, corrections, and clarification requests. The maintainer's active time is unknown, since no log records it.

#### 4. Regressions caused by corrections are known for a third of the reviews

Observed. 179 of the 567 review entries in the stored measurements say how many findings an earlier fix caused. The rest read `unavailable`, which includes first reviews, where no earlier fix exists. Where a count exists, the reviewer or the author assigned it, so it is an agent judgment.

Codex usage is also missing from the summaries, although 401 of the 562 local Codex logs hold token totals. How long Codex keeps those logs is unknown.

#### 5. Personal settings can change with no record

Observed. wfctl records its own skill bundle but not the user's personal skills, hooks, or model settings. #1181's observation window depends on a change to the personal reply settings made at 2026-12-23T01:25Z. The files were rewritten at 14:37Z the same day, after a machine restart, and they now match the copies saved before that change. The removed reply-length hook ran again at 15:00Z.

As a result, the window's new settings ended by 14:37Z. What rewrote the files wasn't known at this point. "Decision and method" below gives the cause.

#### 6. #1370 is no longer an unprompted case

Observed. At 15:13Z, the maintainer directed #1370's agent to separate material corrections from optional ones and to keep the fixes small. At 15:28Z, the maintainer told it which behaviors were being evaluated. Its independent judgment can be assessed only from what it recommended before 15:13Z.

In that period, the agent recommended fixing all 11 plan review findings, four of them minor, and didn't say what would make a further review unnecessary. After the maintainer's direction, it advised against a third review. The agent has since recorded this comparison itself. That record is its own judgment and needs an independent check.

#1370 is still useful for cost, review yield, and regressions caused by corrections.

### Recommendation

These changes add no gate, review round, or wfctl code:

1. **Keep transcripts for 90 days.** Set `cleanupPeriodDays` to 90 in the user's Claude Code settings. The logs grew to 9.1 GB in 19 days, so 90 days needs about 43 GB, and the disk has 147 GB free.
2. **Read decisions at feature completion.** This workstream reads each pilot delivery's transcript once, after it merges. It records the agent's recommendation before each intervention, sorts the maintainer's messages, and adds Codex usage. The quotes stay local.
3. **Record personal settings beside each case.** At the same time, note the hash of the personal reply skill, its hooks, and the settings file. This shows when a comparison spans a change.
4. **Don't tell the agents being evaluated.** An agent that knows the criteria can't show independent judgment. Once this file merges, every new worktree has it, including those of the pilot deliveries that haven't started. For each case, we record whether the agent opened this file, and we don't count its judgment as independent if it did.

The proposed pilot has four parts:

1. #1370, for cost and review yield, with its judgment evidence limited to the period before 15:13Z.
2. #1181's next worktree, for communication, because it opens after this method is set.
3. #1371, compared with #1304, since it tries a different way to correct the same report.
4. One active feature delivery in a private repository, because feature delivery is the business priority. Its evidence stays private.

The 43 unmeasured deliveries don't need to be measured now. With the transcripts kept, one can be measured when a comparison needs it. A change to how wfctl counts prompts or reads Codex logs waits until the pilot shows that the manual reading is worth automating.

### Decision and method, 2026-12-23

On 2026-12-23, the maintainer approved three things: keeping transcripts for 90 days, restoring the reply settings, and the four-delivery pilot. The transcripts stay on this machine, and the private delivery's evidence and findings stay private. The four deliveries validate the measurement method. They can't show that the methodology caused a speedup.

**Settings.** Transcript retention is set to 90 days, and no project setting overrides it. The intended reply settings were restored at 16:25Z from the log of the original edit, and the result matches that log exactly. Finding 5's cause is now known: the machine's boot script reruns a personal installer that copies older versions over them. It will happen again at the next boot unless the installer's copy changes.

**Reading the maintainer's messages.** Each message gets one primary class. When two apply, the note names the second.

| Class | What it covers |
| --- | --- |
| Decision | A business or engineering choice that belongs to the maintainer, including a required approval |
| Judgment correction | The agent had the evidence and recommended the wrong thing, or left out a consequence it should have weighed |
| Communication clarification | The agent had worked it out, and its reply didn't say so |
| Administrative | Work caused by the workflow or tooling, such as a lost session, a relayed message, or a refused command |
| Automatic | A hook, a notification, or a restart command |

A message whose class the evidence doesn't settle is marked unknown. Counts are never read as active time. A waiting period is reported only as an upper bound.

**Judging each recommendation.** Every pilot case compares the recommendation with the evidence the agent had, the consequence of not acting, and the effort. The outcome is recorded separately, so a good result doesn't change how the original recommendation is judged.

**#1370.** Finding 6 doesn't show that recommending all 11 fixes was wrong. At the time, the agent's records marked 10 of the 11 as material. Whether the fixes were worth their effort is settled once the code and tests exist. The evidence from before the maintainer's direction is now frozen in local storage, including the first version of the plan. The first version of the test plan couldn't be recovered whole.

**#1371 against #1304.** Compare the number of correction cycles and the new material defects each one introduced. #1371 starts with four known defects, a decision table, and a stopping rule, while #1304 started from an open research question. A lower count alone doesn't show that the method is better.

**Protocols reused.** Defect origins follow the procedure and rubric in [`1088-evaluation.md`](1088-evaluation.md), including its blinded challenger. #1181 owns the communication window, #1346 the guidance on the next action, and #1043 what is learned from interventions. This pilot gives each of them evidence and doesn't write another protocol.

#### Which work is measured, and which is published

The original requirement and the current policy are different, and the second doesn't reinterpret the first:

1. **Original requirement.** #1062 made measurement opt-in on 2026-12-09. It's off by default, and the maintainer selects the work to measure. #1143 kept that rule.
2. **What wfctl does now.** Since #1287, removing a worktree measures its branch, selected or not, and stores the result with the specs. The agent accepted that design (`removal-hook-measures-branch.md`) under auto-approve, with no person asked, and the record doesn't mention the opt-in rule. In this repository the spec store is public, so storing a measurement publishes the time of every prompt the maintainer sent.
3. **New policy.** On 2026-12-24, the maintainer decided that wfctl measures every branch locally and publishes only the measurements of selected work.

#1384 tracks the new policy. A removal already measures branches nobody selected, but publishing only selected work isn't built yet. Until it ships, a removal still publishes the measurement of work nobody selected.

#### A small historical baseline is enough

Observed. Five of the 43 unmeasured deliveries were measured into local storage, without changing their spec folders. They merged before the shared correction method (#1167) and range from a small change to a large one:

| Branch | Lines added | Output tokens | Review group runs | Agent time |
| --- | ---: | ---: | ---: | ---: |
| 878-pre-code-testing-review | 3,988 | 4,121,128 | 56 | 498 min |
| 880-isolated-mutation-design | 6,549 | 2,582,361 | 24 | 470 min |
| 988-late-test-plan-case-escalation | 203 | 214,536 | 6 | 25 min |
| 1009-stop-hook-next-step | 2,639 | 769,868 | 1 | 149 min |
| 266-tracker-file-refresh | 2,000 | 688,411 | 4 | 181 min |

Agent judgment. They're usable baselines for tokens, agent time, and review runs. They can't serve as a baseline for regressions caused by corrections, since wfctl reports that figure as unavailable for all five. #1088 already attributed a sample of findings for three of them. Measuring the other 38 would add more cost figures and wouldn't close that gap, so we don't recommend it.

These are all wfctl changes. They say nothing about whether product delivery got faster.

#### What is still open in #1062

Items 1, 3, and 4 are settled under "Session 2026-12-24, first retrospective". The rest is still open.

1. The first retrospective cycle is still in progress, and its extraction reproduces the committed digest. The maintainer settled the scoring questions and the recommendation in [`1088-evaluation.md`](1088-evaluation.md) (findings 3 and 8) on 2026-12-24. Those answers haven't been applied to this cycle's results yet:
   1. A problem the author finds in their own walkthrough doesn't count as review feedback.
   2. An incomplete fix is recorded separately from a defect that a fix introduced.
   3. The script stays as it is, and the checkpoint moves to the private state repository. Nothing more is built unless the second retrospective takes more than one session.
2. #1088 closed on 2026-12-11 with its remaining acceptance criteria deferred, not met. That work stays under #1062. It includes #1030's code runs 23 - 27 and security runs 1 - 29, which have no ledger, the disputed origin of finding F23, and the checks #1088 lists before a second cycle.
3. #1088's second write-up, on two correction cycles, was never merged. It's at `c2c7a0cc` on the `1088-correction-cycle-retro` branch, with a later checkpoint and one unresolved finding, C-009. Its rubric v2 already records an incomplete fix separately, but it still counts the author's own walkthrough as review feedback. The follow-up has to bring this write-up in, and use its checkpoint rather than the older one on `main`.
4. The 33 pilot notes from #1057, #1079, #1088, and #1370 haven't been reconciled with this file's conclusions.
5. The second retrospective is due on 2027-01-09. It needs an independent challenge and the pilot deliveries' results.
6. The decision to adopt, revise, or drop each field of the convention follows the second retrospective.

### Can the evidence judge #1155's enhancements? 2026-12-23

The maintainer paused the pilot and asked for this first. They read it and resumed the pilot the same day.

**Answer.** The evidence is enough to spot an enhancement that isn't working, and to choose what to look at next. It isn't enough to say that any one enhancement made delivery faster. Three things prevent that, and more telemetry fixes none of them:

1. The enhancements reached the branches together. Work on 14 of the issues in the table below merged between 2026-12-14 and 2026-12-22, often several a day.
2. Almost every measured delivery is from after that point, so the "before" side is nearly empty.
3. Almost all of the evidence is about wfctl's own changes, and the goal is product delivery.

#### What each kind of evidence can show

| Question | Collected now | Recoverable from kept records | Not available |
| --- | --- | --- | --- |
| Human intervention | Who sent each prompt: a person, a hook, or a background task | Why the person stepped in, by reading the transcript | Active minutes |
| Independent judgment | The questions the agent asked (580 events on 18 branches since 2026-12-16, some of them repeats) | What it recommended before any direction, rated by someone other than its author | Whether an unasked question was considered |
| Unnecessary iterations | Review runs for nearly every merged PR | Whether a run changed the outcome, by reading its findings | What would have happened without the run |
| Defects caused by corrections | A count on 179 of 567 review entries, and no finding yet with an origin | Attribution of a sample, using #1088's procedure | Attribution where the round's findings were never recorded |
| Delivery effort | Tokens, agent time, waiting time, and restarts for 35 of 84 deliveries | The same for 43 more while their transcripts last | The maintainer's effort |
| Engineering quality | Findings by severity and disposition | Defects found after merge, using #871's catalog method | Defects nobody has found yet |

#### Sender attribution already separates people from automation

Observed. Every stored prompt already carries its sender. Across the 36 branches, 2,496 of 3,491 prompts are marked as a person's, 321 as a hook's, and 674 as a background task's. `wfctl measure` reports only the total.

The person group still includes the commands wfctl types into the pane when it restarts a session. Across 82 branches' transcripts, 1,408 of 4,500 person prompts (31%) fall within two minutes of a logged restart, nearly all of them `/end-session restart`, `/clear`, or `/start-session`, and typically within a second. The event log keeps the exact text it sent, so these can be removed without new instrumentation. The waiting time figure already removes them.

What remains is still an upper bound. A message relayed from another session is typed into the same pane, so it reads as a person's, and only 99 name their source. Separating those, and sorting messages into decisions, corrections, and clarifications, takes reading.

#### Missing measurements do introduce bias

Observed, for the 84 non-release PRs merged since 2026-12-04:

1. **The gap follows the date.** Since 2026-12-15, 31 of 34 deliveries are measured. Before that, 4 of 50 are. The enhancements arrived at the same time as the measurement, so a before-and-after comparison of the measured set compares almost nothing with everything.
2. **The measured deliveries are larger,** with a median of 1,921 added lines against 677. An uncorrected comparison would make recent work look more expensive.
3. **Review runs don't have this gap.** The state folders keep them for 142 of the 156 PRs merged since 2026-10-24, including 46 of the 49 unmeasured ones since 2026-12-04. This is the one long baseline we have.

| Merged | PRs with code runs | Median code runs | Same, for PRs of 2,000 lines or more |
| --- | ---: | ---: | ---: |
| Oct 24 - Nov 30 | 56 | 3 | 3 (14 PRs) |
| Dec 1 - 13 | 48 | 5 | 8 (18 PRs) |
| Dec 14 - 18 | 25 | 4 | 5 (11 PRs) |
| Dec 19 - 23 | 13 | 4 | 9 (6 PRs) |

Agent judgment. Large changes don't show fewer review runs after the enhancements. The last row is six PRs, and the round limits and reviewer rules changed in the same period, so this isn't evidence of harm either.

#### Each enhancement

"Protect" names what must not get worse. In every row that includes required reviews, sign-off authority, and security findings. Unless a row says otherwise, the baseline is the review-run history above.

| Enhancement | Problem | Improvement we should see | Baseline and its reliability | Still needed | Protect | Keep, revise, or remove |
| --- | --- | --- | --- | --- | --- | --- |
| Shared correction method and finding judgment (#1167, #1298) | Fixes cause new defects, and one rule gets patched repeatedly | Fewer material defects caused by corrections in each delivery | Weak. #1088's 17 attributed findings, plus self-reported counts on a third of reviews. #1298 merged on 2026-12-22 | The `origin` field filled in on normal deliveries | Material defects found after merge | Keep if attributed regressions fall on comparable changes. Revise if agents leave `origin` empty or repeat a failed reassessment. Remove steps that no agent's decision depended on |
| Acceptance-driven scope (#1183) | Agents fix findings the agreed work doesn't need | More findings deferred or rejected with a sound reason, and fewer runs | Fair for code and security reviews, as the challenge below shows. The 337 plan and testing decisions are 325 "applied", 9 "rejected", and 3 "deferred" | Nothing before the first deliveries that use #1298 | Missed acceptance criteria | Keep, with one revision to consider. A rated sample of applied fixes shows no clear change in how many were required. It can't show what rejecting or deferring the other findings cost, as "Were the applied fixes needed?" explains below |
| Plan review convergence and targeted re-review (#1039, #696) | Reviews repeat without settling | Fewer plan and code runs for each size of change | Good for run counts, weak for what each run contributed | Nothing for code and security, since the finding records already show it | Material defects first found in a late run | Keep if later runs still find new material defects. Shorten if they mostly repeat |
| Decision communication (#1181, #1267) | The maintainer has to ask what a request means | Fewer clarifying replies for each decision request | Fair. #1181's windows A and B, broken by the settings reversal | Window C, rated as #1181 describes | Risks and unreviewed work still stated | #1181 owns this decision |
| Rounds counted per delivery, and maintainer sign-off (#1207, #1232) | Limits reset, and agents could accept unreviewed commits | No unreviewed commit accepted without a person | Good. The event log and review notes record each one | Nothing | Authority itself | Keep. This is a safety rule, so speed doesn't decide it. Revise only if rounds are spent without finding anything |
| Session briefing, restarts, and selective context (#434, #1104, #1078) | Restarts lose context and cost the maintainer time | Fewer messages that restore context after a restart | Fair. Restarts are logged, and 31% of person prompts are the restart itself | A sample of first messages after a restart | Unfinished work and open questions carried over | Keep if few of those messages repeat known facts. Revise the ones that do |
| Judging the next iteration (#1346) | Agents recommend another round after repeated failures | The agent proposes stopping or a new approach before the maintainer asks | Frozen today, described below | #1346's own cases, and normal deliveries after it merges | Stopping too early with a material defect open | #1346 owns this decision |
| Measurement and finding records (#1143, #1159, #1038) | Decisions rested on recollection | Decisions that cite the records | Good. This assessment used them | Nothing more | Privacy, and no added work for agents | Keep, and add no fields until a decision needs one |

#### The baseline for #1346

Frozen at 2026-12-23T16:32Z, before that branch had any commit or change to guidance. The copies are in private local storage and nothing was written to its folders:

1. The findings, review, and plan-review guidance at `b57892d5`, with installed bundle `3bdf56e7e6ef`.
2. That branch's cases as they stood.
3. Transcripts of nine earlier deliveries with repeated corrections or reviews, which would otherwise expire. #1346 already keeps #1304's.
4. The review-run counts for every merged PR.

This baseline preserves the evidence and doesn't rate it. A rater who doesn't know which side of the change a case comes from should do that, using #1088's challenger step. An installed copy newer than that bundle ends the baseline for a worktree.

#### Smallest changes

Recommended:

1. **Use what's already stored.** For the pilot, derive the person, automatic, and restart counts from the kept records. If wfctl should print them, that belongs in #1340 or #1168, not a new issue.
2. **Watch `origin` before changing anything.** #1298 added it, #1340 plans to report it, and no finding carries it yet, since the only delivery measured after the merge is still in planning. An empty field is correct when no finding sits on corrected code. It's a guidance problem for #1298 only if a delivery's reviews report defects caused by fixes and still leave it empty.
3. **Group deliveries by the skills they had installed.** The December enhancements arrived through two releases and several unreleased installs, so they can't be judged as one release. Every measurement already records its installed bundle. Splitting the effects within a bundle would need paid controlled runs, which aren't approved.
4. **Compare product deliveries.** This matters more than any wfctl figure, and it needed the maintainer's permission to read past deliveries in a private project. They gave it on 2026-12-23, and the evidence stays private.
5. **Check post-merge defects in late January,** once the December changes have had at least 30 days, by extending #871's catalog. #871 found that 30 days of defects can show only a halving or a doubling, so this check can catch a serious problem and can't confirm that quality held.

Not recommended: more telemetry, a new score, required fields, or measuring the other 38 historical deliveries.

#### The independent challenge

A separate agent challenged this assessment on 2026-12-23. It started with no context from this work, read only, and recomputed the numbers from the raw records. The main conclusion held: the evidence can't show that an enhancement made delivery faster, and no new telemetry is needed. The rows above now carry its corrections. We recomputed the first two findings below ourselves.

1. **Fewer findings were deferred after #1183, not more.** The first version of this section counted only plan and testing decisions. In code reviews, deferred findings went from 79 of 348 (23%) to 14 of 174 (8%), and rejected ones from 6% to 10%. #1183 aimed for more of both. The split is by date rather than by installed version. The sample below rates whether the applied fixes were needed.
2. **Late security reviews rarely lead to a material fix.** Since 2026-12-14, 4 of 58 security runs from the fifth onward led to one, against 11 of 46 code runs. They do still find things: 28 of the 58 recorded at least one finding, and 18 led to a fix of some kind. 12 of the security runs and 11 of the code runs have no finding record, so both figures could be higher. The 2026-12-24 session also reads the reports and counts 9 of 68 security runs.
3. **A run count often shows where someone stopped.** In 96 of 142 PRs, a sign-off came after the last code run. A lower count can mean faster convergence or an earlier sign-off.
4. **The model changed too.** Nearly every measured December delivery ran on Opus 5.5, while #1304 and #1370 ran on Opus 5.6. A pilot delivery on 5.6 can't be compared with those baselines without naming that.
5. **#1371 against #1304 is two cases, not a comparison.** #1371 starts from the defects #1304 found, so it should do better whatever the method.

What stays in disagreement: the challenger holds that the pilot fails as a comparison of effect and works only as a test of the reading method. We agree, and the pilot's results will be reported that way.

#### Were the applied fixes needed? 2026-12-23

Few of the sampled fixes were required for the change to do its job. Most of the rest were improvements the change could have shipped without, and #1183 didn't visibly alter that. Two agents each rated the same 36 applied code-review findings, 18 from before #1183 merged and 18 from after. The branch, date, and severity were hidden from them. We wrote the sampling and reading rules before opening any finding.

A finding is "required" if the change would miss its purpose, misbehave in a realistic case, or mislead someone without the fix. "Worthwhile" means a real improvement that the change could ship without. "Unneeded" means theoretical, cosmetic, or outside the change's purpose.

| | Before #1183 | After #1183 |
| --- | --- | --- |
| Both raters said required | 3 of 18 | 2 of 18 |
| Both raters said not required | 11 of 18 | 13 of 18 |
| The raters disagreed on required | 4 of 18 | 3 of 18 |
| Both raters said worthwhile | 9 of 18 | 8 of 18 |
| Both raters said unneeded | 2 of 18 | 4 of 18 |

All 6 findings that both raters called unneeded were nits. We also checked which reviewed commits contained #1183. One finding from the later group didn't, and moving it to the earlier group leaves the result the same: 2 of 17 required with #1183, and 3 of 19 without.

The drop in deferred findings has a second explanation. Before #1183, 39 of the 74 deferrals in the branches we could sample came from three branches, so a few deliveries account for much of the earlier rate.

Applying a minor fix has a cost, because the new commit needs another review. Since #1183 merged, 7 of 48 repeat code runs and 11 of 54 repeat security runs covered only commits recorded as fixes for minor findings. We can't compare that with earlier runs, since only 4 of 54 code runs and 4 of 61 security runs from before could be traced to recorded fixes.

The sample has five limits:

1. It's small. Only a large difference would show, so this doesn't prove that #1183 had no effect.
2. Both raters are the same model, and they saw shortened diffs and commit messages that argue for the fix.
3. The hiding was incomplete, since some file names and commit messages gave hints.
4. It covers only applied findings, so it can't show whether a deferred or rejected finding was needed, or what leaving it unfixed cost.
5. Each side was drawn as 10 nits and 8 warnings or blockers, so the shares don't describe all applied fixes.

We recommend keeping #1183 and considering one revision. The sample gives no reason to remove #1183, but it doesn't show that #1183 is harmless either. The current rule lets an agent fix a nonmaterial finding "when it's trivial", without weighing the reviews that the fix triggers. Every review group has to review the new commit, not only the group that raised the finding. The revision would allow that fix only when every group already owes another review, and defer it otherwise. The cost is that some worthwhile improvements would wait. The maintainer decides whether to make it. #1298 changed how agents record these decisions on 2026-12-22, so the first deliveries that use it should be read before the rule changes.

#### What the pilot can and can't decide

| It can decide | It can't decide |
| --- | --- |
| Which kinds of intervention recur, and which guidance to fix first | Whether an enhancement made delivery faster |
| Whether reading a transcript at completion is worth repeating | Whether quality held |
| Whether a method visibly failed in a case | Whether results carry over to product work, from one delivery |

The product comparison ran against rules written before any outcome was read. Its evidence and findings stay in private local storage.

#### Judging decisions and communication

The records answer some of the maintainer's questions directly. The rest take a reader, and two can't be settled.

| Question | Evidence |
| --- | --- |
| Was the conclusion sound, and was continuing justified? | A reader, from the transcript up to that moment. The outcome is recorded separately |
| Was an interruption necessary, or an escalation missed? | A reader. A missed escalation shows only when its consequence does |
| Did the agent recognize diminishing returns, or change a failing approach? | Correction counts from the finding records, then a reader for the recommendation |
| Did it continue unrelated work and respect its authority? | The event log and transcript |
| Did the fix hold, and did it cause another defect? | Finding records and git, as #1088 does it |
| Were obligations missed or repeated? | Review and verify records |
| Could the maintainer act on the first message? | Only when they ask again, correct it, or act wrongly. Silence is recorded as unknown |
| How much effort did it take the maintainer? | Not available |

#### #1346 isn't installed anywhere yet

At 2026-12-23T19:15Z, its plan had 3 blockers open and the branch had no commits. No pilot delivery can exercise it, so every current case belongs to the baseline. The baseline holds #1304's six correction cycles and what #1370 recommended before 15:13Z, and #1370's later behavior is marked as prompted.

The smallest further observation is the first normal delivery that starts with #1346 installed and has a correction fail after a reassessment. #1371 could be that case only if it starts after #1346 merges, and we won't hold it back for that.

## Session 2026-12-24, first retrospective

- Verdict: satisfied
- Scope: what to change about how we develop software, based on the evidence we already have. It covers wfctl's own deliveries, their review records and measurements, the 33 notes that branches wrote about their review runs for this pilot, and the two samples of findings whose causes #1088 traced. Evidence from a private repository informed the ranking. This file doesn't describe it beyond the one case already reported on #1062.
- Ran against: `main` at `43e3fb25`, with the measurements and review records on this machine on 2026-12-24. One author wrote the recommendations, a separate agent challenged them, and another agent read the pilot notes without seeing the author's reading.
- Detail: the working files, the challenge, and the private evidence stay in private local storage. The scoring files are in the private state repository.

The verdict is `satisfied` because the retrospective answers the question in #1062's decision objective, and the maintainer accepted its order of priorities on 2026-12-24. It doesn't show that any of these changes speeds up delivery. The second retrospective, due 2027-01-09, tests them.

### What should we change?

The maintainer's question was: "Based on the evidence we already possess, what should we change about how we develop software today to accelerate product delivery while preserving engineering quality and reducing maintainer involvement?"

**Agree on what a finished change has to do before planning it, and check each of those outcomes before calling it done.** After that, stop repeated corrections earlier, and fix a finding only when leaving it would matter. Keep every review we require today, and build no more measurement until a decision needs it.

In order of priority:

1. **Agree on the outcomes first, and prove them.** Finished reviews don't show that a change does what was agreed. We have medium confidence in the problem and low confidence that this saves time, since nobody has tried it.
2. **After a correction fails, rethink the approach.** In our samples, corrections often caused the next defect. We have medium confidence in that, and less for code, since most of the evidence comes from research documents.
3. **Defer a finding by its consequence, not by its severity label.** In our sample, reviewers had given the lowest severity to 4 of the 5 fixes that were required. We have medium confidence, and expect a small to medium saving.
4. **Find out which planning reviews change the plan.** Reviews and corrections during planning take about a fifth of all output, and we don't know what the reviews return.
5. **Keep every security review, and study the late ones.** From the fifth run on, about one security review in eight leads to an important fix, and three of those runs found a way private details could be pushed. Two of the three concerned a design that never shipped. Only the maintainer can change this requirement.

We haven't demonstrated an improvement from any of these. "Medium" means our records show the problem more than once. "Low" means we have little evidence, or none. The first is the only one where evidence from product work shows the problem. The others come from wfctl's own deliveries, so their effect on product delivery is a judgment.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | The question is answered, with ranked recommendations and an owner for each | Resolved |
| B | The original assumptions are kept beside the evidence that changed them | Resolved |
| C | The 56% spent on review and correction is reconciled with the later 34% and 17% | Resolved |
| D | The cost of building measurement is reconciled | Resolved |
| E | The 33 pilot notes are read, and needed repeat reviews are separated from unneeded ones | Resolved, with a limit: the classes are one reader's judgment in hindsight |
| F | The maintainer's scoring decisions are applied to #1088's samples | Resolved, with a limit: F23 and F26 weren't rated again by two agents |
| G | Whether any of the changes makes product delivery faster | Outstanding: nobody has tried them on a comparable delivery |
| H | No change to review caps, approval authority, or private evidence exposure | Clear: this session changes research documents and a research checkpoint, and adds release notes |

### The recommendations

| # | Change | Kind | What we observed | Confidence | Expected value | Effort | Risk | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Agree on the acceptance outcomes before technical planning, and check each one against proof before calling the work done | Revise | PR #1257 passed CI and its reviews with obligations still open (#1147). #1062 also has a reported case from a private repository, where the maintainer hadn't seen the acceptance scenarios until plan review | Medium that the problem is real. Low that this saves time | High | Medium | More of the maintainer's time at the start | #1377, #1255, #1147 |
| 2 | After a failed correction, reassess the approach. Retry once if the cause is known and the evidence supports it. Otherwise, change the approach or ask the maintainer | Revise | 9 of the 12 findings in #1088's second sample trace to a fix. In the pilot notes, 9 of 28 repeat runs caught a defect that a correction caused. On #1304, all six corrections introduced a new material defect, and every reassessment chose to continue. Most of this comes from research documents, as explained below | Medium that corrections cause defects. Lower for code | Medium to high | Small to medium. The reassessment steps exist, but the author judges their own case | Stopping with a defect still open | #1346 |
| 3 | Defer a finding by its consequence, never by its severity label | Revise | Two raters both called 5 of 36 applied fixes required, 17 worthwhile, and 6 unneeded. They disagreed on the other 8. 4 of the 5 required ones were labeled nits, the lowest severity | Medium | Small to medium | Small | Hidden debt. 93 findings are deferred to 39 issues, and 4 of those issues are closed | #873, #1346, #1298 |
| 4 | Find out which planning reviews change the plan | Investigate | About 21% of output is review or correction done while the pipeline was in a planning step | Low | Unknown | Small, from existing records | None, since it changes nothing | #873, #696 |
| 5 | Replay "skip a repeat security review when nothing security-relevant changed" on past runs | Investigate | 9 of 68 late security runs led to a material fix, and three of those found a way private details could be pushed | Low that skipping is safe | Small. Every security run from the third on, linked to a report, comes to about 2% of output | Small | A published vulnerability, if the rule is wrong | #873, #1045. Only the maintainer can change the requirement |

"Late" means the fifth security run on a branch or later, started from 2026-12-14 until 11:00 UTC on 2026-12-24. A run counts when a reviewer rated a finding medium or higher and a commit fixed it. We checked all 68 runs against that rule: 49 from their finding records, and the 19 with no record from the reviewers' reports. A finding that two reviewers rated differently counts at the higher rating. These nine count:

| Run | Read from | What the finding was about |
| --- | --- | --- |
| #1167, run 9 | Reports | Private details could be pushed |
| #1167, run 10 | Reports | Private details could be pushed |
| #1175, run 5 | Finding record | Private details could be pushed |
| #1190, run 5 | Finding record | A count of fixes read too low |
| #1038, run 8 | Reports | A fix credited to the wrong branch |
| #1038, run 9 | Reports | A fix credited to the wrong branch |
| #1038, run 10 | Finding record | A fix credited to the wrong branch |
| #1038, run 11 | Finding record | Fixes left out of the unknown counts |
| #1370, run 5 | Finding record | A worktree unlocked while its tests still ran |

Two of the three privacy cases, on #1167, concerned one design that the branch dropped before it was released. The third, on #1175, was fixed. These reviews found ways private details could be pushed. They don't show that a push was about to happen.

The December 23 session read only the finding records and counted 4 of 58. Earlier drafts of this session gave 4, 7, and 8 of 68. Code reviews of this document found that the first two missed runs, and that the third left out #1038's run 11 but counted a run just like it.

The evidence for the second recommendation is mostly about documents. 6 of the 9 repeat runs that caught a correction's defect were on #1079 and #1088, which changed research documents, models, and a script. #1304 changed one research report, and only its author traced those defects to corrections. #1088's 12 findings are the main evidence about code.

The count of deferred findings was taken on the morning of 2026-12-24. A finding repeated in a later run counts once, and one finding that this pilot's own earlier PR deferred that morning is left out.

#### How to decide whether to defer

Fix a finding now if leaving it could do one of these:

1. Lose data.
2. Weaken security, or disclose something private.
3. Give wrong results or fail in a realistic case.
4. Make a record or a safety signal false.
5. Break an agreed outcome.
6. Make later work in the same area harder.

Otherwise, defer it to an issue. The severity label can miss these. For example, one fix labeled a nit corrected a cleanup command that marked a worktree safe to remove after a failed check.

This replaces the revision to #1183 suggested on December 23, which deferred nonmaterial findings unless every review group already owed a review. That rule relied on the label.

### What to keep, simplify, and stop

**Keep:**

1. Security and code reviews on every change, at the current requirement.
2. Sign-off by the maintainer only.
3. In particular, the first two code reviews, and a code review after a substantial fix. 38 of 55 first and second code runs found a new material defect that was then fixed.
4. The records wfctl already keeps.

**Simplify:** we recommend writing one line for each review that never finished, instead of a full pilot note. Say what was decided about its findings, which fix caused them, and which model wrote a report in place of a missing reviewer. No other structured record keeps this. The line would replace the full entry in [`1062-convention.md`](1062-convention.md). The convention hasn't changed yet, so branches in the pilot keep following it until the second retrospective decides. Once #1366 keeps the findings of unfinished reviews, the line isn't needed either.

**Stop:**

1. Building new measurement features, until a named decision needs one.
2. Measuring the 38 older deliveries.
3. Writing full pilot notes by hand, once the convention changes.

### What stays inconclusive

| Question | What would settle it |
| --- | --- |
| Do clearer decision messages save the maintainer time (#1181, #1267)? | #1181's window C, rated by someone who doesn't know which side each message comes from |
| Do plan reviews converge (#1039, #696)? | Run counts split by how the last run ended, since 96 of 142 PRs had a sign-off after the last code run |
| Does the finding judgment in #1298 help? | The first finished deliveries that use it |
| Do restarts cost the maintainer time (#434)? | A sample of the first messages after a restart |
| Would fewer reviewers find as much? | Material findings by panel size, on comparable changes |
| Does deferring findings build up debt? | The late-January check below |

### What the challenge changed

The first version of these recommendations rested on five assumptions. An independent agent tested each one, and none held up in full.

| Original assumption | What the evidence showed | What changed |
| --- | --- | --- |
| The 56% of output spent on review and correction is avoidable, and most of the cost is in the fix cycle, not the reviews | The share is about right, but almost none of it is shown to be avoidable. Reviewers wrote about 34% of all output, twice as much as corrections. Repeat runs that covered only minor fixes, the one avoidable part we could count, come to roughly 1% of output, plus the fixes themselves | We make no claim that this output is waste |
| Only 5 of 36 fixes were required, so the other 31 were unnecessary | Both raters called 6 unneeded and 17 worthwhile. 4 of the 5 required fixes were labeled nits | Deferral depends on consequence. It moved from first to third |
| Deferring minor findings doesn't build up debt | Unknown. The challenger read 7 of the issues and found no harm, but the oldest deferral is about 10 days old | We check again in late January |
| We can stop the pilot notes without losing evidence | Partly true. 33 of the 35 security and code runs in the notes never finished. For 31 of them, the notes are the only structured record of what happened to the findings | The notes shrink to one line instead of ending |
| Late security reviews aren't worth their cost | Not supported. 9 of 68 led to a material fix, and three of those found a way private details could be pushed | Nothing is skipped. We study past runs instead |

Two things changed in the order:

1. The first version had deferral first and outcomes second. Outcomes moved to the top, since that's the only change with product evidence.
2. The maintainer's own list had deferral second and failed corrections third. They accepted the opposite order in the session that approved this delivery, because failed corrections cause both extra reviews and new defects, and deferral alone saves less.

The author, the challenger, and both raters ran on models from one family, so they could share a blind spot.

### Where the output goes

The first figure we quoted was 56% for review and correction. Later we said reviewers were 34% and correction 17%, which adds up to 51%. The 56% and the 51% come from the same measurements but count different parts. The table shows every part, as a share of the 39,390,130 output tokens on 39 measured branches:

| Part | Share |
| --- | ---: |
| Reviewer subagents linked to a report or a review pass | 16.5% |
| Reviewer subagents recognized by their description | 17.4% |
| The main agent's own work while a review ran | 2.7% |
| Other subagents the main agent used during a review | 0.3% |
| Correction | 16.9% |
| **Total under today's rules** | **53.8%** |
| Difference from six branches still labeled by older rules | 1.7% |
| **Total as stored** | **55.4%** |

The first two rows are the 34%. The gap closes in three steps:

1. The 3% for the main agent and its other subagents during reviews belongs to neither figure.
2. Six branches have summaries from an older rule that counted the main agent's later work as review. Today's rules leave most of it unattributed.
3. The first quote was 55.5%, rounded up. One branch was measured again since then, and the total is now 55.4%.

The table's parts are rounded, so they can differ from the totals by 0.1.

These shares don't show how much of the work was avoidable. wfctl infers every correction label from timing, and 14.5% of output has no label under today's rules.

### What building measurement cost

Building measurement took about 17% of measured output: 7.36M of 43.13M tokens over 41 branches. These are the 39 branches above, plus #1143 and #1154, which an older script measured. That covers #1143, #1159, #1180, #1182, #1196, and #1038.

We had quoted 13% and 23% before. The 13% left out #1143. The 23% included #1154, a configuration command that isn't measurement work, over a slightly smaller total. Reviews also use the finding records from #1159 and #1182, and without those two the share is 12%. With #1062's own 0.44M, it's 18%.

The total covers measured branches only, so the share of all our work is unknown.

### What the pilot notes show

The 33 notes come from #1057, #1079, #1088, and #1370, and cover 37 runs: 9 first runs and 28 repeats. The second reader sorted the repeats:

| Class | All | Security | Code | Plan |
| --- | ---: | ---: | ---: | ---: |
| Useful | 3 | 1 | 2 | 0 |
| Caught a defect that a correction caused | 9 | 2 | 7 | 0 |
| Unnecessary | 14 | 11 | 3 | 0 |
| Continued an approach that wasn't working | 1 | 0 | 1 | 0 |
| Can't tell | 1 | 0 | 0 | 1 |

These classes were assigned in hindsight. Nobody could tell beforehand that a run would find nothing, and four limits apply:

1. **They don't show that late security reviews can be cut.** 9 of the 11 unnecessary security runs read only research documents, so they say little about code.
2. **A missing reviewer caused part of the repetition.** None of the 27 repeat security and code runs finished, because one reviewer never reported. wfctl then listed every commit on the branch again. Since 2026-12-14, 331 of 375 runs have finished, against 217 of 655 in the ten days before, so this is mostly an old problem.
3. **A clean run isn't proof.** On one branch, every report in five repeat runs approved, and a defect turned up afterward.
4. **The notes aren't complete.** They miss 6 of #1057's 10 runs and 2 of #1088's 10.

The notes also list 9 times the maintainer stepped in. The reader judged 7 of them justified and couldn't tell for the other 2. One of the 7 came with an unnecessary question about wording.

### Scoring decisions applied

The maintainer settled #1088's two scoring questions and accepted its recommendation about the checkpoint on 2026-12-24. [`1088-evaluation.md`](1088-evaluation.md) has the results under "Session 2026-12-24". Of the findings it traced, C-01 is now an implementation defect, and F23 and F26 are recorded as incomplete fixes. "9 of 12 trace to a fix" doesn't change, since none of those 12 findings came from the author checking their own work.

This session also brings in #1088's second write-up, which was never merged. The checkpoint, the file that says how far the retrospectives have read, moved to the private state repository, as `wfctl/1062-first-retrospective/retrospective/checkpoint.json`. A comment on #1088 and `1088-extraction.py` still name the old location, so pass the new one with `--checkpoint`.

### Where each recommendation goes

Each owning issue gets a short comment with the evidence it doesn't already have, and decides what to do with it. #1155 holds the order of priorities, and we'll update it with the order above once this PR is open. #1062's text still lists deferral second, since it was written before the maintainer accepted this order.

#1346's comment waits until its current delivery merges. That delivery is being evaluated, and its agent reads the issue, so the evidence would prompt the behavior we want to observe.

### What happens next

1. **2027-01-09, second retrospective.** It tests these recommendations against the next deliveries: what the maintainer still finds after work is called done, the time from start to acceptance, and whether a failed correction led to a different approach. It uses existing records and needs an independent challenge. It also decides which fields of the pilot convention to adopt, revise, or drop.
2. **Late January, deferred findings.** For each of the 93 deferred findings, we check for a fix, a duplicate, or a later defect. The count is from the morning of 2026-12-24 and leaves out later deferrals.

No product delivery waits for either one.
