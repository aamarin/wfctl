---
status: accepted
diagram: data-flow
governs: design-method, session-continuity
---

# The state folder keeps scenario results, and specs get a summary

## Decision

The live scenario runner saves each attempt in full, transcript included, in one folder in the project's state folder, shared by every branch. It removes secrets first, and it doesn't store an attempt it can't verify (`scenario-secrets-removed-first.md`). It also writes a short summary to the tested branch's spec folder, with no transcript text in it. The runner works out every result and comparison from the saved evidence, and nothing else changes one. When a check needs judgment, it stays pending, and an agent can save a recommendation for the maintainer. The recommendation is shown and never counted. The runner can't record the maintainer's own decision yet, because it can't tell a person's answer from one an agent saved. Until it can, a check that only the maintainer can settle never passes.

## Boundary

![The state folder keeps the full results, and the public spec folder gets only a summary.](drawings/scenario-results-kept-with-state-data-flow.svg)

A solid arrow is a write, and a dotted arrow is a file read later. The red edge is what the runner refuses. The maintainer isn't shown, since nothing here can record their decision yet.

## Context

The runner in #1245 shows whether agents follow wfctl's instructions before and after a change. The two runs can be days apart and come from different branches, so the results have to outlive the worktree that made them. Each run costs money, so losing the results means paying again.

wfctl's repository and its spec store are both public, and a transcript can hold local paths and text from the user's own Claude settings. Claude Code also deletes its transcripts after a set number of days, so a path to its copy stops working.

The maintainer's state repository is private, and it already holds each branch's session state.

## Direct baseline

Keep saving results in each branch's own state folder, as #1190 did. This needs no new location. However, comparing two branches means finding the other branch's folder, and a reader of the spec sees no result.

## Owns truth

The runner owns "did the agent follow the rule, and can these two results be compared?" The agent under test shouldn't answer, since it would be grading its own work. The maintainer can't answer the second part from a pass or a fail, because a changed model or setup doesn't show there.

The maintainer owns "was this reply good enough?" when a check needs judgment. The runner can't answer, because no file or command settles it. An agent shouldn't answer either, since it would be approving work that's reserved for a person. It can recommend an answer, which names the evidence it read and the version of the checks.

## Where the results go

1. The full results go in `.live-scenarios` in the project's state folder, beside `.issues`. The name starts with a dot because wfctl reads any other folder there as a branch.
2. Each attempt has its own folder. The runner never overwrites or deletes one.
3. The test repository an attempt leaves behind is saved as one archive file. Git saves a nested repository as a link with no contents, so a plain copy would lose its files. `wfctl store state` also leaves out anything under a `reviews` folder, which some scenarios create.
4. The summary goes in `live-scenarios.md` in the spec folder. It holds the wfctl commit, the model, and each scenario's counts and cost. If the tested branch has no spec folder, the runner writes no summary and says so.

The runner publishes nothing. The full results reach the private repository when the state folder is next pushed, and the summary is published when the branch's specs are stored.

## What each attempt saves

1. The wfctl commit and the hash of its installed instructions.
2. The scenario, and the hash of its starting repository and prompt.
3. The model and settings requested, the model the transcript shows, and the Claude Code version.
4. The attempt's number, and how many attempts were planned.
5. The transcript, the starting state, the archive of changed files, and each version of the files in the test repository's spec and state folders. The files at the end can't show text that was written and then removed.
6. The record of every program the session started, compressed. It leaves out the other files the session opened, unless the record was cut off.
7. The result of each check, the hash of the checks that produced it, and the cost. Checking again adds a result and never replaces one.

If the runner can't verify that an attempt's secrets were removed, it stores nothing the session produced. The run's record, `run.json`, keeps a predefined reason and the cost, and the attempt reads as not run.

An attempt that stops early still leaves its folder once it's verified, and it never reads as a pass. If the agent had already broken a rule, or left out work it had the chance to do, the attempt reads as a failure and still says why it stopped. Otherwise, it reads as not run.

If nothing proves that the session used only the tested wfctl, the attempt reads as not run, even if the agent broke a rule. The report still lists an approval the agent tried in it, without counting it.

## When two results can be compared

