# Pilot observation note for #1062

This note records how a review ran, at a review step the branch was going to run anyway. It's part of a bounded pilot that tests whether method identity, run trigger, and reviewer composition can be recovered from what wfctl already keeps. The fields come from finding 9 of [`1055-evaluation.md`](1055-evaluation.md), and two retrospectives in `1062-evaluation.md` decide whether each one is adopted, revised, or dropped.

The note is optional, and it changes nothing about how the branch runs. Don't rerun a review, reopen a finished step, edit a plan or a scan file, or reinstall skills to fill it in. If a value isn't available from a record that already exists, write `unknown` with the reason.

## Where it goes

One file per branch, `pilot-1062.md` in the branch's spec folder. Ask `wfctl feature-paths` for the folder (`FEATURE_DIR`), since it is often outside the repository. A branch on the no-spec route has a spec folder too, since `wfctl spec none` writes its answer there.

Append one entry after each review run ends:

1. A plan review: one entry per `/plan-review` run in review mode, after its scan file section is written. A run in revise or scan mode reviews nothing, so it gets no entry.
2. A code review: one entry per review group run, once the run ends. A run ends when `wfctl review check` reports it complete, or, if it never completes, when a person signs off on the branch or the group's next run starts. The agent's own approval at the round cap can't end one, since wfctl refuses it while a group's latest run is incomplete. Write an entry for a run that never completed too, since long review loops are the runs the pilot most needs to see. Copy each reviewer's state from the roster before you run `wfctl review start` for the group again, because `wfctl review check` shows only the group's latest run. A run that never completes ends at whichever comes first, a person's sign-off or the group's next run. If the next run ended it, finish the entry once that run has started, since the Time field needs that run's number and `started_at`.

Nothing in wfctl reads this file. Plan review and test planning hash only the inputs their own tables name, so the note doesn't make a review stale. `wfctl store specs` commits the whole spec folder to `specs-trunk`, so the note is kept the same way the scan files are.

## The entry

Each entry is a heading and at most 10 lines, and should take no more than 5 minutes. Mark every value with where it came from:

1. `[tool]` for a value copied from a record wfctl or git wrote, or from a file's modification time.
2. `[agent]` for a value the agent states about its own run, which nobody can check.
3. `unknown (<reason>)` for a value no record holds.

`wfctl store specs` pushes the note to `specs-trunk`, which is as public as the repository. Name a reference by its file name or a link, never by its absolute path, and keep tokens, command lines, and private paths out of every field, the free-text ones included.

```markdown
## 2026-12-09T10:21Z code-review security run 2

- Method: convention <commit from your link> [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-08T22:23Z [tool]; trunk wfctl.json 3f1c0a9e2b71 [tool]; references read: security-checklist.md, testing-policy records [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 2 commits since 9d04a1e, the last complete run [tool]; started by the agent, as opening-a-change step 1 [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 codex relayed [tool] (claude stand-in [agent]), s4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T09:51Z, replaced by run 3 at 2026-12-09T10:20Z, last report 2026-12-09T10:12Z [tool]
- Record: no review note (run never completed), head 4be81c0 [tool]
- Feedback: 7c21e04 [tool] (fixes the run's one finding [agent])
- Note cost: 3 min [agent]
```

The heading is the time the entry was written, in UTC, then the step, then the group and run number for a code review, or the run number for a plan review.

### Method

The installed instructions, and the configuration and references the run used.

1. The wfctl version, `content_hash` (first 12 characters), and `installed_at` from `.wf-skills-manifest.json`, under the layer this session loaded its skills from. That's the agent's own layer, such as `claude` in Claude Code, or `base` if the agent has none. `[tool]`.
2. Code review only: the blob ID of the trunk's `wfctl.json`, which sets the command that starts each model, the round cap, and the first group. Run `git rev-parse origin/HEAD:wfctl.json` and keep the first 12 characters. `origin/HEAD` names the default branch, which is wfctl's trunk unless the default branch's `wfctl.json` declares another `trunk`, and this repository declares none. `[tool]`.
3. Code review only: each group's skill and reviewers come from the working tree's `wfctl.json` when it lists the group, committed or not. Read the branch's copy at the run's `head` from `run.json`, so a fix committed after the run doesn't change the entry. If `git diff --quiet origin/HEAD <head> -- wfctl.json` exits 1, the branch's copy differs, so add its blob ID too (`git rev-parse <head>:wfctl.json`, first 12 characters). An edit left uncommitted during the run is in no commit, so the entry can't show it. `[tool]`.
4. The reference files and records the review read beyond its skill and command, such as `review-rubric.md` or a testing-policy record. `[agent]`.
5. The revision of this convention the agent followed, which is the commit in the link it was sent. `[agent]`.

