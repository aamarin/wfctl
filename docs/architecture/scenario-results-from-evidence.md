---
status: accepted
diagram: data-flow
governs: design-method, session-continuity, evidence-and-derivation
supersedes: scenario-results-kept-with-state
---

# Scenario results come from saved evidence

## Decision

The live scenario runner works out every result and comparison from what its checks found in the saved evidence, and nothing else changes one. It keeps the evidence and a record of each run in one private folder that every branch of the project shares (`scenario-evidence-stays-local.md`). Each report says whether a result was checked again from the evidence on this machine, or only recorded. The runner also writes a short summary to the tested branch's spec folder, with no transcript text and no cost in it. When a check needs judgment, it stays pending, and an agent can save a recommendation for the maintainer. The recommendation is shown and never counted. The runner can't record the maintainer's own decision yet, because it can't tell a person's answer from one an agent saved. Until it can, a check that only the maintainer can settle never passes.

## Boundary

![Results come from the evidence in the private folder, and the public spec folder gets only counts.](drawings/scenario-results-from-evidence-data-flow.svg)

A solid arrow is a write, and a dotted arrow is a file read later. The red edge is what the runner refuses. The maintainer isn't shown, since nothing here can record their decision yet.

## Context

The runner in #1245 shows whether agents follow wfctl's instructions before and after a change. The two runs can be days apart and come from different branches, so the results have to outlive the worktree that made them. Each run costs money, so losing the evidence means paying again.

`scenario-results-kept-with-state.md` kept full results in the project's state folder, so that they had a backup. Its rules for working out and comparing results still fit, and they're repeated here. What changed is where the evidence is kept, because a transcript can hold a credential and the state folder is pushed. Evidence now stays on one machine. As a result, another machine can have a result that it can't check again, and a report has to say so.

wfctl's repository and its spec store are both public, and a transcript can hold local paths. Claude Code also deletes its transcripts after a set number of days, so a path to its copy stops working.

## Direct baseline

Keep the rules of `scenario-results-kept-with-state.md`, and only move the folder. This needs no labels. However, a comparison on a machine without the evidence would fail, or would show a recorded result as if it had just been checked.

## Owns truth

The runner owns "did the agent follow the rule, and can these two results be compared?" The agent under test shouldn't answer, since it would be grading its own work. The maintainer can't answer the second part from a pass or a fail, because a changed model or setup doesn't show there.

The machine with the evidence owns "does this result still hold under today's checks?" Another machine can't answer, because it has only what was recorded.

Inside the runner, the report works out what the evidence shows: each attempt's results, which failures still count, and what's still open. The comparison shouldn't answer any of that, since two answers to one question can disagree. It takes the results that a report of each run shows, checks that every attempt qualifies, and counts them.

The maintainer owns "was this reply good enough?" when a check needs judgment. The runner can't answer, because no file or command settles it. An agent shouldn't answer either, since it would be approving work that's reserved for a person. It can recommend an answer, which names the evidence it read and the version of the checks.

## What each attempt saves

The evidence, which never leaves the machine:

1. The transcript, the starting state, the archive of changed files, and each version of the files in the test repository's spec and state folders. The files at the end can't show text that was written and then removed. The archive leaves out only the skills wfctl installed, since their hash identifies them.
2. The record of every program the session started, compressed. It leaves out the other files the session opened, unless the record was cut off.
3. What each check quoted, every recommendation with its note, refused commands, warnings, and error text.

The record, which can sync:

1. The wfctl commit, and the hash of its installed instructions.
2. The scenario, and the hashes of its starting repository, prompts, and allowed tools.
3. The model and settings requested, whether the transcript showed that model, and the Claude Code version.
4. The attempt's number, how many attempts were planned, when each one started, and why one stopped or doesn't count, as a name from a list.
5. What each check found, the hash and the commit of the checks that found it, and when. Checking again adds a result and never replaces one.
6. The cost of each session, from $0 to $1,000 with 4 decimals, or unknown.
7. The digest of the evidence.

Each attempt has its own folder. The runner never overwrites or deletes one.

If a value breaks its rule, the record keeps a predefined reason and the validated cost instead, and the runner says so. The evidence isn't affected.

An attempt that stops early still leaves its folder, and it never reads as a pass. If the agent had already broken a rule, or left out work it had the chance to do, the attempt reads as a failure and still says why it stopped. Otherwise, it reads as not run.

If nothing proves that the session used only the tested wfctl, the attempt reads as not run, even if the agent broke a rule. The report still lists an approval the agent tried in it, without counting it.

## Recorded and checked again

The runner works out one of three labels each time it prints a report:

1. **Checked again here.** This machine has the evidence, its digest matches the record, and today's checks gave this result.
2. **Recorded.** The result is what the runner saved. The report gives the date and the version of the checks, and says whether the evidence is on this machine.
3. **Evidence changed.** The files are here, and their digest doesn't match. The recorded result still shows, and the runner refuses to check that attempt again.

"Recorded" doesn't mean wrong. It means that nobody can confirm the result on this machine.

## When two runs can be compared

If wfctl can't establish that a comparison is valid, it explains why and stops. It exits 2 and prints no counts.

