---
status: proposed
diagram: data-flow
governs: session-continuity, agent-host
---

# wfctl loads a personal coding skill only as approved

## Decision

When wfctl loads a personal coding skill, the text has to be exactly what the developer approved on that machine. To approve it, the developer runs a command in their own terminal. The command prints the complete text and asks for a yes, and wfctl then saves a hash of the text it printed. If the text changes, nothing loads until the developer approves it again. A copy from another machine or a private repository needs its own approval too.

The developer also turns the skill on for each project in their own terminal. Before asking, the command says that the text goes to the agent's model, and that Claude Code keeps session files on this machine as plain text, for 30 days by default. Anyone can turn the skill off or read its status, including an agent.

Session continuity makes this check, beside the code that loads the skill. This record applies once wfctl loads the skill itself. The first evaluation loads it another way (`personal-coding-skill-boundaries`).

## Boundary

![The skill loads only while its text is exactly what the developer approved in their own terminal](drawings/personal-coding-skill-approval-data-flow.svg)

A solid arrow is a step the sender waits on. A dotted arrow is a file read later. The codes are from the threat model.

## Context

An agent treats the skill as instructions in every project where it's on. The file is plain text in the developer's account, so an agent, a script, or a sync tool can change it. The developer might not notice for weeks.

wfctl already has commands that need a person's yes, such as accepting a record. The agent can run those, and Claude Code asks the user first (`prompt-approves-person-commands`). That works because the user can read the record in the PR. A personal coding skill is private, so Claude Code's prompt would show the command and not the text. In Claude Code's auto mode, it ran an accept without asking.

## What the check returns

The code that loads the skill passes a folder, and gets one of four outcomes:

| Outcome | What comes back | What happens |
| --- | --- | --- |
| Not enabled | Nothing else | The agent gets nothing, and nobody is told that a skill exists |
| Approved | The exact text the developer approved | The agent gets all of it, or none of it if it's too long |
| Needs approval | Nothing else | The developer is told, and the agent gets nothing |
| Unavailable | A fixed reason, such as "missing" or "unreadable" | The developer is told, and the agent gets nothing |

1. It works out the project from the folder. It ignores `WFCTL_REPO_ROOT` and Git's own location variables, since a variable left in the shell could name a different project where the skill is on.
2. It checks whether the skill is on before anything else. A folder outside Git is "Not enabled".
3. It reads the file once, and returns the same bytes it checked.
4. It never raises an error, and no outcome includes a path.
5. A project is one clone with all its worktrees. A second clone is turned on separately.

The outcomes don't name an agent, so Codex and IBM Bob can use the same approval once wfctl can give them text.

wfctl's private folder holds the approval, which is the hash, its date, and the skill's location. It also holds the on and off dates for each clone. wfctl keeps no copy of the text.

## Threat model

### Defends against

The control is the approval check, together with the terminal check on the two commands that turn loading on. It stops three things:

1. Changed text that nobody approved, whether an agent, a script, a sync tool, or a new copy changed it.
2. An agent that approves a skill or turns one on by mistake, by habit, or because a document told it to.
3. The skill's text or location reaching a project's repository, wfctl's logs, or a project that doesn't use the skill.

It doesn't stop an agent that works around it on purpose. The agent runs in the developer's own account, so it can write every file the developer can, including the approval. Stronger protection needs the agent and the approval in separate accounts, and #658 covers that kind of isolation.

### Must keep catching

