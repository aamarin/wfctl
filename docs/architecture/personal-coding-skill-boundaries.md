---
status: proposed
diagram: data-flow
governs: session-continuity, agent-host
---

# The personal coding skill is an ordinary private skill

## Decision

A developer's personal coding skill is an ordinary `SKILL.md` file. The analysis skill generates it from code the developer wrote, the developer approves its exact text, and coding agents read it. wfctl adds no separate concept, store, or bounded context for it.

Having the file on a machine doesn't turn it on. The developer approves it on each machine, and turns it on for each project there.

| What | Where it's kept | Can it leave the machine? |
| --- | --- | --- |
| The history being analyzed | Its source repository | The analysis copies none of it to another repository |
| Evidence, drafts, and private reports | A private folder on the machine that ran the analysis | No |
| The approved personal coding skill | A private folder, and later a private repository the developer owns | Yes, when the developer copies it by hand |
| The approval, and the projects where it's on | Each machine | No |

The skill never holds names, source excerpts, repository paths, or commit IDs. The repository it was learned from and the projects that use it can be different.

The first evaluation uses what Claude Code already has, with no new wfctl code. If the skill turns out to be worth keeping, wfctl then adds one check to Session continuity, so that a changed skill needs a new approval (`personal-coding-skill-approval`).

## Boundary

![Only the approved skill leaves the machine, and a copy isn't active until the developer turns it on](drawings/personal-coding-skill-boundaries-data-flow.svg)

A solid arrow is a step that someone takes. A dotted arrow is a file read later. A red line is what must not happen.

## Context

The goal is to learn a developer's engineering judgment once, and to use it on all of their machines and in the projects they choose.

An earlier proposal on this branch gave this file its own bounded context, with a lifecycle, a contract between two contexts, and a second store. Most of that repeated what coding agents already do with a private file. The one thing they don't do is notice that the text changed after the developer approved it.

## The first evaluation

The developer does this in the project they choose:

1. Copy the skill into a folder named for its version, outside the project, such as `~/.local/share/personal-coding-skill/2027-01-15/SKILL.md`. SCP is enough between machines.
2. Read the whole file.
3. Add `CLAUDE.local.md` to the clone's `.git/info/exclude`, so Git never commits it.
4. Add one line to `CLAUDE.local.md` that imports the file: `@~/.local/share/personal-coding-skill/2027-01-15/SKILL.md`.
5. Start Claude Code, and approve the import when it asks.
6. Write down the date, so measurements from before and after can be told apart.

Removing the line turns the skill off for the next session. A new version goes in a new folder, so it isn't used until the developer changes the line.

[Claude Code's documentation](https://code.claude.com/docs/en/memory) says that it loads this file when a session starts, and that it asks before the first import from outside the project. Its [subagent page](https://code.claude.com/docs/en/sub-agents) says that most subagents get `CLAUDE.local.md` too. It doesn't say whether an imported file is loaded again after a compaction. We haven't tried any of this in a live session, so the evaluation starts by checking it with a made-up skill.

This is an interim way to load the skill. Loading it only at the steps where it applies, and giving it to every subagent, stay with #1442.

## Direct baseline

Change nothing, and name the file in each prompt. This works today. However, the developer has to remember it in every session, and a session without it would spoil the evaluation.

## Owns truth

The developer decides what the skill says, which machines have it, and which projects use it. An agent shouldn't decide any of these, since it would be choosing its own instructions.

The agent host loads the file during the evaluation. wfctl can't tell whether the developer approved the import, because Claude Code keeps that answer in its own settings.

## Considered

- **Add a Coding profiles context, with a contract between it and the delivery code.** This was the earlier proposal. We didn't choose it because the only part that agents lack is one check on the text, and Session continuity can hold that check beside the code that loads it.
- **Build wfctl's approval check before the first evaluation.** The renewed approval would then work from the first day. We didn't choose this because nobody knows yet whether the skill helps, and the check needs a design, a security review, and a release first.
- **Install it in an agent's skills folder.** Claude Code, Codex, and IBM Bob all read skills this way, so it's the likely path to the other two. We didn't choose it for the evaluation because the agent decides when to open an installed skill, so some sessions would run without it. A skill in the developer's personal folder is also offered in every project.
- **Write a small personal script that checks the text and prints it.** We didn't choose this because it would be security code that nobody reviews, and wfctl's check would replace it.
- **Wait until skills can be installed from a private repository.** We didn't choose this because a manual copy is enough to find out whether the skill helps. #1513 covers the general capability.

## Consequences

1. During the evaluation, an edit to the file in place loads without a new approval. Claude Code asks once for each project, and it doesn't ask again when the text changes. This is a temporary exception to the maintainer's rule that a changed skill needs a new approval. The maintainer has to agree to it before the evaluation starts, and it ends when the evaluation ends or wfctl's check ships.
2. `CLAUDE.local.md` exists only in the worktree where it was created, so the developer adds it to each worktree that takes part.
3. If a project has an `AGENTS.md` and no `CLAUDE.md`, adding `CLAUDE.local.md` stops Claude Code from reading `AGENTS.md`. The developer checks this when they choose the project.
4. Git keeps old versions, so a rule removed from a private repository can still be read in its history. That's why only the approved text goes there.
5. The evidence stays on one machine. The developer corrects the skill there, and without that evidence a correction needs a new analysis.
6. The evaluation covers Claude Code only.
7. Earlier records and the analysis skill call this file a coding profile. `developer-confirms-profile-guidance` still applies as written. The analysis skill takes the new name before it reads real history, since that name ends up inside the file it generates.

## Log

- 2026-12-31  proposed    — #1504: the maintainer asked for an ordinary private skill instead of a separate profile, and allowed the approved skill in a private repository