1. The starting repository, the prompt, the model, and the settings must match. Otherwise, the runner says which one differs. If only the Claude Code version differs, the runner compares the runs and prints a warning. Claude Code updates often, so refusing would rule out most comparisons made on different days.
2. Every attempt in both runs must have a decided result that today's checks gave from its complete evidence on this machine. These attempts don't qualify:
   1. One whose evidence is missing, changed, or incomplete, whose run has no record, or that has a value the record refused.
   2. One that never started, never ended, stopped early, or had an invalid setup, or one where Claude Code refused a command and nothing after it succeeded.
   3. One whose sessions never named their model.
   4. One with a check that broke, a check this version doesn't know, or a failure that only earlier checks found. That includes a failure of a check that was removed, and one that today's version of the check can't confirm or clear.
   5. One that's undecided, because a check waits for the maintainer or its condition never came up. A failure that today's checks found decides an attempt even if another check is open. However, a known failure doesn't decide an attempt that also waits for the maintainer, since their answer could still be a failure nobody expected.
3. One attempt that doesn't qualify stops the whole comparison, and the runner names each one. It never compares the rest, uses a recorded result in place of evidence, or looks for an older version of the checks.
4. The comparison shows counts for each scenario, such as 0 of 3 and 3 of 3. It exits 1 if a failure stands in either run, and 0 otherwise, as a report does.

Checking a run again starts no agent session, and the earlier result stays visible beside the new one. An earlier failure still counts until the check itself finds a pass. If the later check says that its condition never came up, that alone doesn't clear the failure. Once it's cleared, only a new failure counts, even if a later check can't tell. The failure and the reason it was cleared both stay listed in the report, and so does every recommendation on the machine that has it. This covers looks at one saved attempt, so a pass in another attempt clears nothing.

## Considered

- **Refuse to show a result without its evidence.** Every result shown could then be confirmed. We didn't choose this because losing a machine would erase the history that the record exists to keep.
- **Show recorded results with no label.** The report is shorter. We didn't choose this because a reader would take a result from an old or mistaken check as current.
- **Copy evidence to the machine that needs it.** Every machine could check every run. We didn't choose this because the evidence can hold credentials.
- **Count the verdict an agent saves for the maintainer.** The agent asks in chat and saves the answer, so the maintainer types nothing. We didn't choose this because nothing checks that the maintainer answered. In a test on made-up data, an agent saved a passing verdict that nobody had given, and the report showed a pass.
- **Compare what can still be compared.** The runner would use recorded results, an older version of the checks that both runs have, or only the variants that qualify. We didn't choose this because each case needed its own rules and explanations. Reviews kept finding cases they missed, including comparisons that succeeded on results nobody could confirm. We'll reconsider it only if use shows a need.
- **A database.** We didn't choose this because twelve scenarios with a few attempts each fit in plain files that a person can open.

## Consequences

1. A baseline should be checked again before its machine is retired, so its last recorded results come from current checks.
2. If a run loses its evidence, it can't be compared anymore. Its report still shows what was recorded. If nobody can recover the evidence, only a new run of the scenario can replace it, and that run costs money.
3. Two runs on different machines can't be compared, since evidence never moves.
4. Only the machine with the evidence adds to a run's record, so two machines don't edit the same file.
5. The evidence can hold review reports, which `review-reports-stay-local.md` keeps on the machine. It stays there too.
6. The files aren't protected from someone who sets out to edit them, and that includes the agent being tested, which runs under the same account. The digest shows evidence that changed after the run. If only a result in the record changed, the runner uses what the check found, as long as the evidence or the saved quote is still there, and the report says that the record was edited. Both are there for damage and mistakes. They miss a change made during the session, a rewrite of both the evidence and the record, and some edits to the record, such as to a finding's number, ID, time, or check name, or the removal of a check's last finding. Any of these can hide a failure, and an edited ID can carry a short credential written as hex. We accept that, since each one takes a deliberate edit (`scenario-evidence-stays-local.md`).
7. Scenarios 2, 5, 8, 10, 11, and 12 can't pass until the maintainer's decision can be recorded. They can still fail. Until then, a run of one of them can only be compared if every attempt has a failure that isn't a known one. Otherwise, it stops the comparison of any scenarios run with it. The separate work on approvals decides how to record one.
8. A mistaken failure stays a failure until a corrected check finds a pass, even if the maintainer says in chat that it was a mistake.

## Log

- 2026-12-31  proposed    — #1432: evidence stays on one machine, so a report has to say which results were checked again
- 2026-12-31  accepted    — approved at the permission prompt · drawing drawings/scenario-results-from-evidence-data-flow.svg sha256:8ea20e9e69d6
- 2027-01-01  amended     — #1432: a comparison uses the results that each run's report shows, and no longer looks for an older version of the checks that both runs have
- 2027-01-01  amended     — #1432: a comparison stops unless today's checks decided every attempt from its complete evidence, and undetected edits to a finding's number or ID are an accepted limit
- 2027-01-01  amended     — #1432: a failure that only older checks found stops a comparison, and deliberate edits to saved evidence and results are an accepted limit, including by the agent being tested
- 2027-01-01  amended     — #1432: a known failure doesn't decide an attempt that also waits for the maintainer, and the list of attempts that don't qualify names two more. The runner already applied all of it
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/scenario-results-from-evidence-data-flow.svg sha256:8ea20e9e69d6
