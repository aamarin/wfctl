# Research: History analysis skill

The method itself was researched in `docs/architecture/scans/1438-evaluation.md`. This file covers what the plan needed beyond that.

## 1. How the scripts read Git history

- **Decision**: Run the installed `git` through `subprocess`, and read commits and file contents from Git's own object store, never from the working folder.
- **Rationale**: The approved list can then be tied to exact commit and content IDs. If the history changes before the developer types `send`, the IDs no longer match and `prepare` stops. A link in the working folder can't lead the scripts to another file.
- **Alternatives considered**: PyDriller, which adds a dependency for something `git log` already prints. Reading the working folder, which can change between the list and the copy.

## 2. How renamed and copied files are followed

- **Decision**: Use Git's own rename and copy detection (`git log --name-status -M -C --find-copies-harder`). A file is held back if any earlier path of it was in a folder that isn't shared.
- **Rationale**: The research run showed it works on copies. It catches the plain case, where the file moves in one commit.
- **Alternatives considered**: Comparing every file with every private file. Slower, and it would read private content for longer than needed.
- **Limit**: Code pasted into a new file inside a larger edit isn't detected. The record accepts this (threat I9).

## 3. How exports are read

- **Decision**: Accept the JSON that `gh` and Gerrit already print. For GitHub, that's `gh pr view --json` for the pull request and its reviews, and `gh api` for the line-by-line comments, since `gh pr view` has no field for them. For Gerrit, it's `gerrit query --format=JSON` with patch sets and comments.
- **Rationale**: The developer makes the export, so the analysis skill needs no login and contacts nobody.
- **Alternatives considered**: Calling either service from the scripts. That would be a collection service, which #1438 leaves out.

## 4. How the agent's sessions stay within reach of `remove`

- **Decision**: The guide tells the developer to start their agent so it saves its sessions in `agent/` inside the private folder. For Claude Code, that's `CLAUDE_CONFIG_DIR` for settings and sessions, and `CLAUDE_CODE_TMPDIR` for temporary files. Both are documented at https://code.claude.com/docs/en/env-vars.
- **Rationale**: `remove` then changes only the private folder, which is a rule a test can check. It also starts the agent without the developer's other instructions and notes, which is the clean session #1438 asks for.
- **Alternatives considered**: Deleting from the agent's usual folder, which risks other projects' sessions and ties the scripts to one agent. Turning off session saving, which loses the conversation on a restart.
- **Not checked yet**: We read the documentation and didn't run it. The first approved agent run checks which files land there. If `agent/` is empty after a run, `remove` says the sessions were saved somewhere else.
- **Cost**: The developer may have to sign in again for that folder, and again after a removal.

## 5. When an ended permission takes effect

- **Decision**: For content nobody permitted, at once: `prepare` starts the agent, stays open beside it, and deletes when the agent writes a stop note. For a permission that was granted and ended later, at the next command. No scheduled job. The prepared folder and `SKILL.md` open with the earliest storage date, so an agent that follows its instructions stops using them after it.
- **Rationale**: The agent can't delete its own session for good, because it's still running and saves the content again. A script beside it can, once the agent has ended. A withdrawal starts with a person, so a job would help only when a date passes. It would also delete the developer's hand edits with nobody watching, and need its own setup on each operating system.
- **Alternatives considered**: A daily job through cron, systemd, or launchd. Deleting the prepared changes and sessions when `finish` ends, which would mean sending the history again to answer one deferred question.
- **Limit**: If no command runs, the material stays, and an agent can still read it. The record accepts this (threats I13 and I14). If `prepare` is killed after a stop note, the next command finishes the deletion (threat I17).

## 6. How a person at a terminal is checked

- **Decision**: Both input and output have to be a terminal, and the developer types a whole word. wfctl's own person-only commands use the same check.
- **Rationale**: It stops a script or an agent that pipes in an answer.
- **Limit**: An agent can fake a terminal on purpose. The records accept this (threat E2 in each).

## 7. How #1371's rules are used

- **Decision**: One module, `_rules.py`, loads `evidence_rules.py` by path and turns our data into its labels. If the file is missing, every command that needs it stops.
- **Rationale**: Its folder name can't be imported, and #1371's own test loads it the same way. One module means the approved version replaces the draft in one place.
- **Gap**: The script doesn't cover periods, the threshold of three, granting a permission again, or deleting a limit. `_rules.py` applies those from the procedure's text, and #1371's final text decides them.
- **Dependency**: The file is on #1371's branch and not on `main`. Work that needs it waits for that merge, and the rest doesn't.

## 8. How layout-only changes are found

- **Decision**: Python's own parser for Python files. For other languages, `difftastic` if it's installed. Without it, the report says the check didn't run.
- **Rationale**: This is what the evaluation recommended.
- **Alternatives considered**: Requiring difftastic, which adds an install step for every developer.

## 9. What a personalized skill needs so wfctl can activate it later

- **Decision**: Each rule gets a fixed ID and one or more kinds of engineering decision, on its marker line. It names no wfctl step.
- **Rationale**: `remove` already needs a marker line for each rule, so this adds a few words to a line that exists. The mapping from a step to the kinds belongs to wfctl, which owns the steps.
- **What exists today**: wfctl stores the current step and names one command for it. Its `UserPromptSubmit` hook repeats short reminders for installed skills on every message, and they're the same at every step. No hook runs at session start or after a compaction.
- **Alternatives considered**: Naming wfctl steps in each rule, which breaks when a step is renamed and means nothing to other tools. A separate index file, which would be a second copy that `remove` has to keep in step.
- **For whoever builds activation**: Read the file from its own path each time and keep no copy. Otherwise, a withdrawn rule stays in use after `remove`.
