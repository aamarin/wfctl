# Evaluation scan for #1062

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It runs the bounded pilot #1062 describes: participating branches record method identity, run trigger, and reviewer composition at review steps they were going to run anyway, and two retrospectives decide whether each field is worth keeping. The convention they follow is [`1062-convention.md`](1062-convention.md), and its fields come from finding 9 of [`1055-evaluation.md`](1055-evaluation.md). The coverage rows below were written at setup, before any branch recorded a note, and split the six acceptance criteria in #1062 and the three the maintainer added into the questions they ask.

Nothing here changes a skill, a command, a gate, a review cap, an approval rule, or a retention policy. The pilot's proposals go to #1039 and #1057 once both retrospectives are done, and the maintainer accepts or rejects them there.

## Session 2026-12-08

- Verdict: inconclusive
- Scope: setup only. The `/plan-review` command and its input check, the test plan's contract for planning files, wfctl's code that lists a spec folder's files, `wfctl store specs`, the install manifest, and code review's `run.json` and review events, all on `main` at `60a3fbb7`. The maintainer's [comment on #1062](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7520659384) and the [methodology review on PR #1060](https://github.com/aamarin/wfctl/pull/1060#issuecomment-7520649761).
- Ran against: no observation yet. The pilot starts at `c6df6f4f`, the commit that added `1062-convention.md`.
- Detail: this branch ran no pipeline step, so everything the pilot establishes is in this file.

The verdict is `inconclusive` because no branch has recorded a note yet. This session settled where the note goes and committed the convention, and every row that needs a note is still `Outstanding`.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Where the note lives, and that writing it changes no input a review hashes | Resolved (finding 1) |
| B | The convention is committed, and its commit marks the pilot start and method revision | Resolved (finding 2) |
| C | The maintainer accepts the pilot scope and the cohort, recorded on #1062 | Resolved: approved in the `main` session on 2026-12-08, and recorded on #1062 in [this comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7533563550), which an agent posted on the maintainer's instruction |
| D | A current worktree and a new one each use the convention at their next review step, with no extra review run and no approval change | Outstanding: #1057 and #1009 received the convention on 2026-12-08, and no note has come back yet |
| E | At least one code-review entry exists in cycle 1 | Outstanding |
| F | A sample shows method identity, trigger, reviewer context, and feedback links can be recovered from kept records, with each `unknown` and its reason stated | Outstanding |
| G | `1055-extraction.py` reads the notes, with its input commit and expected output stated | Outstanding |
| H | Retrospective 1 reruns from the script over frozen evidence, separates legitimate re-review from unnecessary iteration, and compares cost with value | Outstanding |
| I | Retrospective 2 is challenged by someone other than its author, and routes what remains to the owning issues | Outstanding |
| J | A decision per field (adopt, revise, or drop), sent as a proposal to #1039 and #1057 | Outstanding |
| K | No change to review caps, approval authority, or private evidence exposure | Clear for this session: it adds two files under `scans/` and a release note. Each retrospective checks again |

### Findings

#### 1. The note goes in the branch's spec folder, as `pilot-1062.md`

The note needs a place that survives worktree removal, isn't on one machine only, and doesn't change anything a review hashes. The spec folder meets all three:

1. **No review reads it.** `/plan-review` checks only the rows of its own `Reviewed inputs` table, and the test plan treats a file as a planning input only if it is one of `design.md`, `spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, or a file under `contracts/` (`test-planning/references/plan-contract.md`). In wfctl's code, the only listing of a spec folder's files is `_design_exceptions.py`, which globs `*.*.md` inside `exceptions/`, so `pilot-1062.md` matches nothing.
2. **It's kept.** `wfctl store specs` runs `git add -A -- <dir>` over the branch's whole folder (`_spec_store.py`), so the note reaches `specs-trunk` the same way the scan files do.
3. **Every branch has one.** A branch on the no-spec route still has a spec folder, since `wfctl spec none` writes its answer to `exceptions/spec.md` there. This branch's folder was created that way in this session.

We didn't choose two other places:

1. **The review's own scan file.** wfctl reads every scan file for its `- Verdict:` line and coverage rows, and `1055-extraction.py` reads plan-review scans by their section headings. Extra lines there would mix the pilot's notes into a format both readers depend on.
2. **The state directory.** It survives worktree removal but stays on one machine, and whether it is kept anywhere else is #1042's and #932's decision.

#### 2. The pilot starts at the convention's commit, against #1055's frozen baseline

The pilot start and the convention's first revision are `c6df6f4fe9ee90cf8dcf6220108bfbd0dc7e4b2b`, the commit on this branch that added `1062-convention.md`. Until this branch merges, a participating worktree reads the convention at that commit's link. The baseline is #1055's data at `specs-trunk` `97d91f67b4d90c0caa7773bb8a61858cbdba4db5`, read with `1055-extraction.py`, so the retrospectives compare runs before and after the start with one script.

A note written against a later revision of the convention names that revision's commit in its Method line, so a retrospective can tell which version of the convention each note followed.

#### 3. Method identity needs the bundle hash, not only the version

The Method field copies the wfctl version, `content_hash`, and `installed_at` from `.wf-skills-manifest.json`, and for code review the blob ID of the trunk's `wfctl.json`. The version alone isn't enough. In this repository, `uv run wfctl install-skills` installs the working tree's bundle and a bare `wfctl install-skills` installs the released one, and both record `0.31.0` with different hashes.

This session met the same gap from another direction. The branch was created from a local `main` 315 commits behind `origin/main`, missing #1060, so its first install was of an older bundle under the same version. The branch had no commits of its own and was fast-forwarded before any work. A note written before that would have carried the older `content_hash`, which is the case the field exists for.

The `wfctl.json` blob changes when any key changes, not only `review`, so it can report a configuration change that didn't touch review. We chose it over a hash of the `review` key alone because it takes one git command and no script. A retrospective that sees two blobs differ diffs them to check what changed. The convention's third revision, `26bff8d34fdcf9839489c20d7122fdc9f156b998`, reads the blob from `origin/HEAD` instead of `origin/main`, since wfctl reads the review settings from the default branch and a repository can give it another name. In this repository the two name the same branch, so notes from either revision compare directly.

#### 4. Code review's end time and stand-in reviewers come from the events, not `run.json`

The first revision read both from `run.json`, and the #1048 case study on #1062 showed neither holds there:

1. **End time.** wfctl sets `completed_at` and writes the `review-complete` event together, and only when it finds every expected report. `completed_at` was empty in every run of #1048, so the case study took its times from event stamps.
2. **Stand-ins.** When another agent stands in for an unavailable reviewer, `run.json` still names the configured model. Only the `review-relay` event in `events.jsonl` records the stand-in.

The convention's second revision, `668bd37d13bf081bae36c0824e79c5db8cf50351`, takes the end time from the last `review-relay` event when `completed_at` is empty, and marks a stand-in as `relayed`. A note written before that commit can name the wrong model for a stand-in, so a retrospective checks it against the events. The claim that `completed_at` is empty rests on the #1048 case study, and this session didn't check it against other branches' state directories.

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

The approval comment on #1062 lists #879 and #880 in the cohort and a budget of 20 merged features or 4 weeks, and [this comment](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7534255099) corrects both. Rows D to J stay `Outstanding` until notes arrive, and retrospective 1 extends `1055-extraction.py` to read them.