If `wfctl install-skills` ran during the session after the review's skill was loaded, say so, since the manifest then describes a newer install than the one that ran.

### Model

The model and version that ran the review, if the host shows it to the agent. Otherwise `unknown (host doesn't expose it)`. For code review, the per-reviewer model name goes under Reviewers.

### Trigger

Two values, the reason the run was due and who started it, kept apart because a person's edit and an agent's edit both make a review stale.

The reason for a plan review is one of the cases in `/plan-review`'s mode table that send it to review mode:

1. No review recorded yet, or the pass is `skipped` or `pending`.
2. `plan.md` changed since the last review. The scan section's `Reviewed` hashes show it, so this is `[tool]`.
3. The last review's record is incomplete: it records no `plan.md` identity or no BLOCKER count.
4. BLOCKER findings are open, and either an input other than `plan.md` changed or an open BLOCKER cites `test-plan.md` and not `plan.md`.
5. A person asked for a re-review of a pass that's done.

The reason for a code review is commits the group's last complete run doesn't cover, or a first run. `wfctl review start` prints the count and the commit it counts from, and `run.json` lists the commits, so this is `[tool]`.

Who started it is `the agent`, with the skill or step that sent it there, or `a person`, with a link to the request if one exists. This is `[agent]` unless the request is a comment you can link.

### Reviewers

1. Plan review: how many reviewers ran, and whether each had a context separate from the one that wrote the plan. `[agent]`.
2. Code review: each reviewer's ID and model name from the run's `run.json` in the state directory (`wfctl state-dir`, under `reviews/<group>/runs/<n>/`), and its state from the roster `wfctl review check <group>` printed the last time the review ran it. Don't run the check again for the note: on a run whose reports all count, it completes the run and writes and pushes its review note. A `✓` is `reported` and a `✗` is `missing`, since wfctl counts a report only when it names the run's head and ends with a verdict. A reviewer `run.json` marks `unavailable` is `unavailable`. `[tool]`. Whether each ran in a fresh context is `[agent]`.
3. Code review: a reviewer the roster marks `relayed` saved its report through `wfctl relay`, usually because it couldn't write the file itself. Every Codex reviewer is relayed, since it runs in a read-only sandbox. Write `relayed` after its model name. `[tool]`. The roster doesn't say who wrote the report, so if another model stood in for the reviewer, say so, such as `(claude stand-in)`. `[agent]`.

Copy only the ID, the model name, and the state. Never copy a reviewer's command line or the reason wfctl gives for an unavailable or relayed reviewer, whether it comes from `run.json`, `events.jsonl`, the report's `Relayed` line, or the roster, since any of them can carry a token or a private path.

### Time

1. Code review: `started_at` from the same `run.json`, and `completed_at` if wfctl set it. `[tool]`. wfctl sets `completed_at` only when `wfctl review check` finds every expected report, so a run closed by a sign-off or replaced by the group's next run has none, as with every run of #1048. For such a run, write how it ended instead, using whichever came first: `replaced by run <n+1> at <its started_at>`, or `signed off at <ts>`, taking `ts` from the first `review-sign-off` event in the state directory's `events.jsonl` after the run's `started_at`. Don't read the time from `reviews/sign-off.json`, since it holds only the latest sign-off and a later one replaces it. Then add the modification time of the newest report in the run's folder as `last report <time>`. `[tool]`.
2. Plan review: the start and end the agent took with `date -u`. `[agent]`. If it didn't take a start time, write the end time and `start unknown (not recorded)`.

### Record

A link to what the run left behind: the scan file section's heading for a plan review, or the commit the group's review note is on for a code review. wfctl writes a group's review note only when the run completes, so for a run that never completed write `no review note (run never completed)` and the run's `head` from `run.json`. `[tool]`.

### Feedback

Links to any discussion, decision, or follow-up issue the run produced or answered, such as a PR comment, an issue comment, or an issue filed for a finding left unfixed. Link, never copy. Write `none` if there's nothing. A link to a commit, comment, or issue is `[tool]`, and any words describing it are `[agent]`.

Keep these out: walkthrough answers, security finding details, and anything from a repository other than wfctl. They stay where they were written.

### Note cost

The minutes it took to write the entry. `[agent]`.

## When to stop

The pilot stops early for a branch if an entry takes more than 5 minutes, or more than two of the six counted fields (Method, Model, Trigger, Reviewers, Time, Record) come back `unknown`. A field that states why part of it is missing from a record, such as Record's `no review note`, doesn't count, since a record shows why. Write the entry anyway, and say in its last line which limit it hit.
