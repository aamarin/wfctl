# Research: History analysis skill

The method itself was researched in `docs/architecture/scans/1438-evaluation.md`. This file covers what the plan needed beyond that.

## 1. How the scripts read Git history

- **Decision**: Run the installed `git` through `subprocess`, and read commits and file contents from Git's own object store, never from the working folder.
- **Rationale**: The list and the prepared material both come from one copy, with all of the project's branches. If the original history changes before the developer types `send`, the copy doesn't. A link in the working folder can't lead the scripts to another file.
- **Alternatives considered**: PyDriller, which adds a dependency for something `git log` already prints. Reading the working folder, which can change between the list and the copy.

## 2. How the copies are checked before `send`

- **Decision**: Use Git's own commands on the copy: `git log --all` for every author, committer, and coauthor address, and `git log --all --name-only` for every path the history ever had. The names of AI tools are searched for in the same way, in every change, including the ones the cutoff leaves out. A short list of patterns finds license headers, likely secrets, and confidentiality notices.
- **Rationale**: It runs on this machine with no model and no new dependency. The account list also shows whether anyone else wrote in the project.
- **Alternatives considered**: Following renamed and copied files out of private folders. That was needed only for projects that mix shared and private folders, and those are deferred. A dedicated secret scanner, which adds an install step for a check the developer reviews anyway.
- **Limit**: It can't find private content with nothing marking it (threat I11), or a mention of AI help in words it doesn't know (threat T6). The record accepts both.

## 3. How exports are read

- **Decision**: Accept the JSON that `gh` and Gerrit already print. For GitHub, that's `gh pr view --json` for the pull request and its reviews, and `gh api` for the line-by-line comments, since `gh pr view` has no field for them. `gh api` also lists the issues and the accounts that wrote in them. The issues are read only for those accounts. For the made-up Gerrit reviews, it's the output of `gerrit query --format=JSON` with patch sets and comments.
- **Rationale**: The developer makes the export, so the analysis skill needs no login and contacts nobody. A missing pull request or issue list leaves the whole project out, since a part nobody can see could hold someone else's work.
- **Alternatives considered**: Calling either service from the scripts. That would be a collection service, which #1438 leaves out.

## 4. Where the agent saves its sessions

- **Decision**: The source list's `agent` command starts the agent so that it saves its sessions in `run/agent/`. For Claude Code, that's `CLAUDE_CONFIG_DIR` for settings and sessions, and `CLAUDE_CODE_TMPDIR` for temporary files. Both are documented at https://code.claude.com/docs/en/env-vars.
- **Rationale**: Deleting `run/` then deletes the sessions too, which is a rule a test can check. It also starts the agent without the developer's other instructions and notes, which is the clean session #1438 asks for.
- **Alternatives considered**: Deleting from the agent's usual folder, which risks other projects' sessions and ties the scripts to one agent. Turning off session saving, which other agents may not support.
- **Not checked yet**: We read the documentation and didn't run it. The rule that no evidence outlives a run depends on it, so the first approved agent run checks it before anything else. Until then, `analyze` refuses real projects. If `run/agent/` is empty when the agent ends, it deletes the run and says the sessions were saved somewhere else.
- **Cost**: The developer may have to sign in again for each run.

## 5. How a run deletes its own evidence

- **Decision**: One command stays open from the source list to the saved result, and deletes `run/` however the run ends. The private folder is at one fixed place.
- **Rationale**: Closing the terminal has to delete the evidence, so something has to be running at every point. With separate commands for the start and the end, nothing would be running between them. The fixed place lets the next start find a crashed run, even if its source list has changed.
- **What we tried**: A stand-in on Linux on 2026-12-28 cleaned up after all 80 closed terminals, 25 presses of Ctrl-C, and 5 requests to end. After `kill -9`, the agent could keep running, so the next start ends it first. That stand-in covered only the time while the agent runs, and not the `send` and `save` prompts.
- **Alternatives considered**: A daily job through cron, systemd, or launchd, which the maintainer doesn't want at this stage. Keeping the evidence until a storage date, which the maintainer turned down.
- **Limit**: After a crash, the content stays until the next start. The record accepts this (threat I16).

## 6. How a person at a terminal is checked

- **Decision**: Both input and output have to be a terminal, and the developer types a whole word. wfctl's own person-only commands use the same check.
- **Rationale**: It stops a script or an agent that pipes in an answer.
- **Limit**: An agent can fake a terminal on purpose. The records accept this (threat E2 in each).

## 7. How #1371's rules are used

- **Decision**: One module, `_rules.py`, loads `evidence_rules.py` by path and turns our data into its labels. If the file is missing, every command that needs it stops.
- **Rationale**: Its folder name can't be imported, and #1371's own test loads it the same way. One module means the approved version replaces the draft in one place.
- **What the script leaves to us**: It doesn't cover the threshold of three, what the personalized skill may contain, or how many runs reach a model. `_rules.py` applies the threshold, and `_finish.py` checks the contents. Nothing here limits the number of runs, since that limit belongs to #1305's evaluation.
- **Version**: `ba5eee4a`, which the maintainer approved on 2026-12-29 for the first evaluation. It takes a date as before or after the cutoff, so `_rules.py` compares each change's latest date with January 1, 2023.
- **If a later version widens the limits**: The cutoff, the condition on other contributors, and the AI question are applied only in `_rules.py`.
- **Dependency**: The file is on #1371's branch and not on `main`. Work that needs it waits for that merge, and the rest doesn't.

## 8. How layout-only changes are found

- **Decision**: Python's own parser for Python files. For other languages, `difftastic` if it's installed. Without it, the report says the check didn't run.
- **Rationale**: This is what the evaluation recommended.
- **Alternatives considered**: Requiring difftastic, which adds an install step for every developer.

## 9. What a personalized skill needs so wfctl can activate it later

- **Decision**: Each rule gets a fixed ID and one or more kinds of engineering decision, on its marker line. It names no wfctl step.
- **Rationale**: A marker line costs a few words and keeps the kinds out of the text an agent follows. The mapping from a step to the kinds belongs to wfctl, which owns the steps.
- **What exists today**: wfctl stores the current step and names one command for it. Its `UserPromptSubmit` hook repeats short reminders for installed skills on every message, and they're the same at every step. No hook runs at session start or after a compaction.
- **Alternatives considered**: Naming wfctl steps in each rule, which breaks when a step is renamed and means nothing to other tools. A separate index file, which would be a second copy that `discard` also has to delete.
- **For whoever builds activation**: Read the file from its own path each time and keep no copy. Otherwise, a rule stays in use after `discard`.
