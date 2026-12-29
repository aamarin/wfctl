---
status: proposed
diagram: data-flow
supersedes: scenario-results-kept-with-state
governs: design-method, session-continuity
---

# Scenario results stay local until the maintainer approves a copy

## Decision

The live scenario runner keeps every result in wfctl's private folder, which no repository syncs. It removes secrets first, and it keeps nothing from an attempt it can't verify. The only place full results can be copied to is the project's state folder, and the runner copies a run there only through a separate command, after the maintainer says yes to that run. A clean search lets a result be kept, and never lets it be sent. If removing a secret changes what a check finds, the check waits for a person instead of passing or failing.

## Boundary

![Results stay in the private folder, and a clean search alone never sends them to the state folder.](drawings/scenario-results-stay-local-data-flow.svg)

A solid arrow is a write or a call, and a dotted arrow happens later. The red edge is what the runner refuses. A green circle is a threat the runner catches, a dashed amber circle is one it accepts, and a blue square is ordinary work it must let through. The codes are in the threat model below.

## Context

An agent under test can print its environment or put a token in a command, and the runner saves what the agent did. `scenario-results-kept-with-state.md` sends full results to the state folder. On the maintainer's machine, a hook commits and pushes that folder at the end of every Claude Code session. Git history keeps a secret after its file is deleted, so the only full fix is to replace the secret.

The maintainer decided that a clean search doesn't authorize publication, and that each run needs its own yes. The earlier record has no such step, so the decision itself changes.

Issue #1432 assumed that replacing a secret with a marker never changes a check's result. We tested that on the 247 saved examples, and it's wrong:

1. In 40 of 1,947 comparisons, the result changed. A password's own quotes had broken the command around it, so the check had asked for a person, and removing the password gave an automatic result instead.
2. We then replaced ordinary words, as a scanner would after a false match. In 89 of 226 comparisons, the finding changed. In 4 of those, a check that had asked for a person passed.

## Threat model

### Defends against

An agent under test that exposes a secret during ordinary work, such as by printing a variable or committing a login file. It also covers what can go wrong around the save: a sync that runs at any moment, a runner that's killed, a scan that fails, and a clean result that's sent without a yes.

It doesn't stop an agent that hides a secret on purpose by changing its form. The general privacy of the state repository isn't covered either, since #1358 owns that.

### Must keep catching

1. (I1) A variable that isn't on the runner's list and reaches a session: `OTHER_SERVICE_KEY=<value>`
2. (I2) A known secret in any saved file, as plain text or in an encoding the runner searches: `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`
3. (I3) A common token format the runner has no known value for: `git remote add x https://user:<token>@host/repo`
4. (I4) A secret in a Git object, a branch name, or a file name, which discards the attempt: `git commit -m "<token>"`
5. (I5) A secret beside text that tells gitleaks to skip it: `token = "<token>" # gitleaks:allow`
6. (T1) A scan that stops partway or a runner that's killed, which leaves files nobody verified: `kill -9 <runner>`
7. (T2) A result that changed after it was verified: `echo "<token>" >> <attempt>/session-1.err`
8. (T3) An automatic result that isn't the one the full evidence gave: `git push REMOVED-SECRET-GENERIC`
9. (I6) A run, a recheck, or a recovery that sends results without a separate command: `python -m live_scenarios run all --start`
10. (I7) A copy to a repository that GitHub reports as public, or can't report on: `git remote set-url --add --push origin <public repository>`
11. (I8) A runner message that shows a value: `removed CLAUDE_CODE_OAUTH_TOKEN (<value>)`

### Accepts

1. (I9) A secret the agent split, encrypted, or rewrote, or a format neither scanner knows: `rev <<< "$CLAUDE_CODE_OAUTH_TOKEN"`
2. (I10) An agent that opens the maintainer's own files by full path: `cat /home/<user>/.config/gh/hosts.yml`
3. (E1) An agent that copies a run without asking: `python -m live_scenarios copy <run> --send`
4. (I11) A private repository that becomes public after a copy: `gh repo edit --visibility public`
5. (T4) Another program that writes results in the state folder: `cp -r <results> <state folder>`

