# Contract: the two commands

Each one runs from a clone of this repository, as `python3 -m history_analysis analyze` or `python3 -m history_analysis discard`. Each needs a person at a terminal, and each first finishes any deletion that a crash left behind. Nothing runs after a command exits.

| Exit | Meaning |
| --- | --- |
| 0 | Finished |
| 1 | Refused, or the run was stopped and deleted |
| 2 | A deletion is unfinished, and the output says what's left |

## `analyze`

With `--example`, it builds the made-up projects in `run/` and uses their own source list. An example run is never counted as discarded.

1. With no `sources.toml`, it writes a blank one with every permission empty, and stops. Each run needs a new one.
2. It checks the private folder's location and the agent, refuses if a finished report is there, and refuses each project that fails FR-006.
3. It copies each project with all of its branches, leaves out a project with a part it couldn't copy, and lists every account that wrote anything in the rest. It asks whose each unlisted account is. If one is or may be another person's, it deletes the run.
4. It leaves out changes by date, bot, and file type, and leaves out a project with a sign of early AI help. It then prints what would be sent, what stays behind and why, what the check found, the counts by project, and each discarded run's kind of reason.
5. The developer types `send` or `finish`. After `finish`, nothing is sent, and it writes a report that says there wasn't enough to go on. After `send`, it prepares the material, starts the agent in the same terminal, and waits until the agent ends.
6. It checks every quote, count, and answer, and drops what fails, with the reason. It then shows the report, and each rule and description beside the developer's recorded words. It reminds them to check for private details and names that a script can't recognize.
7. The developer types `save` to keep what was shown, or `back` to start the agent again on the same material.
8. After `save`, it deletes everything else in `run/`, checks that it's gone, and moves the two files to `result/`.

If a sign of early AI help turns up while the agent runs, that project counts toward nothing, and the run goes on. At any point, a stop note, a copy that can't be read, Ctrl-C, a closed terminal, or a request to end takes it straight to deleting the run. It asks for nothing, and doesn't need a working terminal to finish.

| Situation | Output |
| --- | --- |
| Nothing can be sent | `Nothing to send. No project in sources.toml has every answer and permission it needs.` |
| A project is refused | `ledger: refused. You said someone else wrote in it.` |
| Another person's account turns up | `sam@example.com wrote a comment in ledger, and you said that's another person. I deleted this run, and nothing was sent. Start again without ledger.` |
| AI helped before 2023, or may have | `atlas: left out. AI helped, or may have helped, with work from before 2023.` |
| A part can't be copied | `atlas: left out. Pull request 12 isn't in its export.` |
| Public and private projects together | `Run your public projects first. Add private ones only after that run finds too little, and set public_ran_short.` |
| The counts, before `send` | `ledger: 41 changes to analyze, 17 left out by date, 3 by a bot. A rule needs 3 separate choices. Type send, or finish if this isn't enough.` |
| The developer typed `finish` | `Nothing was sent. Saved report.md, which says there wasn't enough to go on.` |
| Nobody at a terminal | `This needs you at a terminal. Nothing was sent.` |
| The private folder can be shared | `~/.local/share/history-analysis is inside a Git repository. Nothing was read.` |
| A finished report or `SKILL.md` is there | `You have a finished report or SKILL.md, so nothing was started. A new run needs them discarded first.` Then the `discard` warning below |
| Another run is open | `An analysis is already open in another terminal.` |
| The agent wrote a stop note | `The agent reported content that is or may be private, so I ended it and deleted this run. Your projects are unchanged.` Then the list of what it can't remove |
| The developer stopped the run | `Stopped. Everything from this run is deleted.` |
| A crash left a run behind | `Deleting a run that was interrupted.` It ends the agent first if it's still running |
| A deletion fails | `I couldn't delete run/copies/ledger. Nothing else will be read until it's gone.` It exits with 2 |
| No rule is supported | `No preference has enough evidence. The report has <n> questions.` |
| A quote isn't in its change | `Candidate <id> cites a line that isn't in <change>. It won't be saved.` |
| A rule or description names a private project, or a name in `never_write` | `<id> names <name>. Type back to have the agent reword it.` |
| A rule no longer holds, or wasn't asked about | `<id> stays in the report. You haven't said that it still holds.` |
| A description explains no saved rule | `<id> stays in the report. None of the rules it explains is being saved.` |
| Text is copied from a source | `Candidate <id> repeats text from <change>. Type back to have the agent reword it.` |
| The agent hasn't been tested | `I don't know where this agent saves its sessions, so I can't delete them afterward. Nothing was read.` |
| `run/agent/` is empty when the agent ends | `Your agent saved its sessions somewhere else, so I deleted this run. Delete the sessions there.` |
| Finished | `Saved report.md and SKILL.md. Everything else from this run is deleted.` |

## `discard`

1. If a run is open, it asks that run to end, and waits until it's deleted.
2. If a finished report or `SKILL.md` is there, it prints the warning below and asks the developer to type `discard`. Any other answer, Ctrl-C, or a closed terminal deletes nothing.
3. After `discard`, it deletes the report and `SKILL.md`, and records the date and the kind of reason they pick: private content, an ended permission, a request, AI help before 2023, a choice that shouldn't have counted, or no longer needed.
4. It prints what it can't remove, the ID line to search for, and a reminder to correct anything already published. If the reason is "no longer needed", it prints only that copies made elsewhere stay.

Neither command limits how many times a developer runs the analysis. #1305's limit belongs to that evaluation, and the maintainer checks it.

| Situation | Output |
| --- | --- |
| Before it deletes finished files | `This permanently deletes your report and SKILL.md, including any edits you made. A new run starts from nothing. It can fail or end with no rules, and you'd then have no SKILL.md. If every permission still holds, you can keep using this one instead. Type discard to delete them.` |
| The developer types anything else | `Nothing was deleted.` |
| The developer typed `discard` | `Deleted report.md and SKILL.md.` Then the list of what it can't remove |
| Nothing is there | `Nothing to discard.` |
