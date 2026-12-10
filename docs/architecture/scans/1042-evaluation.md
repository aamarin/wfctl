# Evaluation scan for #1042

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It checks what defect evidence survives a merged branch's cleanup, proposes a checkpoint and recovery method for incremental defect analysis, and runs that method over a range of `main`. The coverage rows below were committed in `a42bdb23`, before the inventory and the sample analysis ran. They split the issue's "Research and design" and "Deliverables" sections, and its "Evidence retention from the first three experiments" section, into the questions they ask.

Nothing here changes a skill, a command, `wfctl.json`, a cleanup step, or a retention policy. Review reports, session state, and transcripts stay where they are. This file names where evidence is kept and what is missing, and doesn't copy it.

## Session 2026-12-09

- Verdict: satisfied
- Scope: `main` from `ef0f26be`, where #871's baseline stopped, to `c45d4750` (0.32.0), which is 47 merged PRs. The state repository was read at `0f3f23f3`, and `specs-trunk` at `f7612368`. PFMS ran over the same dates as a contrast, and only its totals appear here.
- Ran against: [`1042-incremental.py`](1042-incremental.py).
- Detail: the per-merge output stays local. Rerunning the script with the arguments in its docstring reproduces it, and the digest says whether it matches.

The verdict is `satisfied` because each deliverable in the issue has an answer below. Row I is deferred, since posting the shared inventory on #1088 and #1038 waits for the maintainer.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | What survived the cleanup of #1101, #1110, and #1106, and what didn't, with each missing item named | Resolved (finding 1) |
| B | Each loss the issue names (#1101's reviewed plan, #1110's original test plan, #1106's earlier traces, commit `0f30e3ab`) is checked against what is still kept, including local transcripts and unreachable Git objects | Resolved: three of the four are recoverable today, and none from a durable store (finding 2) |
| C | Evidence that exists only on this machine, outside Git and the state repository, is named with how long it lasts | Resolved (finding 3) |
| D | A checkpoint built on commit identities handles parallel merges, late review evidence, retries, history rewrites, and a partly processed range | Resolved: each case was run, and late evidence needs a fingerprint the commit alone doesn't give (finding 4) |
| E | The method runs over a real range of `main` and reproduces | Resolved: 47 merges, 960 commits, same digest on two runs (finding 5) |
| F | A range processed in two parts gives the same result as one pass, with nothing counted twice | Resolved: 47 identical merge lines and no duplicate (finding 4) |
| G | Collection cost and analysis cost are measured separately | Resolved (finding 6) |
| H | The recommendation fits #932's cleanup and #871's and #1088's periodic analysis, and adds no mandatory stage, storage service, automatic skill update, or deletion policy | Resolved (finding 7) |
| I | The three cases' inventory is shared with #1088 and #1038 rather than built three times | Deferred: finding 1's table is that inventory, and posting it on #1088 and #1038 waits for the maintainer |
| J | PFMS is used as a contrasting repository, or the reason it isn't is stated | Resolved: totals only, since PFMS is private (finding 5) |
| K | No private evidence reaches this repository | Clear: this file and the script carry PR numbers, commit IDs, blob IDs, counts, and timestamps. No report, transcript, plan text, or PFMS branch name is copied. Transcripts were read locally by a script that printed hashes and counts only |

### Findings

#### 1. The state repository kept every review run, and four kinds of evidence fell outside it

The cleanup of the three worktrees lost nothing that the state repository or `specs-trunk` held. All three state folders were committed and pushed before cleanup, and the state repository's `main` matches its remote. What was lost is evidence that never reached either store.

| Evidence | #1101 (`1088-retrospective-dry-run`) | #1110 (`881-testing-replay`) | #1106 (`1079-review-state-model`) |
| --- | --- | --- | --- |
| Review runs and reports | Kept: 5 security, 5 code | Kept: 3 and 3 | Kept: 8 and 8 |
| Sign-off, events, session summary, verify results | Kept | Kept | Kept |
| Branch commits | Kept in the merge `0a1d7293` | Kept in `90272da3` | Kept in `90a68dfd` |
| Commits left off the branch | `0f30e3ab`, in this clone only (finding 2) | None | None |
| Spec folder on `specs-trunk` | 4 commits, the last one final | 3 commits | 5 commits |
| Each spec input as a review read it | Not applicable, since no plan exists | Lost from both stores. R1-C's pre-review test plan is in transcripts (finding 2) | Not applicable |
| Intermediate model-checker output | Not applicable | Not applicable | Only the final sweep is committed. Earlier traces are in transcripts (finding 2) |
| Installed skill bundle | `pilot-1062.md` | Missing | `pilot-1062.md` |
| Token use | `metrics.md` | R1-A's `usage.md` only | Partly, in the evaluation scan |
| Untracked files at removal (`unsaved/`) | None kept | None kept | None kept |
| Session transcripts | This machine only | This machine only | This machine only |

No `unsaved/` folder exists for any of the three. Either none of the worktrees had untracked files, or the removal hook didn't copy them, and nothing kept says which.

This table is the shared inventory that #1088 and #1038 asked for. It answers retention only, and leaves the defect identities and classifications to #1088.

#### 2. Three of the four named losses are recoverable today, from this machine only

The issue lists four losses. A script in the session's scratch folder rebuilt every version of a spec file that a transcript showed. It took each file the agent wrote or read in full, then replayed the agent's edits in order, and hashed each version as a Git blob. Plan-review scans record their inputs as Git blob IDs, so a match proves the text is the same.

1. **R1-A's reviewed plan, from #878.** #1101's F23 needed the plan as R1-A's reviews read it. The four plan-review sessions read two versions, `d02dc298` and `e9090c2a`. `specs-trunk` keeps only `e9090c2a`, and neither the code clone nor the spec root has `d02dc298`. Both versions were rebuilt from #878's transcripts, and both match by blob ID.
2. **#1110's original test plan.** R1-C's stored test plan was revised after review. The replay rebuilt 16 versions of it from #988's transcripts, and the last one is byte-identical to the stored blob `87426652`, which shows the replay chain is complete. The version written at 21:18:13Z is the last one before code run 1 started at 21:20:32Z, so it is the plan as the review read it. The revised no-spec reason wasn't checked, since a command wrote it and a file edit didn't.
3. **#1106's earlier traces.** The #1079 transcripts hold 1,657 full model-checker traces, starting at 15:22Z, almost four hours before the final sweep was committed at 19:16Z. They haven't been matched to the two counterexamples the issue names, which takes reading them, and the evaluation scan's rounds say which ones to look for.
4. **Commit `0f30e3ab`.** The commit object is still in this clone, but no branch, tag, or reflog reaches it, and GitHub reports no such commit. By default, `git gc` prunes an unreachable loose object once its file is two weeks old, and this clone doesn't change that default. The object's file was last written at 2026-12-09 18:59Z, so it can disappear as early as 2026-12-23 18:59Z. The deadline comes from the file's age, not from when it was found, and a `git gc --prune=now` would remove it at once. Its two review runs, run 5 of each group, are kept in the state repository and name it as their head.

As a result, the issue's statement that "hashes alone cannot recover the original text" holds for Git and the state repository, but hashes together with transcripts can recover it. That only works while the transcripts last (finding 3).

#### 3. Transcripts and unreachable commits are the evidence at risk, and the state folder isn't

Three places hold evidence outside the stores, each with its own lifetime:

1. **Claude Code transcripts**, in `~/.claude/projects/`, one folder per worktree path. No setting here overrides Claude Code's retention period, so the default applies, and the oldest transcript on this machine is from 2026-12-04. They're also large and private: 14 - 239 MB for each of the five worktrees above, and 3.3 GB in all. The whole state repository's Git folder is 43 MB.
2. **Unreachable commits in the shared clone.** The sample range has 68 review heads that the merged branch doesn't contain. 45 of the commit objects are already gone, most from the branches merged between 2026-11-29 and 2026-12-04 (#898 to #958), which were squashed to one commit before merging. 23 are still in this clone only, including `0f30e3ab` and `d2082ece` from #1030.
3. **Files written outside the spec folder**, such as #1106's model-checker output before its final sweep. Nothing copies these anywhere.

A deleted state folder is not a loss if the folder was pushed first. The three branches from #932's example (#899, #922, #923) lost their state folders on 2026-12-01 in `d281533a`. All three are readable from the commit before it, with 2, 4, and 11 review runs, and the script reads them from there (finding 4). That's why #932's third check, that the backup is pushed before deletion, is the one that protects evidence.

#### 4. The checkpoint is a commit pair plus a fingerprint per merge

The proposed checkpoint has three parts:

1. The last merge on `main` that a run processed, taken from first-parent history.
2. The state repository commit the run read.
3. For each merge processed, a fingerprint of its review runs: the first 12 hex digits of a sha256 over each run's group, number, head, time, whether it reported, and each report file's name and blob ID. A report that arrives late on a run with an empty Codex slot, or one rewritten under the same name, changes no commit's sort, but it is new evidence for the classifier, so it changes the fingerprint.

Each concern in the issue was run against [`1042-incremental.py`](1042-incremental.py):

1. **Parallel merges.** The first-parent history of `main` puts merges in one order, however the branches overlapped. A merge's own commits are `merge^1..merge^2`, so a branch merged later doesn't change an earlier merge's commits.
2. **A partly processed range.** Splitting the range at `02b536ee` and running both halves gave the same 47 merge lines as one pass, with no merge in both.
3. **Retries.** Two runs with the same arguments printed the same digest. A merge is identified by its merge commit, so a cycle that processes it again keeps one line for it. The script stores no lines, so the cycle that combines two outputs does this.
4. **History rewrites.** Given `0f30e3ab` as the start, which `main` doesn't contain, the script stops and says to start from a commit on the new history. It also stops when the start is a commit from a merged branch, since the range from it would process the merges after the branch's fork point again. A checkpoint that stores only a timestamp couldn't tell a rewrite from a gap.
5. **Late review evidence.** Running the second half against an earlier state commit, `ef603f4d` (16:56Z), changed the fingerprint of four merges. #1101, #1106, and #1110 each had fewer runs recorded, and #1111 had none. A checkpoint holding only the merge commit would have counted #1111 as unreviewed and never looked again. That's why each merge carries a fingerprint. The script takes no earlier checkpoint as input, so each cycle reruns the merges it already processed against the newer state commit and compares their fingerprints with the earlier output. The test above did that by hand. A rerun of all 47 merges takes about 30 seconds, and the cost grows with the number of merges processed, at about 0.6 seconds each.
6. **A missing state folder.** The script reads a deleted folder from the commit before its deletion, as with #932's three branches. It looks only at the last commit that deleted files there, so a folder emptied over several commits comes back partial. Each of the three sample folders was deleted in one commit. A folder that never existed leaves the merge pending, and the checkpoint keeps it in a pending list rather than holding back the whole range.

Within one branch the script orders runs by time, since all of them belong to one review sequence. Across branches it uses commit identity only.

#### 5. The sample sorts 960 commits by the review they followed

Over the 47 merges, the script sorted each branch commit by the last review run whose head came before it:

| Commit sort | wfctl | PFMS (same dates) |
| --- | --- | --- |
| Before any review (implementation) | 297 | 132 |
| After a security run | 169 | 53 |
| After a code run | 157 | 59 |
| After a head both groups reviewed | 307 | 72 |
| After review, with the reviewed heads discarded | 30 | 10 |
| No state folder (pending) | 0 | 5 |
| Total commits / merges | 960 / 47 | 331 / 30 |

These are candidates, as #871 defines them, and not defects. A commit after a review can be a release note or a rewrap, and the script reads no report. On #991, the only branch checked against a known history, the split matches #1088's ledger: four commits before code run 1, including `05879690`, and five after it.

The 30 wfctl commits after review with their reviewed heads discarded come from two cases:

1. Nine branches were squashed to one commit before merging, such as #907, which had 22 runs. The commit followed every run, and no reviewed head is left.
2. #1000 was rebased partway through review, which discarded the heads of its first five runs in each group. 21 of its commits were authored after one of those runs, so they followed review. A run is timed by its finish, or by its start when an empty reviewer slot left it without `completed_at`. No commit in #1000 falls between a run's start and its last report. A rebase keeps author dates, which is how the script tells them apart from the 10 commits written before any review.

In both cases no reviewed head is left to say which run each change came after.

Three gaps surfaced:

1. 371 of wfctl's 607 runs list a reviewer with no report kept, mostly Codex slots that no reviewer filled. PFMS has none. wfctl writes `completed_at` into `run.json` only when every expected reviewer has reported, so a run with an empty Codex slot never gets one. The script counts a run as reviewed when any of its reviewers left a report. It doesn't check that report's head or verdict the way wfctl does, so it shows that a reviewer wrote about the run, not that wfctl would count the report.
2. 8 runs have no report at all.
3. 2 PFMS merges have no state folder in any commit, so they stay pending.

#### 6. Collection is mostly paid already, and analysis costs seconds before any agent reads anything

Collection and analysis cost very different amounts, so they're measured separately.

**Collection.** The state repository sync and `wfctl store specs` already collect everything in finding 1's "Kept" cells, at no extra cost per branch. The gaps in finding 3, and the spec inputs finding 1 lists as lost, would cost the following to close:

1. A durable copy of each discarded review head. The sample range discarded 68 heads, each a small diff, and only 23 of them could still be saved today.
2. The spec folder stored each time a review starts. One `specs-trunk` commit per review, instead of the 1 - 5 per branch today.
3. Files written outside the spec folder, such as #1106's model-checker output. A step that writes its output into the spec folder gets it stored by item 2 at no extra cost.
4. Transcripts. Copying them would cost 14 - 239 MB per branch and would publish private material to a remote, so this isn't proposed.

**Analysis.** The extraction reads only Git and the state repository and uses no model. It took 29 seconds for wfctl's 47 merges and 15 seconds for PFMS's 30. The expensive part is validating and classifying candidates, which #871 measured at about 10 agent runs and two hours of coordination for its baseline, and estimated at one classifier run and one validation run a month after that. This script narrows that work to the commits after a review, 663 of 960 here, before any agent reads a report.

#### 7. Recommendation

Collection belongs to cleanup, and analysis runs on its own schedule. Neither needs a new stage, store, or deletion policy.

1. **At worktree removal**, the hook that already stores the spec folder also keeps every review head the branch no longer contains, as a Git bundle in the branch's state folder. The state repository is already private and synced, so no new store is needed. This keeps commits like `0f30e3ab` after `git gc`.
2. **When a review starts**, the plan review, analyze, and testing review steps run `wfctl store specs`, so `specs-trunk` keeps each version a review read. The blob IDs plan-review scans already record then point at text that exists. This would have kept #1101's and #1110's inputs without transcripts. #1106's earlier traces would have been kept too, if the model checker had written them into the spec folder.
3. **#932's cleanup** keeps its check that the state repository is pushed before a state folder is deleted. Finding 3 shows that check is what makes deletion recoverable, so #932 needs no extra retention step for defect evidence.
4. **The periodic analysis** in #871 and #1088 records the checkpoint from finding 4 in #1088's existing checkpoint file: the last processed merge, the state commit, the fingerprints, and the pending list. It doesn't need a second file. Each cycle runs the extraction from that merge, reruns the merges it already processed to find any whose fingerprint changed, and gives only the commits after a review to the classifier.
5. **Transcripts stay local.** Whether to lengthen their retention on this machine is the maintainer's choice and outside this issue. A transcript is a fallback for recovery, not a store.

Items 1 and 2 change behavior, so each needs its own issue and design pass, and item 4 belongs to #1088's next cycle. This evaluation opens none of them, since the issue authorizes a recommendation only. The one action with a deadline is keeping `0f30e3ab` before 2026-12-23 18:59Z (finding 2), and that waits for the maintainer too.