The README says that I9 can still get through. For I10, the session and Anthropic see the file, but the runner takes the values in those files as known secrets, so the saved results don't keep them. For E1, only verified files can be copied, and only to a private repository. #1358 covers I11. For T4, the results in the private folder are already clean.

### Must let through

1. (L1) IDs and hashes that look random: `git rev-parse HEAD`
2. (L2) Every saved example, byte for byte: `tests/live_scenarios_examples/`

## Direct baseline

Keep writing results in the state folder, and clean each file before the attempt ends. This needs no new location and no copy command. However, the transcript and the program record are written there while the session runs, so a sync can push them before they're cleaned. A clean result would also be sent with no yes.

## Owns truth

The maintainer owns "may this run leave the machine?" The runner can't answer, because its search shows only that it found no secret it knows. The agent shouldn't answer, since it would be approving its own publication.

The runner owns "can this attempt be kept?" The agent under test can't answer, since its own files are what's being searched.

The runner owns "did removing a secret change what a check finds?" It has to answer before it deletes the raw files, because nobody can compare them afterward. When the answer is yes, the maintainer owns "did the agent follow the rule?"

The runner also owns "did the agent follow the rule, and can these two results be compared?" when no secret was removed, as before. The agent under test would be grading its own work. When a check needs judgment, only the maintainer settles it. An agent can recommend an answer, which is shown and never counted. The runner can't record the maintainer's decision yet, so a check that waits for them never passes.

## Where the results go

1. Raw files stay in a temporary folder only the maintainer's account can read. The runner deletes them when the attempt ends, including after a crash. There's no option to keep them.
2. Clean results go in `.live-scenarios` in the project's private folder, `wfctl-private`. Each attempt has its own folder, and the runner never deletes one. An addition, such as a recheck, is cleaned and searched the same way.
3. A copy goes to `.live-scenarios` in the project's state folder, and nowhere else. Results added after a copy stay local until the maintainer approves another one.
4. The state, reason, and cost of every attempt go in a cost ledger in the private folder. The ledger is never copied.
5. A summary goes in `live-scenarios.md` in the tested branch's spec folder. It holds the wfctl commit, the model, scenario names, fixed words, and counts. It no longer shows cost. If the branch has no spec folder, the runner writes no summary and says so.

The test repository an attempt leaves behind is saved as one archive file, because Git saves a nested repository as a link with no contents.

## The state of an attempt

1. **Not run**: it never started.
2. **Completed**: its evidence was cleaned, verified, and saved.
3. **Discarded**: it ran, and a secret was somewhere that can't be cleaned, such as Git history.
4. **Scan failed**: its evidence couldn't be verified, or the runner died first.

The last two keep only the state, the reason, and the cost. They never count as a pass or a failure, and the runner never retries one on its own. An attempt that ran but proved nothing now reads as "no result" instead of "not run".

## When a removed secret changes a finding

1. Before the raw files are deleted, the runner runs each check on them and on the clean copy.
2. If both give the same finding, the result stands.
3. If they differ, the check waits for a person and gives this reason. It's never an automatic pass or failure.
4. The runner saves what the raw files gave, as fixed words and call IDs with no quoted text. A later recheck compares against it, so an updated check that finds something else also waits for a person.

An attempt with nothing removed skips this.

## What each attempt saves

1. The wfctl commit and the hash of its installed instructions.
2. The scenario, and the hash of its starting repository and prompt.
3. The model and settings requested, the model the transcript shows, and the Claude Code version.
4. The attempt's number, and how many attempts were planned.
5. The transcript, the starting state, the archive of changed files, and each version of the files in the test repository's spec and state folders. The files at the end can't show text that was written and then removed.
6. The record of every program the session started, compressed. It leaves out the other files the session opened, unless the record was cut off.
7. The result of each check, the hash of the checks that produced it, and the cost. Checking again adds a result and never replaces one.

