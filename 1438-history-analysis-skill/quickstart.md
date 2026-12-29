# Quickstart: History analysis skill

This is how the finished skill is meant to be used, on the made-up example. Nothing here exists yet.

The result is guidance that helps an agent write code you can understand, maintain, debug, and extend on your own. Your old code shows how you think. It isn't a model for how to write code today.

## Before you start

You need Linux 6.2 or later, Python 3.11 or later, Git, and bubblewrap, which limits what the agent can open. An administrator installs it with `sudo apt install bubblewrap`. Ubuntu 24.04 also needs a profile that allows it, and the guide will show how. If something's missing, `analyze` says what and stops.

## Run the example

```bash
git clone https://github.com/aamarin/wfctl && cd wfctl
python3 -m history_analysis analyze --example
```

A run is one sitting. If you press Ctrl-C, close the terminal, or something private turns up, everything from the run is deleted.

1. Read the list. It shows what would be sent, what stays behind and why, and what the check on your machine found. Anything that looks like a password or a key is already removed, and the list says where it was. A secret the check doesn't recognize can still be sent, and so can a name it doesn't know. Say whose each account and each removed string is, and then type `send`. If there's too little to go on, type `finish` instead.
2. Your agent starts in the same terminal, with the analysis skill already loaded. In `sources.toml`, `agent = "claude"` picks it. It can open only the approved material and its own files, and it saves its sessions in the run's folder. You may have to sign in again.
3. Answer its questions, and accept, narrow, reject, or defer each candidate. For each one you accept, say whether it still holds and where it came from. You can also approve a description of how you think, if it explains a rule you're keeping.
4. Close the agent. Read the report, the rules, and the descriptions. Check that none of them names a person, a client, or a private project, and type `save`. If something needs another look, type `back` instead.
5. Open `report/report.md` and `result/SKILL.md` in `~/.local/share/history-analysis/`. Everything else from the run is gone.

## Run it on your own projects

This needs its own approval, and waits for #1305.

This version reads a project only if you own it, nobody else ever wrote anything in it, AI didn't help with it before 2023, and it never held client or employer material. If you aren't sure, leave it out. It reads only work from before January 1, 2023. Those are limits of this version, and a later one can change them. Fetch every branch and all of the history first, with `git fetch --all --unshallow` if the clone is shallow. The scripts can't tell that a branch was never fetched. For a GitHub project, export every pull request, and the full list of issues and pull requests.

List your public projects first, and add private ones only if those turn out to be too little.

You can run it as many times as you like. The first evaluation, #1305, has its own limit on runs.

Leave `~/.local/share/history-analysis/` out of your backups first. Each run needs a new `sources.toml`, because answers don't carry over.

## Use the personalized skill, or turn it off

Tell your agent to read `~/.local/share/history-analysis/result/SKILL.md` for a task. To turn it off, start a session without that line. Use the file from there, and don't copy it into a skills folder or a repository. Give the agent only that path. The report is in another folder, but an agent that searches your disk could still find it.

You can keep using it in later sessions, and with another model, without running the analysis again. Stop using it and run `discard` if any of these happens:

- A permission ends for any project in the run.
- You find content in one of those projects that is or may be private, another person's, a client's, or an employer's.
- Someone asks you to delete something from it.
- You find out that you didn't write something that counted, or that AI helped with a project before 2023.
- You find a person's, a client's, or an employer's name in `SKILL.md`.

Using another model needs no new permission if the file holds only approved guidance that's authorized for that use. Check that no rule describes a private project, especially after you edit one. The report names your projects, so it isn't covered.

A new run starts from nothing and needs these files discarded first, so you won't have a `SKILL.md` until it finishes. The new run can also fail or end with no rules, and then you'd have none. `discard` can't be undone and deletes your edits too, so it warns you and waits for you to type `discard`. If every permission still holds, you can keep using the file you have.

## If private content turns up, or a permission ends

- **During a run**, you don't have to do anything if the agent finds it. If you notice it yourself, or think it might be there, tell the agent or press Ctrl-C.
- **After a run**, or for any other reason in the list above, run `python3 -m history_analysis discard`, and type `discard` after the warning. Read the list of what was sent, and the list of what it can't remove.
- **After a crash, a power loss, or a forced kill**, the content stays on your machine until you start either command again, so start one soon. It shows what was sent, and then deletes the run.

If a run is deleted after you typed `send`, you see the name of each project and the ID of each change that the model may have received. Nothing keeps that list, so copy it if you need it. If you closed the terminal, nobody can see it.

## What to check

| Check | Expected |
| --- | --- |
| The project marked as holding client material | Refused, and nothing in it is copied |
| The project with a missing pull request | Left out, and listed as a gap in `report.md` |
| The project with one comment from someone else | The run is deleted before anything is sent, and works without that project |
| The made-up keys in code, a message, and a comment | Removed, with the place of each one in the list |
| The made-up marker in a project's `.env` file | The agent can't open it |
| The change dated January 1, 2023 | Left out, and counted in `report.md` |
| The choice the old framework required | Never a candidate |
| The error rule from the same code | A rule that doesn't mention the framework |
| The formatting change | Never a candidate |
| The rename that separates two domain concepts | A candidate or a question, with its reason marked |
| Each rule in `SKILL.md` | An ID, its kinds, scope, exceptions, example, date, and evidence reference |
| Each description | Marked as your own statement, with its date and a saved rule |
| The private folder after `save` | `report/report.md` and `result/SKILL.md`, with nothing else beside `SKILL.md`. `discarded.json` and an empty `lock` stay too |
