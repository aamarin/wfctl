# Pilot observation note for #1062

This note records how a review ran, at a review step the branch was going to run anyway. It's part of a bounded pilot that tests whether method identity, run trigger, and reviewer composition can be recovered from what wfctl already keeps. The fields come from finding 9 of [`1055-evaluation.md`](1055-evaluation.md), and two retrospectives in `1062-evaluation.md` decide whether each one is adopted, revised, or dropped.

The note is optional, and it changes nothing about how the branch runs. Don't rerun a review, reopen a finished step, edit a plan or a scan file, or reinstall skills to fill it in. If a value isn't available from a record that already exists, write `unknown` with the reason.

## Where it goes

One file per branch, `pilot-1062.md` in the branch's spec folder. Ask `wfctl feature-paths` for the folder (`FEATURE_DIR`), since it is often outside the repository. A branch on the no-spec route has a spec folder too, since `wfctl spec none` writes its answer there.

Append one entry after each review run finishes:

1. A plan review: one entry per `/plan-review` run, after its scan file section is written.
2. A code review: one entry per review group run, after `wfctl review` reports the run complete.

Nothing in wfctl reads this file. Plan review and test planning hash only the inputs their own tables name, so the note doesn't make a review stale. `wfctl store specs` commits the whole spec folder to `specs-trunk`, so the note is kept the same way the scan files are.

## The entry

Each entry is a heading and at most 10 lines, and should take no more than 5 minutes. Mark every value with where it came from:

1. `[tool]` for a value copied from a record wfctl or git wrote.
2. `[agent]` for a value the agent states about its own run, which nobody can check.
3. `unknown (<reason>)` for a value no record holds.

```markdown
## 2026-12-09T10:14Z code-review security run 2

- Method: wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-08T22:23Z [tool]; trunk wfctl.json 3f1c0a9e2b71 [tool]; references read: reviewing-security/SKILL.md, testing-policy records [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 2 commits the last complete run didn't cover [tool]; started by the agent, as opening-a-change step 1 [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 relayed, s4 codex unavailable [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T09:51Z to 2026-12-09T10:12Z [tool]
- Record: review notes on 4be81c0 [tool]
- Feedback: none
- Note cost: 3 min [agent]
```

The heading is the time the entry was written, in UTC, then the step, then the group and run number for a code review, or the run number for a plan review.

### Method

The installed instructions, and the configuration and references the run used.

1. The wfctl version, `content_hash` (first 12 characters), and `installed_at` from `.wf-skills-manifest.json`, under the layer this session loaded its skills from (`claude` in Claude Code, otherwise `base`). `[tool]`.
2. Code review only: the blob ID of the trunk's `wfctl.json`, which holds the review groups and reviewers wfctl ran. Run `git rev-parse origin/HEAD:wfctl.json` and keep the first 12 characters. `origin/HEAD` names the default branch, which is where wfctl reads the review settings from. `[tool]`.
3. The reference files and records the review read beyond its skill and command, such as `review-rubric.md` or a testing-policy record. `[agent]`.

If `wfctl install-skills` ran during the session after the review's skill was loaded, say so, since the manifest then describes a newer install than the one that ran.

### Model

The model and version that ran the review, if the host shows it to the agent. Otherwise `unknown (host doesn't expose it)`. For code review, the per-reviewer model name goes under Reviewers.

### Trigger

Two values, the reason the run was due and who started it, kept apart because a person's edit and an agent's edit both make a review stale.

The reason for a plan review is one of the four in `/plan-review`:

1. First review, with no earlier report.
2. `plan.md` changed since the last review. The scan section's `Reviewed` hashes show it, so this is `[tool]`.
3. BLOCKER findings open and another input changed.
4. A person asked for a re-review of a finished pass.

The reason for a code review is commits the group's last complete run doesn't cover, or a first run. `wfctl review` shows both, so this is `[tool]`.

Who started it is `the agent`, with the skill or step that sent it there, or `a person`, with a link to the request if one exists. This is `[agent]` unless the request is a comment you can link.

### Reviewers

1. Plan review: how many reviewers ran, and whether each had a context separate from the one that wrote the plan. `[agent]`.
2. Code review: each reviewer's ID, model name, and state from the run's `run.json` in the state directory (`wfctl state-dir`, under `reviews/<group>/runs/<n>/`). The state there is `expected` or `unavailable`. An expected reviewer that left a `<id>.md` report in the same folder is `reported`, and one that didn't is `missing`. `[tool]`. Whether each ran in a fresh context is `[agent]`.
3. Code review: check `events.jsonl` in the same state directory for a `review-relay` event with this group and run. `run.json` still lists a relayed reviewer under its configured model, so the event is the only record that another agent stood in for it. Write that reviewer as `relayed` instead of its model name. `[tool]`.

Copy only the ID, the model name, and the state. Never copy a reviewer's command line, an unavailable reviewer's `reason`, or a relay event's `reason`, since any of them can carry a token or a private path.

### Time

1. Code review: `started_at` and `completed_at` from the same `run.json`. `[tool]`. wfctl sets `completed_at` and writes the `review-complete` event together, and only when it finds every expected report, so a run can end with both missing. In #1048, `completed_at` was empty in every `run.json`. If it's empty, write the stamp of the run's last `review-relay` event as the end and say so, or `end unknown (run never marked complete)` when there is none.
2. Plan review: the start and end the agent took with `date -u`. `[agent]`. If it didn't take a start time, write the end time and `start unknown (not recorded)`.

### Record

A link to what the run left behind: the scan file section's heading for a plan review, or the commit the group's review note is on for a code review.

### Feedback

Links to any discussion, decision, or follow-up issue the run produced or answered, such as a PR comment, an issue comment, or an issue filed for a finding left unfixed. Link, never copy. Write `none` if there's nothing.

Keep these out: walkthrough answers, security finding details, and anything from a repository other than wfctl. They stay where they were written.

### Note cost

The minutes it took to write the entry. `[agent]`.

## When to stop

The pilot stops early for a branch if an entry takes more than 5 minutes, or more than two of the six counted fields (Method, Model, Trigger, Reviewers, Time, Record) come back `unknown`. Write the entry anyway, and say in its last line which limit it hit.
