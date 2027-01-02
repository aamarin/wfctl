# A person approves protected commands at Claude Code's prompt

Contexts: architecture-records, evidence-and-derivation, install-and-drift, worktree-guard

## Problem Statement

A person approves a protected action, such as a review sign-off, at Claude Code's own prompt. They read what will happen first, and the command does only what its text says.

Currently, the prompt works outside auto mode. However, nothing tells the agent to explain the consequences first, and a person accepting a record sees only its name, not which version they get.

## Recommended Direction

The agent explains the action and its effect, then runs today's command. Claude Code's own prompt asks the person, and the command runs only after a yes. There's no new command, tool, or form.

Two things change:

1. `wfctl arch accept` names the exact version of the record with `--head`, as a sign-off already does.
2. wfctl's skills tell the agent to explain before it runs the command.

Bob Shell stays refused, as it is today. A person using it approves these commands in their own terminal. wfctl can't reliably tell whether a person will be asked there. The record says what would make us look at it again.

The full decision and its threat model are in the record, `docs/architecture/protected-actions-check-approval.md`. It replaces `prompt-approves-person-commands`.

### Behavior

| What happens | Today | After |
| --- | --- | --- |
| The agent needs a sign-off in Claude Code, outside auto mode | Claude Code asks | The same, with an explanation first |
| The agent needs a sign-off in Claude Code's auto mode | The guard refuses, and the person leaves auto mode | The same, until #1534 shows whether the rules work there |
| The agent needs a sign-off in Bob Shell | The guard refuses, and the person goes to a terminal | The same |
| The agent accepts a record without naming its version | The accept goes through after a yes | The accept refuses |
| A record changes after the person saw the command | The accept covers the new text | The accept refuses |
| The agent rehearses an accept, with the dry run or `wfctl arch check-accept` | It reports what would be refused | The same, with no version needed. It also says when the person's accept will refuse uncommitted changes |
| The agent accepts its own branch's record under auto-approve | `wfctl arch agent-accept` allows some records | The same |
| The person presses Enter by accident | The action is approved | The same. The maintainer accepted this on 2027-01-01 |
| The person types "yes" in chat | Nothing is approved | The same |
| The same extra rounds are approved twice | They're added twice | The same. The maintainer accepted this, since each run asks |
| Several approvals are open | wfctl keeps only the newest question | The same, until #1239 |

## Boundaries and Ownership

The record answers level 2. The person decides, Claude Code asks, and wfctl makes sure the prompt appears and the approval still fits. The maintainer accepted an earlier version on 2027-01-01, and approved removing Bob Shell the same day. The `Log` in the record shows whether they've accepted the amended text. #1425 starts after they do.

## Software design decisions

We didn't run level 3, because #1418 stops at the record. #1425 chooses the structure when it builds this.

## What we checked, and what we assume

| Claim | State |
| --- | --- |
| A sign-off and an import approval refuse a commit other than the one named | Read in wfctl's code |
| Claude Code asks for a listed command outside auto mode | In use today |
| Claude Code's `ask` rules work in auto mode, and from a phone | Unknown. #1534 tests it |
| Bob Shell 2.2.0 asks for a listed command in an interactive session | Checked on 2027-01-01 with a made-up command. An agent pressed the keys |
| wfctl can tell whether Bob Shell will ask a person | Shown wrong by reading the installed code. That's why Bob Shell stays refused |

## MVP Scope

In: `--head` for `wfctl arch accept`, and the skills' explanation step.

Out: everything below.

## Not Doing (and Why)

- **Approvals in Bob Shell** - wfctl can't reliably tell whether a person will be asked.
- **Saved requests, expiry, a shared approval command, and checked wording** - no criterion needs them that today's commands or #1239 don't cover.
- **Keeping several pending decisions open** - #1239.
- **Live scenario verdicts** - they need their own change, apart from the protected commands.
- **An approval tool for Claude Code's auto mode** - only if #1534 shows that the `ask` rules aren't enough.
- **Deliberate circumvention and stronger enforcement** - #1537.
- **Codex** - #1538.

## Open Questions

None for this design.
