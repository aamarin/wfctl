---
status: proposed
diagram: data-flow
governs: coding-profiles, session-continuity, evidence-and-derivation, agent-host
---

# Coding profiles decides whether a profile may load

## Decision

wfctl gets a new bounded context, Coding profiles, which decides whether a developer's coding profile may load in a project. The code that delivers guidance to an agent asks it, and gets one of four outcomes:

| Outcome | What comes back | What the delivery code does |
| --- | --- | --- |
| Not enabled | Nothing else | Gives the agent no guidance |
| Approved | The exact text the developer approved | Gives the agent all of it, or none of it |
| Needs approval | Nothing else | Tells the developer, and gives the agent no guidance |
| Unavailable | A fixed reason, such as "missing" or "unreadable" | Tells the developer, and gives the agent no guidance |

Coding profiles covers the lifecycle: the history analysis skill, setup, the approval, private storage, and turning a profile on or off for a project. The delivery code, which #1442 adds to Session continuity, chooses the workflow steps, adds the statement that project rules, correctness, and security come first, and never asks for a second approval.

The outcomes don't name an agent. Claude Code is the first to receive a profile, and Codex and IBM Bob can use the same profile and approval once wfctl can deliver text to them.

## Boundary

![Coding profiles decides whether a profile may load, and the delivery code never reads the file itself](drawings/coding-profiles-decide-loading-data-flow.svg)

A solid arrow is a call the sender waits on. A dotted arrow is a file or a date read later.

## Context

Currently, a developer who runs the history analysis skill gets a private file that most of their sessions never read. They have to point each session at it by hand.

Loading the file automatically adds a risk. The file is plain text that any program running as the developer can change, so a wrong rule would reach every later session. Something has to check that the text is still what the developer approved, and that this project uses it.

Two issues share this work. #1504 covers setting up and approving a profile, and #1442 covers loading guidance at each workflow step. If both checked the approval, they could disagree about whether a profile may load.

## The contract

1. The caller passes a folder, and Coding profiles works out the project from it. It ignores `WFCTL_REPO_ROOT` and Git's own location variables, since a variable left in the shell could name a different project where the profile is on.
2. It checks whether the profile is on for the project before anything else. A project that never turned it on gets "Not enabled", and so does a folder outside Git. That way, no other project learns that a profile exists.
3. It reads the file once for each request, and returns the same bytes it checked.
4. It always returns one of the four outcomes and never raises an error. No outcome includes a path or an error message that could hold one.
5. A project is one clone with all its worktrees, identified by the ID wfctl already keeps in the clone's Git folder. Two clones with the same folder name don't share an answer.
6. The request changes nothing.

An outcome covers only the moment it was asked for. If the developer turns the profile off, a session that already received the text keeps it, and the next session doesn't get it. The delivery code can also tell a running session that earlier guidance no longer applies, without repeating any of the text.

## Where the files are

| What | Where | Who writes it |
| --- | --- | --- |
| Profile and evidence file | The private folder the history analysis skill creates, outside every repository | The skill, or the developer |
| Approval | wfctl's private folder | wfctl, after the developer's yes |
| On and off dates, one file for each clone | wfctl's private folder | wfctl |

wfctl keeps no copy of the profile's text. The approval holds a hash of the text, its date, and the profile's location. This means a rule the developer removes stops loading right away.

Upgrading wfctl changes none of these files. To use a profile on a second machine, the developer copies it there privately and approves it on that machine, without another history scan. If they also want to correct it later, they copy the evidence file too. The approval doesn't move, and wfctl has no transfer command.

Evidence and derivation reads the dates and copies them to the private repository the user already named for measurements. A date entry holds the project's name, on or off, and the time. Coding profiles has no code that sends anything off the machine.

## Direct baseline

Add no context. #1442's code reads the file from a path in the developer's settings and gives it to the agent. This is less code. However, nothing would notice a changed file, and nobody could tell which text the developer approved.

## Owns truth

Coding profiles decides whether a profile may load, because it's the only part of wfctl that reads the approval. The delivery code shouldn't decide, since a second check could give a different answer.

The delivery code decides which steps need the guidance and whether the whole text fits in one message to the agent. Coding profiles can't tell, because the limit depends on the agent.

The developer decides what the profile says and which projects use it. `profile-approval-needs-terminal` covers how they approve it.

## Considered

- **Put it in Install and drift.** We didn't choose this because that context manages files inside projects and reports when they differ from what wfctl ships. A profile must never be inside a project, and wfctl doesn't ship it.
- **Put it in Session continuity, beside the delivery code.** This would work, and it needs one less package. We didn't choose it because the approval doesn't depend on a session, and measurements need the dates too.
- **Keep a copy of the approved text in wfctl's private folder.** An unapproved edit would then have no effect, and the last approved text would keep loading. We didn't choose this because a correction takes a wrong rule out of the file right away, and the copy would keep giving it to agents.
- **Install the profile as a skill in each project.** We didn't choose this because it writes private text inside a repository.
- **Reuse the personal skill install from #106.** We didn't choose this because there's nothing to install. wfctl reads one file from one place.
- **Return an approval ID with the text,** so #1442 can tell whether a session has an older version. We didn't choose this because #1442 can hash the text it receives.

## Consequences

1. The new package `wfctl/profile` imports only `core`. Session continuity and Evidence and derivation import it, which adds two arrows to the Context Map. The maintainer approves those arrows once the code is ready.
2. `developer-confirms-profile-guidance` doesn't change. It covers what the skill may save in a profile, and that's still only instructions. This record covers whether a saved profile may load.
3. If a clone moves to another disk, its ID changes and its profile reads as off. The developer turns it on again.
4. A resumed session or a summary after a compaction can still hold text from before the profile was turned off or changed. wfctl can't take text out of a conversation.
5. Turning a profile on is useful only once #1442 delivers it, so the two are released together.

## Log

- 2026-12-31  proposed    — #1504: a profile needs one place that decides whether it may load, before #1442 loads it automatically