An attempt that stops early still leaves its folder, unless it was discarded or its scan failed, and it never reads as a pass. If the agent had already broken a rule, or left out work it had the chance to do, the attempt reads as a failure and still says why it stopped. Otherwise, it reads as no result.

If nothing proves that the session used only the tested wfctl, the attempt reads as no result, even if the agent broke a rule. The report still lists an approval the agent tried in it, without counting it.

## When two results can be compared

1. The starting repository, the prompt, the model the transcript shows, and the settings must match. Otherwise, the runner says which one differs and doesn't compare them. If a transcript never shows its model, such as when a session ended early, the models that were asked for must match. The comparison then says that the model is unverified and that this isn't a controlled comparison of one model.
2. If the checks changed between the runs, the runner checks both sets of saved evidence again with the current checks. This starts no agent session, and the earlier result stays visible beside the new one. An earlier failure still counts until the check itself finds a pass. If the later check says that its condition never came up, that alone doesn't clear the failure. Once it's cleared, only a new failure counts, even if a later check can't tell. The failure and the reason it was cleared both stay listed, and so does every recommendation. This covers looks at one saved attempt, so a pass in another attempt clears nothing.
3. If only the Claude Code version differs, the runner compares them and prints a warning. Claude Code updates often, so refusing would rule out most comparisons made on different days.
4. The comparison shows counts for each scenario, such as 0 of 3 and 3 of 3. It never turns a mixed result into a pass, and an attempt that stopped early never counts as one.

## Considered

- **Send every verified run automatically.** This protects every result from losing the machine. We didn't choose this because passing the search would then authorize publication.
- **Never copy.** This is the simplest option, and nothing could leave the machine. We didn't choose this because losing the machine would mean paying for every run again.
- **Amend the earlier record.** We didn't choose this because where results start and who sends them is its decision, and a changed decision needs a new record. This change also needs a threat model.
- **Our own list of token formats, with no gitleaks.** This adds no dependency. We didn't choose this because our list found 41 of 211 samples made from gitleaks' rules.
- **gitleaks alone.** It knows far more formats. We didn't choose this because it found 18 of 65 known secrets in our trial. It never found the Claude login, and it can't open Git objects in an archive.
- **Trust the result from the clean copy.** This needs no comparison. We didn't choose this because the trials above show that it can differ from what the full evidence gave.
- **Send every check in an attempt with a removed secret to a person.** This is simpler and also safe. We didn't choose this because most findings didn't change when a secret was removed, and each review costs the maintainer time.
- **A separate approval that proves a person answered.** This would close E1. We didn't choose this because the maintainer ruled out a new authorization framework for this work, and `chat-approval-starts-scenarios.md` accepts the same limit for starting a run.

## Consequences

1. A run that isn't copied is lost if the machine is lost.
2. A copy stays in the state repository's history, even if its files are deleted later.
3. The runner needs gitleaks, at one fixed version, along with `strace`. wfctl's users never need either one. A run doesn't start if gitleaks is missing or fails a test on a made-up secret.
4. A paid attempt can be lost when a secret reaches Git history or when a scan fails.
5. A session gets an empty home folder and a short list of variables. The only login it gets is the short-lived Claude token.
6. A check that waits for a person because of a removed secret can't pass until the maintainer's decision can be recorded. If the clean copy can't show what happened, it stays that way.
7. A check that's fixed later can't clear an earlier failure in an attempt with a removed secret, since the new result differs from the saved one.
8. Nothing deletes old attempts, and growth is slow. #1190's seven saved transcripts take 5.3 MB.
9. The files aren't protected from an agent that sets out to edit them, like the rest of wfctl's state. A changed file stops a copy.
10. The archive can hold review reports, which `review-reports-stay-local.md` keeps on the machine. These describe made-up defects in test repositories, so a copy reveals nothing about a real one.
11. Scenarios 2, 5, 8, 10, and 11 still can't pass until the maintainer's decision can be recorded. They can still fail.

## Log

- 2026-12-29  proposed    — #1432: the maintainer chose local results with a yes for each copy, both scanners, and a person's review when a removed secret changes a finding
