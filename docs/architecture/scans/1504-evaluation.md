# Evaluation scan for #1504

This is an `evaluation`, the kind of scan file written when a branch's result is research. It decides how a developer's personal coding skill is installed, invoked, trusted, and first evaluated. The maintainer asked for it on 2026-12-31 and named the criteria in rows A to H before any trial ran. We added rows I to L from the same request.

## Session 2026-12-31

- Verdict: satisfied
- Scope: five ways to give an agent the skill, trials with a made-up skill in throwaway projects, a dry run with one in wfctl, and which issue covers each responsibility.
- Detail: this file. The trials and the dry run used no real history and no real skill.

**We recommend treating the personal coding skill as an ordinary skill, with no new wfctl code for the first evaluation.** The analysis skill generates it, the developer keeps it in a private folder, and Claude Code loads that folder for the sessions the developer chooses (using `claude --add-dir`). The developer then types `/personal-coding-skill`.

The two records proposed earlier on this branch are withdrawn, because nothing they decided is still needed. This work draws no new boundary in wfctl.

![The developer approves each version, and existing tools install and load it.](../drawings/1504-personal-coding-skill-sequence.svg)

The red arrow is the gap that's left: if the file changes during a session, nobody is asked.

### What the maintainer decided

The maintainer accepted this evaluation on 2026-12-31, with four decisions:

1. **The approach and the split of work are accepted,** including withdrawing both records.
2. **The first use doesn't wait for #1513.** The developer follows the steps under "Trust" until then.
3. **Delivery and research are separate.** #1504 delivers a usable skill. Whether it helps the developer is now #1518, on its own schedule.
4. **Original criteria that #1504 no longer covers move to other issues,** and none is dropped. #1504 lists where each one went.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Keeps the project's `AGENTS.md` and `CLAUDE.md` working | Resolved: a skill does, and `CLAUDE.local.md` doesn't |
| B | Is used when the guidance applies | Resolved for one small task. Claude loaded it by itself in 3 of 3 runs with no mention of it, and in 6 of 6 where the project's instructions asked for it |
| C | Can be on for one project only | Resolved: `--add-dir` in chosen sessions |
| D | Stays private and out of commits | Resolved: nothing is written in the project. The skill's text still goes to the model, as the next section says |
| E | Uses little context | Resolved: about 40 tokens until it's invoked |
| F | Works in worktrees and subagents | Resolved, with one limit for project installs |
| G | Works with existing installers | Resolved from documentation, and none was run (#1513) |
| H | Can move to Codex and IBM Bob | Deferred: read in their documentation, and not tried |
| I | Whether it needs its own approval and change check | Resolved: no. Steps done by hand cover the gap under "Trust" until #1513 |
| J | Which issue covers each responsibility | Resolved: "Who does what" |
| K | How the first evaluation measures improvement | Deferred to #1518 by the maintainer |
| L | Interactive questions, such as trusting a folder added with `--add-dir` | Resolved by the dry run. Claude Code asks whether to trust the added folder, and "No, start without it" is selected by default. An earlier interactive session showed only the question about the project |

### Five ways to give an agent the skill

| | `--add-dir` folder | Personal install | Project install | `CLAUDE.local.md` import |
| --- | --- | --- | --- | --- |
| Project instructions | Kept | Kept | Kept | `AGENTS.md` stops loading if there's no `CLAUDE.md` |
| Where it's on | Sessions started with the folder | Every project, unless turned off in one | One project | One worktree |
| Files in the project | None | None | A link Git has to ignore | A file Git has to ignore |
| Context cost | Name and description, then the text when invoked | Same | Same | The whole text in every session |
| Worktrees | Works in any of them | Works in any of them | A worktree with its own `.claude/skills` doesn't see it, and wfctl creates that folder | Added again in each one |
| Subagents | Can invoke it | Can invoke it | Can invoke it | Most get the file |
| Other agents | Claude Code only | Codex and Bob have the same kind of folder | Same | Claude Code only |

**Most of this table comes from Claude Code's, Codex's, and IBM Bob's documentation.** We tried these parts:

1. **The `--add-dir` folder:** loading, subagents, and keeping the project's instructions.
2. **The project install:** a linked skill was available, Git reported no change, and it also appeared in a linked worktree with no `.claude/skills` folder of its own.
3. **`CLAUDE.local.md`:** `AGENTS.md` stopped loading. We never saw the imported text load. Claude Code asks a person to approve an import from outside the project, and most of our runs had nobody to ask.

We didn't try a personal install.

The fifth approach, invoking it by hand, works with the first three. The guidance then arrives when the developer types the command, and Claude Code shows that it did.

`--add-dir` is best for the trial, because it limits the skill to chosen sessions and leaves nothing behind. A personal install is the likely long-term answer, since all three agents support one. #1513 decides that.

`--add-dir` also lets the agent read and edit that folder. That's why the folder holds only the skill. The evidence and the private repository's clone stay somewhere else.

**Private doesn't mean that the text stays on the machine.** In every approach, the skill's text goes to the model once it loads. Claude Code also keeps each session as plain text in `~/.claude/projects/`, for 30 days unless a setting changes that ([data usage](https://code.claude.com/docs/en/data-usage)).

### What we ran

We used Claude Code 2.1.358 with Sonnet. The made-up skill had two preferences that Claude doesn't follow by default: return a problem instead of raising it, and keep money in whole cents. Each run wrote one small function. The project's own rule, a comment at the top of each new file, was in its `CLAUDE.md`. An existing file already had that comment, so agents could have copied it. The runs with a contradicting rule are better evidence that the project's rules hold.

| Setup | Runs | Followed both preferences | Followed the project's rule |
| --- | --- | --- | --- |
| No skill (in 2 of them, the project's instructions asked for a skill that wasn't there) | 5 | 0 | 5 |
| Invoked by hand | 3 | 3 | 3 |
| Available, and nobody mentioned it | 3 | 3 | 3 |
| Project instructions say to use it | 3 | 3 | 3 |
| Same, with a subagent doing the work | 3 | 3 | 3 |
| Invoked by hand, and a project rule contradicts one preference | 3 | The project's rule won, and the other preference was followed | 3 |

1. **Claude used the skill without being asked** in all three runs where nobody mentioned it. Its description was enough.
2. **Adding `CLAUDE.local.md` stopped `AGENTS.md` from loading.** With `--add-dir`, both the skill and `AGENTS.md` were there. We checked each case with a single run, and [the documentation](https://code.claude.com/docs/en/memory) says the same. This is Claude Code's default, and a [project instructions setting](https://code.claude.com/docs/en/memory#choose-which-instruction-files-load) makes it load both files.
3. **In a code review, Claude didn't load the skill** in any of three runs, although it was available. So we don't know whether a loaded skill would add false findings to a review.
4. **A skill linked into a project also appeared in a linked worktree** that had no `.claude/skills` folder.

These are small runs on one easy task, so they show that the skill loads and changes the code. They don't show that it makes code better, or that it's used as reliably in a long session.

**The skill also works with the maintainer's normal settings and hooks.** We ran it three more times with them on, invoking the skill by hand each time, and the agent followed both preferences and the project's rule each time. One hook holds the first file an agent writes until a writing skill is loaded. It held one write in each run, and then let it through.

**The runs in the table weren't fully separate from the maintainer's own setup.** They left out the maintainer's settings and hooks, but one of the runs with no skill loaded another of the maintainer's skills, which nothing in the made-up project mentions. An earlier set of the same runs, in a temporary folder, gave the same results for both preferences. That set kept the project's instructions in `AGENTS.md`, which didn't load by itself, and the agents opened the file on their own. The runs in the table used `CLAUDE.md`.

We also left out one set of coding runs that wrote no files. Conversation saving was off, and the hook above needs the saved conversation. The code review and linked skill runs come from that set, since they didn't write files.

### The dry run

Steps 4 to 6 under "The first use" worked in wfctl with a made-up skill on 2026-12-31. We used a separate worktree, wfctl's normal instructions and installed skills, and the maintainer's normal settings, with Claude Code 2.1.358 and Opus. Two sessions got the same small task, a helper that deletes old backup folders. The first had the skill, and the next was started without it.

| | With the skill | Next session, without it |
| --- | --- | --- |
| Design | One function plans the deletions and another carries them out, as the skill asks | One function does both |
| A count below 0 | Returns a problem, as the skill asks | Raises `ValueError` |
| Test names | Sentences with docstrings, as wfctl asks. The skill asked for numbers, and the agent said it followed wfctl instead | Sentences with docstrings |
| Skill in the session's list | Yes | No |
| wfctl's `CLAUDE.md` loaded | Yes | Yes |

1. **Pressing Enter at the trust question starts a session without the skill.** The developer has to pick "Yes, add it".
2. **The folder check passed before and after the first session.** On made-up folders, it failed for all nine bad cases we tried, including symbolic links, hard links, and a linked parent folder.
3. **No skill text or path was left in the repository, the spec folders, or wfctl's state.** The session logs in `~/.claude/projects/` do hold the made-up text.

This is one session of each kind, so it shows that the steps work and not how often. It doesn't show that the code is better, which #1518 covers.

### Trust

The personal coding skill doesn't need a different trust model. We added a line to one of wfctl's installed skills, and `wfctl doctor` still said the skills were current. An agent that can edit the personal coding skill can also edit those skills and `~/.claude/CLAUDE.md`, so protecting only this file wouldn't stop it.

Four separate questions were mixed together in the earlier proposal:

| Question | Specific to this skill? | Covered by |
| --- | --- | --- |
| Are these really my preferences? | Yes | The analysis skill. The developer approves the exact text (`developer-confirms-profile-guidance`) |
| Do I trust this copy on this machine? | No | The developer, by copying it and choosing the folder. #1513 later |
| Did an installed skill change? | No | Nothing today, for any skill. #1513 |
| May this project use it? | No | The agent's own settings. #1513 later |

One rule of the maintainer's isn't met by existing tools. A changed skill should need a new approval, and today a changed file loads without asking. #1513 covers that for every private skill. Until then, the maintainer approved these steps:

1. The developer approves the exact text before it's used, and approves each intended revision.
2. The skill sits in a private folder that holds nothing else.
3. A separate approved copy of that whole folder is kept somewhere else.
4. The two folders are checked before each evaluation session, as step 5 of "The first use" shows. The session starts only if the check succeeds.

To keep the approved copy trustworthy, copies go one way only. The approved folder is made from the text the developer approved, and the private folder is made from the approved folder. Nothing is ever copied back from the private folder, since an agent can write there.

The check covers the whole folder, since the agent can write there. A second skill added beside the approved one would load too, and comparing only `SKILL.md` would miss it.

The check also looks for links. An earlier version of this page used a plain `diff -r`, which follows them. If the private copy is a link to the approved file, `diff -r` finds no difference, and an edit then changes both.

A change made during a session could still go unnoticed, and the maintainer accepted that risk.

### Who does what

| Issue | Covers | Needed before the first evaluation? |
| --- | --- | --- |
| #1500 | The analysis skill's reading rules. Its PR, #1516, also carried the new name | Yes. It has merged |
| #1305 | The authorized run on real history | Yes, for the real skill |
| #1504 | A usable skill, and its evaluation | Yes |
| #1513 | Installing, updating, versions, trust, and noticing changes, for any private skill | No |
| #1442 | Loading the right skills at each workflow step | No |

An independent agent reviewed this from #1442's side, since nobody works on that issue. It agreed that invocation belongs there and that the first evaluation doesn't need it. It also found two points:

1. **#1442's criteria stay as they are.** Claude choosing the skill by its description isn't the same as loading it only at the steps where it applies, so these trials don't satisfy that criterion.
2. **A sentence about personal guidance in a skill wfctl ships would break another criterion,** because every user would see it. After the trial, the developer can put one line in their own `~/.claude/CLAUDE.md` instead. That line should also say that the skill isn't a reason to raise review findings.

What we can drop: the Coding profiles context, the four-outcome check, `wfctl personal-skill` commands, and a separate store for approvals. What waits: shipping the analysis skill with wfctl, the guided setup, and the progress display (#1517), and recording when a project turned the skill on or off (#1513).

### The first use

Steps 1 and 2 are done. For Claude Code, [the guide](../../../history_analysis/README.md#give-your-personal-coding-skill-to-a-coding-agent) gives steps 4 to 6 with example paths.

1. Merge #1516, which finished #1500 and gave the generated file the right name.
2. Try the steps below with a made-up skill, to check the questions Claude Code asks. "The dry run" has the results.
3. Run the analysis on the authorized source, and approve the exact text (#1305).
4. Save the approved text as `<approved folder>/.claude/skills/personal-coding-skill/SKILL.md`, with nothing else in that folder. Then copy the whole folder to `<private folder>`, somewhere else.
5. Check that the two folders are separate copies with the same content. Go on only if this prints `OK to start`:

   ```bash
   test ! <approved folder> -ef <private folder> &&
   test -z "$(find <approved folder> <private folder> \( -type l -o -type f -links +1 \))" &&
   diff -r --no-dereference <approved folder> <private folder> && echo "OK to start"
   ```

6. Start a session with `claude --add-dir <private folder>`, and pick "Yes, add it" when Claude Code asks about the folder. Then type `/personal-coding-skill` before design, coding, or refactoring. Type it again after `/clear` or a session restart.

After an approved revision, or if the check fails, delete both folders and repeat steps 4 and 5 with the text the developer approved. A session started without `--add-dir` doesn't have the skill.

**#1505's baseline is already in place.** It ended on 2026-12-31, before any personal coding skill was in use. #1500 has merged, so the only work that has to come first is #1305.

### Findings

1. **An ordinary skill meets the need.** Decided against: the `CLAUDE.local.md` import, which by default hides `AGENTS.md` in a project with no `CLAUDE.md`, and loads the whole text every time.
2. **No approval system for one skill.** Decided against: the approval check proposed earlier, which would guard one file and leave every other skill unguarded.
3. **No new hook for the first evaluation.** Decided against: building #1442's delivery first, since typing one command is enough to find out whether the skill helps.
