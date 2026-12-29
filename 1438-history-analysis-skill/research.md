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
- **Missing history**: `git clone --mirror` of a shallow clone succeeds and hides the earlier commits with their authors, which we reproduced on a made-up repository on 2026-12-29. So the scripts ask Git whether the original is a shallow or partial clone, and run `git fsck --connectivity-only` on the copy. They also turn off Git's replacement objects, which can hide a commit.
- **Limit**: It can't find private content with nothing marking it (threat I11), or a mention of AI help in words it doesn't know (threat T6). The record accepts both. It also can't tell that a branch was never fetched, or was deleted everywhere.

## 3. How exports are read

- **Decision**: Accept the JSON that `gh` and Gerrit already print. For GitHub, that's `gh pr view --json` for the pull request and its reviews, and `gh api` for the line-by-line comments, since `gh pr view` has no field for them. `gh api` also lists the issues and the accounts that wrote in them. The issues are read only for those accounts. For the made-up Gerrit reviews, it's the output of `gerrit query --format=JSON` with patch sets and comments.
- **Rationale**: The developer makes the export, so the analysis skill needs no login and contacts nobody. A missing pull request or issue list leaves the whole project out, since a part nobody can see could hold someone else's work.
- **How a missing part is found**: `gh api --paginate` lists every issue and pull request with its number, since GitHub numbers them together. Each pull request in that list needs its export. A number that's in neither one may be a discussion or a deleted issue, so the developer says which. A project with a GitHub address or a merge message that names a pull request, and no exports, is left out. If the newest items are missing from the list, the scripts can't tell.
- **Alternatives considered**: Calling either service from the scripts. That would be a collection service, which #1438 leaves out.

## 4. Where the agent saves its sessions

- **Decision**: Each known agent has fixed settings that make it save its sessions in `run/agent/`, and the source list only names the agent. For Claude Code, that's `CLAUDE_CONFIG_DIR` for settings and sessions, and `CLAUDE_CODE_TMPDIR` for temporary files. Both are documented at https://code.claude.com/docs/en/env-vars.
- **Rationale**: Deleting `run/` then deletes the sessions too, which is a rule a test can check. It also starts the agent without the developer's other instructions and notes, which is the clean session #1438 asks for.
- **Alternatives considered**: Deleting from the agent's usual folder, which risks other projects' sessions and ties the scripts to one agent. Turning off session saving, which other agents may not support.
- **Not checked yet**: We read the documentation and didn't run it. The rule that no evidence outlives a run depends on it, so the first approved agent run checks it before anything else. Until then, `analyze` refuses real projects. If `run/agent/` has no session file when the agent ends, it deletes the run and says so. The protection in section 10 also leaves the agent no other lasting place to write.
- **Cost**: The developer may have to sign in again for each run.

## 5. How a run deletes its own evidence

- **Decision**: One command stays open from the source list to the saved result, and deletes `run/` however the run ends. The private folder is at one fixed place.
- **Rationale**: Closing the terminal has to delete the evidence, so something has to be running at every point. With separate commands for the start and the end, nothing would be running between them. The fixed place lets the next start find a crashed run, even if its source list has changed.
- **What we tried**: A stand-in on Linux on 2026-12-28 cleaned up after all 80 closed terminals, 25 presses of Ctrl-C, and 5 requests to end. After `kill -9`, the agent could keep running, so the next start ends it first. That stand-in covered only the time while the agent runs, and not the `send` and `save` prompts. It ran without the protection in section 10.
- **Ending the agent after a crash**: The agent runs in its own process space, which Linux ends when `analyze` does. This hasn't been tried. As a fallback, the program around the agent holds `run/agent.lock` open, so the next start can find it without a saved process ID, which could belong to another program by then.
- **Alternatives considered**: A daily job through cron, systemd, or launchd, which the maintainer doesn't want at this stage. Keeping the evidence until a storage date, which the maintainer turned down.
- **Limit**: After a crash, the content stays until the next start. The record accepts this (threat I16).

## 6. How a person at a terminal is checked

