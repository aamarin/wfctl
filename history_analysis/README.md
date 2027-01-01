# Get a personal coding skill from your Git history

The history analysis skill helps a coding agent read your Git repositories, ask you about the decisions it finds, and write your personal coding skill. That's a private `SKILL.md` that says how you like code to be written, and other agents can follow it. Nothing goes in it until you've read the exact text and said yes.

There's nothing to install. The history analysis skill is a page of instructions, [`SKILL.md`](SKILL.md), that an agent follows with the `git` already on your machine.

## Start a scan

You need:

- a clone of this repository, since the skill reads [the rules for what counts](../docs/architecture/scans/1371-evaluation.md#the-rules) from it
- Git 2.32 or later. We've tried only 2.43
- a coding agent that can run `git`
- the repositories on your machine, with the branches you care about already fetched

Start a new session outside your projects, and say something like this:

```text
Follow ~/wfctl/history_analysis/SKILL.md.
My repositories are ~/code/almanac and ~/code/billing.
I commit as Ines Duarte, ines@example.test.
```

**Everything the agent reads goes to the model it runs on.** That includes your colleagues' names and code, so name only repositories you're allowed to share with that model.

The agent then asks you four kinds of questions:

1. Whether you used AI on each project, and since when.
2. Who made the decisions it found. A commit under your name isn't proof that the idea was yours.
3. Whether each pattern is a preference you still want, why, and when it doesn't apply. You can confirm, narrow, reject, or defer it. If you don't answer, it isn't saved.
4. Whether its guess at how you think is right. It offers one or two descriptions based on what you confirmed, and saves only the ones whose words you approve. If your history doesn't show enough for a guess, it says so and asks you to describe it yourself.

It then prints your personal coding skill. Ask for any change you want, and the agent prints it again before it saves anything.

## What you get

Each scan has its own folder, such as `~/.local/share/history-analysis/2027-01-15/`, that only your account can open:

| File | What it's for |
| --- | --- |
| `personal-coding-skill/SKILL.md` | Your personal coding skill, with only what you confirmed, for coding agents to follow. If you confirm nothing, there's no file |
| `evidence/evidence.md` | The decisions behind each entry, your answers, what the agent found in each commit it opened, the patterns it left out and why, and what the scan couldn't read. Keep it, since a correction needs it |
| `evidence/draft.md` | The text you approved |

Your personal coding skill says which entries your history showed and which are only your own statement. The evidence file has names and commit IDs from your projects, so keep it on your machine. You can copy the approved `SKILL.md`, and nothing else, into a private repository you own. If a tool backs up or syncs your home folder, pick another place for these files when you start the scan.

## Give your personal coding skill to a coding agent

Agents don't load it by themselves. In Claude Code, you choose the sessions that have it.

**Make two copies.** Claude Code loads the private copy and can edit it. The approved copy shows whether anything changed.

First, read the `SKILL.md` you're about to copy, and confirm that it's the text you approved. Do this every time you make the copies, since the check below compares them only with each other. Then run these commands, with your own scan's folder in place of the dated one:

```bash
mkdir -m 700 ~/coding-skill
mkdir -p ~/coding-skill/approved/.claude/skills/personal-coding-skill
cp ~/.local/share/history-analysis/2027-01-15/personal-coding-skill/SKILL.md ~/coding-skill/approved/.claude/skills/personal-coding-skill/SKILL.md ||
  rm -rf ~/coding-skill/approved
cp -r ~/coding-skill/approved ~/coding-skill/private
```

The third command copies only `SKILL.md`. If it can't, such as when the path is wrong, it removes the approved copy, so the check below fails. Delete `~/coding-skill` and start again.

On another machine, copy the `personal-coding-skill` folder there first, such as through a private repository you own. Then read its `SKILL.md` as above, and use that file's path in the third command.

**Check the copies before each session.** Go on only if this prints `OK to start`:

```bash
test ! ~/coding-skill/approved -ef ~/coding-skill/private &&
test -z "$(find ~/coding-skill/approved ~/coding-skill/private \( -type l -o -type f -links +1 \))" &&
diff -r --no-dereference ~/coding-skill/approved ~/coding-skill/private && echo "OK to start"
```

It confirms that the copies are separate and have the same content. It can't notice a change made during a session.

**Start Claude Code in your project with the private copy:**

```bash
claude --add-dir ~/coding-skill/private
```

If you haven't already trusted the folder, Claude Code asks about it, and your answer covers only that session. Pick "Yes, add it". "No, start without it" is selected at first, so pressing Enter right away leaves the skill out. Then type `/personal-coding-skill` before you design, write, or refactor code, and again after `/clear` or a restart.

To work without the skill, start Claude Code without `--add-dir`.

If you approve a new version, or the check doesn't print `OK to start`, delete `~/coding-skill` and make both copies again, starting with reading the file. Never copy anything back from the private copy, since an agent can write there.

**For another agent,** tell it where the file is when you give it work:

```text
Follow the preferences in <path to SKILL.md> where they apply.
```

Give an agent only `SKILL.md`. It doesn't need the evidence file.

## Correct your personal coding skill

If you find out that a decision behind an entry wasn't yours, start the history analysis skill again with a message like this one. Use the paths to your own two files:

```text
Follow ~/wfctl/history_analysis/SKILL.md to correct my personal coding skill.
The skill is ~/.local/share/history-analysis/2027-01-15/personal-coding-skill/SKILL.md.
The evidence is ~/.local/share/history-analysis/2027-01-15/evidence/evidence.md.
A colleague made decision <number> in the evidence file, not me.
```

To find `<number>`, open the evidence file and look for the decision under "Decisions". Each one is listed there with its number and a few words about the choice. Copy the number as the file writes it, such as `5` or `D4`. If more than one decision wasn't yours, name each one, since one commit can hold several.

The agent takes out every entry that rested on that decision right away. It then asks whether it can read your repositories again, so it can check the decisions that are left. An entry comes back only after you approve its text.

If you made the two copies for Claude Code, delete `~/coding-skill` and make them again. If you copied `SKILL.md` anywhere else, replace that copy. If the agent deleted the file, only delete the copies. Agents that read the old copy still follow the entry that was taken out.

## Limits

- **It works by instruction.** Nothing stops an agent that ignores the page, so look at what it does.
- **It reads only Git.** Reviews and discussion on GitHub or Gerrit aren't in Git, and the evidence file says so.
- **It can't see all of a merge.** It finds a choice that's in neither side. If you took one side whole, the report doesn't show it.
- **It can't see what isn't on your machine.** It reports a shallow or partial clone, and it can't detect a branch that nobody fetched.
- **It doesn't remember earlier scans.** Something you turned down in one scan can come up in the next.
- **Nobody has tried the copy to another machine.** We've tried the other steps for Claude Code only with a made-up skill.
- **Nobody has tried a correction on real history.** On made-up history, we've tried corrections in a new session, which doesn't remember the scan. Each time, the agent took out the preference that rested on the decision we named and the description that explained it, and it changed nothing else in `SKILL.md`. We stopped at the questions it asked next, so those trials don't show an entry coming back. Check its work closely.
- **We've developed it only on made-up repositories, with Claude Code on Linux.** Nobody has measured whether a personal coding skill makes code better.
