# Contract: the two commands

Each one runs from a clone of this repository, as `python3 -m history_analysis analyze` or `python3 -m history_analysis discard`. Each needs Linux and a person at a terminal. Each takes the lock first, and only then finishes any deletion that a crash left behind. Nothing runs after a command exits.

| Exit | Meaning |
| --- | --- |
| 0 | Finished |
| 1 | Refused, or the run was stopped and deleted |
| 2 | A deletion is unfinished, and the output says what's left |

## `analyze`

With `--example`, it builds the made-up projects in `run/example/` and uses their own source list. They're deleted with the copies, before the agent starts. An example run is never counted as discarded.

1. With no `sources.toml`, it writes a blank one with every permission empty, and stops. Each run needs a new one.
2. It checks the private folder's location, the agent, and the protection around the agent. It refuses if any of them fails, or if a finished report or `SKILL.md` is there. It then refuses each project that fails FR-006.
3. It copies each project with all of its branches, leaves out a project with a missing part, asks about each issue or pull request number that's missing, and lists every account that wrote anything in the rest. It asks whose each unlisted account is. If one is or may be another person's, it deletes the run.
4. It leaves out changes by date, bot, and file type, and leaves out a project with a sign of early AI help. It removes each likely password or key, and asks whose each one is. If one is or may be someone else's, it deletes the run. It then prints what would be sent, what stays behind and why, what the check found, where each removed string was, the counts by project, the extra files the agent can read, and each discarded run's kind of reason.
5. The developer types `send` or `finish`. After `finish`, nothing is sent, and it writes a report that says there wasn't enough to go on. After `send`, it prepares exactly what the list describes, records the names and IDs, deletes the project copies, and tests the protection again. It then starts the agent in the same terminal, and waits until the agent ends. Any other answer sends nothing, and it asks again.
6. It checks that the prepared material hasn't changed. It then checks every quote, count, and answer, and drops what fails, with the reason. It then shows the report, and each rule and description beside the developer's recorded words. It reminds them to check for private details and names that a script can't recognize.
7. The developer types `save` to keep what was shown, or `back` to start the agent again on the same material. Any other answer saves nothing, and it asks again.
8. After `save`, it deletes everything else in `run/`, checks that it's gone, and moves the report to `report/` and then `SKILL.md` to `result/`.

If a sign of early AI help turns up while the agent runs, that project counts toward nothing, and the run goes on. At any point, a stop note, a copy that can't be read, Ctrl-C, a closed terminal, or a request to end takes it straight to deleting the run. It asks for nothing, and doesn't need a working terminal to finish.

Whenever a run is deleted after `send`, the command prints the names and IDs of what was sent. It does so once the deletion is done. After a crash, the next start prints them first and then deletes the run.

Unless a stop, a crash, or lost evidence caused it, every deletion also prints the list of what the scripts can't remove. That includes a deletion before `send`.