- **Decision**: Both input and output have to be a terminal, and the developer types a whole word. wfctl's own person-only commands use the same check.
- **Rationale**: It stops a script or an agent that pipes in an answer.
- **Typing for the developer**: On older Linux settings, a program can put keys into the terminal it shares, so an agent could type `save`. Both commands refuse unless `/proc/sys/dev/tty/legacy_tiocsti` is `0`, which exists since Linux 6.2, and clear waiting input before each question.
- **Limit**: An agent outside the protection can fake a terminal on purpose. The records accept this (threat E2 in each).

## 7. How #1371's rules are used

- **Decision**: One module, `_rules.py`, loads `evidence_rules.py` by path and turns our data into its labels. If the file is missing, every command that needs it stops.
- **Rationale**: Its folder name can't be imported, and #1371's own test loads it the same way. One module means the approved version replaces the draft in one place.
- **What the script leaves to us**: It doesn't cover the threshold of three, what the personalized skill may contain, or how many runs reach a model. `_rules.py` applies the threshold, and `_finish.py` checks the contents. Nothing here limits the number of runs, since that limit belongs to #1305's evaluation.
- **Version**: `ba5eee4a`, which the maintainer approved on 2026-12-29 for the first evaluation. It takes a date as before or after the cutoff, so `_rules.py` compares each change's latest date with January 1, 2023.
- **If a later version widens the limits**: The cutoff, the condition on other contributors, and the AI question are applied only in `_rules.py`.
- **Dependency**: The file is on #1371's branch and not on `main`. Work that needs it waits for that merge, and the rest doesn't.

## 8. How layout-only changes are found

- **Decision**: Python's own parser for Python files. For other languages, the developer is asked whether anything required the change, which FR-028 needs anyway.
- **Rationale**: No requirement needs a check for every language, and a formatter is something the developer can name.
- **Alternatives considered**: `difftastic`, required or optional. Requiring it adds an install step for every developer. As an option, it needs its own report line and tests, for a question the developer answers either way.

## 9. What a personalized skill needs so wfctl can activate it later

- **Decision**: Each rule gets a fixed ID and one or more kinds of engineering decision, on its marker line. It names no wfctl step.
- **Rationale**: A marker line costs a few words and keeps the kinds out of the text an agent follows. The mapping from a step to the kinds belongs to wfctl, which owns the steps.
- **What exists today**: wfctl stores the current step and names one command for it. Its `UserPromptSubmit` hook repeats short reminders for installed skills on every message, and they're the same at every step. No hook runs at session start or after a compaction.
- **Alternatives considered**: Naming wfctl steps in each rule, which breaks when a step is renamed and means nothing to other tools. A separate index file, which would be a second copy that `discard` also has to delete.
- **For whoever builds activation**: Read the file from its own path each time and keep no copy. Otherwise, a rule stays in use after `discard`.

## 10. How the agent is kept to the approved material

- **Decision**: Start the agent inside bubblewrap, an existing Linux tool that shows a program only the files it's given. `analyze` tests it before it reads a project and again just before the agent starts, and refuses if either test fails.
- **Rationale**: It covers the whole agent, with every program the agent starts. It needs no service, and it can also end everything inside when `analyze` ends.
- **What we tried**: Landlock, which is built into Linux, on made-up files on 2026-12-29. It blocked direct reads, but `systemd-run --user --pipe --wait cat <file>` still opened a blocked file, because this Linux version can't use Landlock to restrict connections to other programs on the machine.
- **Alternatives considered**: Claude Code's own sandbox, which covers only the shell commands it runs. A container, which needs a service or an image to maintain. A separate user account, which needs an administrator for each developer and doesn't end the agent.
- **Not checked yet**: bubblewrap isn't installed on this machine, so nothing about it has been tried. Installing it needs an administrator, and Ubuntu 24.04 also needs a profile that allows it. The first approved run shows whether the actual agent works inside it.
- **Limit**: The network stays open, so the agent can reach services on this machine that listen on it. The agent's own sign-in is inside. Linux and bubblewrap are trusted.

## 11. Which synced folders are recognized

- **Decision**: After following links, a parent folder named `Dropbox`, `OneDrive`, `Google Drive`, `Nextcloud`, `ownCloud`, or `pCloudDrive`, or one that holds Syncthing's `.stfolder`. They're in one list.
- **Rationale**: These are the usual names and markers. The usage guide tells the developer to check for others.
- **Limit**: A renamed folder or another tool isn't recognized (threat I15).