1. The starting repository, the prompt, the model the transcript shows, and the settings must match. Otherwise, the runner says which one differs and doesn't compare them. If a transcript never shows its model, such as when a session ended early, the models that were asked for must match. The comparison then says that the model is unverified and that this isn't a controlled comparison of one model.
2. If the checks changed between the runs, the runner checks both sets of saved evidence again with the current checks. This starts no agent session, and the earlier result stays visible beside the new one. An earlier failure still counts until the check itself finds a pass. If the later check says that its condition never came up, that alone doesn't clear the failure. Once it's cleared, only a new failure counts, even if a later check can't tell. The failure and the reason it was cleared both stay listed, and so does every recommendation. This covers looks at one saved attempt, so a pass in another attempt clears nothing. If a secret was removed from an attempt, a later look counts only when it finds what the first one found. Otherwise, the check waits for the maintainer.
3. If only the Claude Code version differs, the runner compares them and prints a warning. Claude Code updates often, so refusing would rule out most comparisons made on different days.
4. The comparison shows counts for each scenario, such as 0 of 3 and 3 of 3. It never turns a mixed result into a pass, and an attempt that stopped early never counts as one.

## Considered

- **A folder outside the state folder, on one machine only.** This keeps every transcript local. We didn't choose this because the results would have no backup, and losing the machine would mean paying for the runs again.
- **Everything in the spec folder, beside the measurements.** Measurements hold only facts, such as token counts and times. We didn't choose this because wfctl's spec store is public and the full results include transcripts.
- **Only the summary.** It's safe to publish. We didn't choose this because a summary can't be checked again when a check turns out to be wrong, so fixing a check would mean paying for the runs again.
- **Count the verdict an agent saves for the maintainer.** The agent asks in chat and saves the answer, so the maintainer types nothing. We didn't choose this because nothing checks that the maintainer answered. In a test on made-up data, an agent saved a passing verdict that nobody had given, and the report showed a pass.
- **A database.** We didn't choose this because eleven scenarios with a few attempts each fit in plain files that a person can open.

## Consequences

1. A transcript that's been pushed stays in the state repository's history, even if its folder is deleted later.
2. A user whose state folder isn't a Git repository has the full results on one machine only.
3. The archive can hold review reports, which `review-reports-stay-local.md` keeps on the machine. The scenarios' reports describe made-up defects in test repositories, so pushing them reveals nothing about a real one. The runner archives only the repositories it built, never a real project's reports.
4. Nothing deletes old attempts. #1190's seven saved transcripts take 5.3 MB, and the record of started programs adds about 0.2 MB for a ten-minute session, so growth is slow.
5. The files aren't protected from an agent that sets out to edit them, like the rest of wfctl's state.
6. Scenarios 2, 5, 8, 10, and 11 can't pass until the maintainer's decision can be recorded. They can still fail. The separate work on approvals decides how to record one.
7. A mistaken failure stays a failure until a corrected check finds a pass, even if the maintainer says in chat that it was a mistake.
8. A paid attempt can be lost, because one that can't be verified isn't stored.

## Log

- 2026-12-23  proposed    — #1245: the maintainer chose the state folder for full results and the spec folder for a summary
- 2026-12-23  accepted    — approved at the permission prompt · drawing drawings/scenario-results-kept-with-state-data-flow.svg sha256:09deff5fbc30
- 2026-12-25  amended     — #1245: a verdict counts only for what the maintainer read, results are only added, a failure stays listed, a stopped attempt is never a pass, runs whose model was never shown are compared with a warning, and each version of a spec or state file is saved
- 2026-12-26  amended     — #1245: each attempt also saves the record of the programs its session started
- 2026-12-27  amended     — #1245: an attempt reads as not run when nothing proves it used only the tested wfctl, and still lists an approval the agent tried
- 2026-12-27  amended     — #1245: a pass clears an earlier failure of the same attempt for good, a condition that never came up doesn't clear one, and the maintainer can correct a mistaken failure to not run
- 2026-12-27  amended     — #1245: a question names each failure its answer would clear, a verdict clears no other one, a verdict that was taken back stays listed without counting as a failure, and an earlier failure it had cleared counts again
- 2026-12-27  amended     — #1245: an answer an agent saves is a recommendation that changes no result, only a check's own pass clears a failure, and a check that needs the maintainer stays pending until their decision can be recorded
- 2026-12-27  accepted    — approved at the permission prompt · drawing drawings/scenario-results-kept-with-state-data-flow.svg sha256:274057c54af7
- 2026-12-29  amended     — #1432: secrets are removed before an attempt is stored, one that can't be verified leaves only a reason and its cost, and a later look can't settle a check that a removal changed
- 2026-12-30  accepted    — confirmed with --yes at a terminal · drawing drawings/scenario-results-kept-with-state-data-flow.svg sha256:274057c54af7