| Situation | Output |
| --- | --- |
| Nothing can be sent | `Nothing to send. No project in sources.toml has every answer and permission it needs.` |
| A project is refused | `ledger: refused. You said someone else wrote in it.` |
| Another person's account turns up | `sam@example.com wrote a comment in ledger, and you said that's another person. I deleted this run, and nothing was sent. To start again, write a new sources.toml without ledger.` Then the list of what it can't remove |
| AI helped before 2023, or may have | `atlas: left out. AI helped, or may have helped, with work from before 2023.` |
| A part can't be copied | `atlas: left out. Pull request 12 isn't in its export.` |
| A shallow or partial clone | `atlas: left out. This clone is missing part of its history. Fetch all of it first.` |
| A project that was on GitHub, with no exports | `atlas: left out. It was on GitHub, and it has no exports.` |
| A missing number | `atlas: number 7 is in neither list. Was it deleted, or a discussion nobody else wrote in? Type yes, no, or not sure.` |
| A removed string | `ledger 57c1fe3, src/pay.py line 12: removed what looks like a key. Is it yours? Type yes, no, or not sure.` |
| A removed string may be someone else's | `That key may be someone else's, so I deleted this run. Nothing was sent. To start again, write a new sources.toml without ledger.` Then the list of what it can't remove |
| The prepared material doesn't match the list | `The material changed after you approved it, so I deleted this run.` |
| Public and private projects together | `Run your public projects first. Add private ones only after that run finds too little, and set public_ran_short.` |
| The counts, before `send` | `ledger: 41 changes to analyze, 17 left out by date, 3 by a bot. A rule needs 3 separate choices. Type send, or finish if this isn't enough.` |
| The developer typed `finish` | `Nothing was sent. Saved report.md, which says there wasn't enough to go on.` |
| Nobody at a terminal | `This needs you at a terminal. Nothing was sent.` |
| The private folder can be shared | `~/.local/share/history-analysis is inside a Git repository. Nothing was read.` |
| A finished report or `SKILL.md` is there | `You have a finished report or SKILL.md, so nothing was started. A new run needs them discarded first.` Then the `discard` warning below |
| Another run is open | `An analysis is already open in another terminal.` |
| Not on Linux | `This version runs only on Linux. Nothing was read.` |
| The protection can't be set up | `I can't limit what the agent can open, because <reason>. Nothing was read.` After `send`, it says `Nothing was sent` instead, and deletes the run |
| A project is inside a folder the agent can read | `ledger is in a folder the agent needs to read, so I can't protect it. Nothing was read.` |
| Stop note `private_found` | `The agent reported content that is or may be private, so I ended it and deleted this run. Your projects are unchanged.` Then the list of what it can't remove |
| Stop note `out_of_scope_found` | `The agent reported content that is or may be someone else's, so I ended it and deleted this run.` Then the same list |
| Stop note `permission_ended` | `A permission ended, so I ended the agent and deleted this run.` Then the same list |
| Stop note `deletion_asked` | `Someone asked for evidence to be deleted, so I ended the agent and deleted this run.` Then the same list |
| Something was sent before the run was deleted | `The model may have received: ledger 57c1fe3, ledger 9a0b2d4.` |
| The developer stopped the run | `Stopped. Everything from this run is deleted.` |
| A crash left a run behind | `Deleting a run that was interrupted.` It ends the agent first if it's still running, and shows what was sent |
| `sent.json` is damaged | `Something was sent, and I can't read the list of what it was.` It still deletes the run |
| A deletion fails | `I couldn't delete run/copies/ledger. Nothing else will be read until it's gone.` It exits with 2 |
| No rule is supported | `No preference has enough evidence. The report has <n> questions.` |
| A quote isn't in its change | `Candidate <id> cites a line that isn't in <change>. It won't be saved.` |
| A rule or description names a private project, or a name in `never_write` | `<id> names <name>. Type back to have the agent reword it.` |
| A rule no longer holds, or wasn't asked about | `<id> stays in the report. You haven't said that it still holds.` |
| A description explains no saved rule | `<id> stays in the report. None of the rules it explains is being saved.` |
| Text is copied from a source | `Candidate <id> repeats text from <change>. Type back to have the agent reword it.` |
| The agent hasn't been tested | `Nobody has shown that this agent's sessions stay in the run's folder and are deleted. Nothing was read.` |
| `run/agent/` has no saved session when the agent ends | `I couldn't find your agent's session, so I deleted this run. If it's somewhere else, delete it there.` Then the list of what it can't remove |
| Finished | `Saved report.md and SKILL.md. Everything else from this run is deleted.` |

## `discard`

1. It tries to take the lock. If a run is open, it asks that run to end, and waits for the lock. It deletes a leftover `run/` only once it has the lock.
2. If a finished report or `SKILL.md` is there, it prints the warning below and asks the developer to type `discard`. Any other answer, Ctrl-C, or a closed terminal deletes nothing.
3. After `discard`, it asks for the kind of reason, reads the list of what was sent from the report, deletes `SKILL.md` and then the report, and records the date and the kind: private content, someone else's content, an ended permission, a request, AI help before 2023, a choice that shouldn't have counted, or no longer needed.
4. It prints the names and IDs of what was sent, or says that the report is gone and it can't. It then prints what it can't remove, the ID line to search for, and a reminder to correct anything already published. If the reason is "no longer needed", it prints only what was sent, and that copies made elsewhere stay.

Neither command limits how many times a developer runs the analysis. #1305's limit belongs to that evaluation, and the maintainer checks it.

| Situation | Output |
| --- | --- |
| Before it deletes finished files | `This permanently deletes your report and SKILL.md, including any edits you made. A new run starts from nothing. It can fail or end with no rules, and you'd then have no SKILL.md. If every permission still holds, you can keep using this one instead. Type discard to delete them.` |
| The developer types anything else | `Nothing was deleted.` |
| The developer typed `discard` | `Deleted report.md and SKILL.md.` Then the list of what it can't remove |
| Nothing is there | `Nothing to discard.` |
