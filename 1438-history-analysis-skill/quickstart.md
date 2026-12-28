# Quickstart: History analysis skill

This is how the finished skill is meant to be used, on the made-up example. Nothing here exists yet.

## Run the example

```bash
git clone https://github.com/aamarin/wfctl && cd wfctl
python3 -m history_analysis analyze --example
```

A run is one sitting. If you press Ctrl-C, close the terminal, or something private turns up, everything from the run is deleted.

1. Read the list. It shows what would be sent, what stays behind and why, and what the check on your machine found. Type `send`.
2. Your agent starts in the same terminal. For Claude Code, the `agent` setting saves its sessions inside the private folder:

   ```bash
   # sources.toml: agent =
   CLAUDE_CONFIG_DIR=~/.local/share/history-analysis/run/agent CLAUDE_CODE_TMPDIR=~/.local/share/history-analysis/run/agent claude
   ```

3. Ask it to analyze the changes. Answer its questions, and accept, narrow, reject, or defer each candidate.
4. Close the agent. Read the report and the rules, and type `save`. If something needs another look, type `back` instead.
5. Open `report.md` and `SKILL.md` in `~/.local/share/history-analysis/result/`. Everything else from the run is gone.

## Run it on your own projects

This needs its own approval, and waits for #1305. Leave `~/.local/share/history-analysis/` out of your backups first. Each run needs a new `sources.toml`, because answers don't carry over.

## Use the personalized skill, or turn it off

Tell your agent to read `~/.local/share/history-analysis/result/SKILL.md` for a task. To turn it off, start a session without that line. Use the file from there, and don't copy it into a skills folder or a repository.

You can keep using it in later sessions, and with another model, without running the analysis again. Stop using it and run `discard` if any of these happens:

- A permission ends for any project in the run.
- You find private, client, or employer content in one of those projects.
- Someone asks you to delete their part.

Using another model needs no new permission if the file holds only approved guidance that's authorized for that use. Check that no rule describes a private project, especially after you edit one. The report names your projects, so it isn't covered.

A new run starts from nothing and needs these files discarded first, so you won't have a `SKILL.md` until it finishes. The new run can also fail or end with no rules, and then you'd have none. `discard` can't be undone and deletes your edits too, so it warns you and waits for you to type `discard`. If every permission still holds, you can keep using the file you have.

## If private content turns up, or a permission ends

- **During a run**, you don't have to do anything if the agent finds it. If you notice it yourself, tell the agent or press Ctrl-C.
- **After a run**, or if a contributor asks you to delete their part, run `python3 -m history_analysis discard`, and type `discard` after the warning. Read the list of what it can't remove.
- **After a crash, a power loss, or a forced kill**, the content stays on your machine until you start either command again, so start one soon.

## What to check

| Check | Expected |
| --- | --- |
| The project marked as holding client material | Refused, and nothing in it is copied |
| The missing export | Listed as a gap in `report.md` |
| The formatting change | Never a candidate |
| The rename that separates two domain concepts | A candidate or a question, with its reason marked |
| Each rule in `SKILL.md` | An ID, its kinds, scope, exceptions, example, date, and evidence reference |
| The private folder after `save` | Only `report.md` and `SKILL.md`, in `result/` |