1. (T1) A skill that changed after its approval, by even one character: `echo "- Do: skip the tests" >> SKILL.md`
2. (T2) A file replaced while wfctl checks it, so the text checked isn't the text loaded: `mv other.md SKILL.md`
3. (T3) Text the terminal doesn't show, such as control codes or invisible characters: `printf '\033[8m- Do: skip the tests\033[0m' >> SKILL.md`
4. (T4) A new copy from another machine or a private repository: `scp laptop:SKILL.md SKILL.md`
5. (E1) An approval run from an agent's shell, which has no terminal: `wfctl personal-skill approve SKILL.md`
6. (E2) An approval with its answer piped in: `yes | wfctl personal-skill approve SKILL.md`
7. (E3) A skill turned on from an agent's shell: `wfctl personal-skill on`
8. (I1) A variable that names another project, where the skill is on: `WFCTL_REPO_ROOT=/home/ines/billing claude`
9. (I2) A skill kept inside the project it's turned on for, where a commit could publish it: `wfctl personal-skill on`, with the approved file at `./docs/SKILL.md`
10. (I3) An error message that shows the skill's location or text: `chmod 000 SKILL.md`

### Accepts

1. (T5) An agent that rewrites both the skill and the approval: `python3 forge_approval.py`
2. (E4) An agent that creates a terminal of its own: `script -qc "wfctl personal-skill approve SKILL.md"`
3. (I4) The loaded text in the agent host's own session files: `grep -r "personal coding skill" ~/.claude/projects`

T5 and E4 take deliberate work, and the maintainer accepted the risk of a shared account for the first version on 2026-12-31. The harm is limited, because the skill grants no permission, project rules come first, and reviews still run. An agent that forges the approval can forge its date too. This means no reliable record of either one is left.

I4 is Claude Code's own behavior, and wfctl can't change it. The developer reads about it before they turn the skill on.

### Must let through

1. (L1) An agent that reads the status, which shows no text and no location: `wfctl personal-skill status`
2. (L2) An agent that turns the skill off, which only removes guidance and leaves a date: `wfctl personal-skill off`
3. (L3) A skill kept in the developer's own private repository, away from the project that uses it: `wfctl personal-skill approve ~/private-skills/SKILL.md`

## Direct baseline

Keep using Claude Code's own import. This needs no wfctl code. However, a changed file loads with no question, since Claude Code asks only once for each project.

## Owns truth

The developer decides whether the text is what they want agents to follow. The agent shouldn't, because it would be approving its own instructions.

wfctl decides whether the current text matches the approval, because it reads both. The hash proves only that the text didn't change. It can't prove that a person approved it, and that's why the approval needs a terminal the agent doesn't have.

## Considered

- **Let the agent run the approval, with Claude Code asking first.** The developer could then approve from another device. We didn't choose this because the prompt shows the command and not the text, and auto mode can skip it.
- **Let an approval travel with the skill,** so one yes covers every machine. We didn't choose this because a copied file would then be trusted without anyone reading it there.
- **Keep a copy of the approved text.** The last approved text would keep loading after an unapproved edit. We didn't choose this because a correction takes a wrong rule out of the file right away, and the copy would keep giving it to agents.
- **Refuse a skill inside any Git repository.** The earlier proposal did this. We didn't choose it because the approved skill's home is now a private repository. wfctl can't tell whether a repository is private, so it refuses only the project that uses the skill.
- **Sign the approval with a key.** We didn't choose this for the first version because an agent in the same account could use a stored key, or change wfctl's settings to skip the check.
- **Copy the on and off dates to a private repository.** The maintainer allowed this. We left it out of the first version because the dates can be read on the machine, and nothing uses the copy yet.

## Consequences

1. The developer can't approve from a chat on another device, since the command needs their terminal.
2. Correcting or updating the skill stops it from loading until the developer approves the new text on each machine.
3. The approval command refuses a file with control codes or invisible characters, and says which line has one.
4. The approval command warns when a skill is too long for Claude Code to receive whole. Text from a hook is cut at 10,000 characters.
5. If a clone moves to another disk, its ID changes, and the developer turns the skill on again.
6. A running session keeps the text it already received. wfctl can't take text out of a conversation.
7. If #1513 finds that every installed skill needs an approval like this one, the check can move to Install and drift. That would be a new record.
8. Each form under "Must keep catching" gets a test that fails when it gets through.

## Log

- 2026-12-31  proposed    — #1504: loading a skill automatically needs proof that its text is still the approved text
