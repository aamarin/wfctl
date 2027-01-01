---
status: proposed
diagram: data-flow
governs: architecture-records, evidence-and-derivation, install-and-drift, session-continuity, agent-host
---

# A person approves a saved request at the agent's own prompt

## Decision

When an agent needs a decision reserved for a person, it saves a request, and the
person answers it at the coding agent's own approval prompt. wfctl tracks the request
and carries out exactly what the person approved, once.

1. **The request.** The agent asks for the action (using `wfctl request`). wfctl saves
   the exact action and the state it depends on, such as the commit or the text of a
   record. Saving a request approves nothing.
2. **The prompt.** The agent calls wfctl with the request's number and full text, and the
   coding agent's own prompt shows that text to the person. The call runs only if they say
   yes. Nothing else asks them to confirm.
3. **The action.** wfctl checks that the text matches the request, the request is still
   open, and nothing it depends on changed. It marks the request as used, runs the same
   code as today's command, and saves the outcome.

Each agent uses the simplest call that its own prompt covers:

- **Claude Code,** which comes first, calls wfctl's approval tool. The tool is marked so
  that Claude Code asks every time, in auto mode too.
- **Bob Shell** runs one command, `wfctl request approve 7 '<the request's text>'`. An
  entry in Bob Shell's `askCommands` setting, its list of commands that always need
  approval, makes it ask even with `--auto-approve`. Nothing else the agent runs is
  affected.

In Bob Shell, the command refuses unless that entry is in the person's own settings, and
unless wfctl's maintainers have tested that Bob Shell version. It also refuses in any
other agent, where nothing would ask.

Today's commands, their `ask` rules, and every worktree guard rule stay as they are.
They're also the fallback. If Claude Code's prompt for the tool isn't working as it
should, the person leaves auto mode and approves today's command at Claude Code's
prompt. If wfctl refuses in Bob Shell, the request stays pending, and the person answers
it in Claude Code or runs today's command in their own terminal.

## Boundary

![A person answers a saved request at the agent's own prompt, and wfctl acts once on exactly that request.](drawings/protected-actions-check-approval-data-flow.svg)

A solid arrow is a call the sender waits on, and a dotted arrow is a file read later.
A red edge ending in ✗ is something wfctl refuses. Each code is a form in the threat
model below.

## Context

wfctl reserves some decisions for a person, such as signing off on unreviewed commits.
Most of them are commands today, which causes three problems:

1. **It interrupts the person.** In Claude Code's auto mode, the guard refuses these
   commands, because Claude Code has run one there without asking (#833). A person on
   a phone has to get to a terminal.
2. **Pending decisions get lost.** wfctl keeps only the newest question, and any reply
   closes it (#1239).
3. **Some decisions have no command.** The live scenarios in #1245 need a person's
   verdict on some checks, and an agent can save only a recommendation.

Two live tests with Claude Code 2.1.358, on 2026-12-28 and 2026-12-30, showed that it
asks on every call to a tool marked `anthropic/requiresUserInteraction`, in default and
auto mode. In one of them, the person approved from a phone. "Yes" is selected by
default in that prompt, and the tester once pressed Enter on a request they meant to
reject.

Two live tests with Bob Shell 2.2.0 on 2027-01-01 used made-up requests, and an agent
pressed the keys. They show how Bob Shell behaves, not that a person approved anything:

1. Its prompt for an MCP tool names only the tool and its server, and `--auto-approve`
   skips it.
2. Its prompt for a command in `askCommands` shows the whole command, and
   `--auto-approve` doesn't skip it.

On 2027-01-01, the maintainer limited #1418 to native approval in Claude Code and Bob
Shell. Codex moved to #1538. Enforcement on every path, guard rule removal, review
settings, and forgery moved to #1537, which first asks whether any of them is worth
building.

## Threat model

### Defends against

An agent or a person who makes an ordinary mistake with a request. For example, the
approval is used twice, the commit changes after the person saw it, or a reply in chat
could mean two different requests.

It doesn't defend against an agent that sets out to fake an approval, which runs as the
same user as wfctl and can write any file wfctl can. It also adds no protection to
today's commands. The guard keeps covering those, with the limits
`prompt-approves-person-commands` already accepts.

### Must keep catching

1. (S1) One approval used twice: `request 7, called again after it ran`
2. (S2) A commit added after the request was saved: `git commit while the sign-off request waits`
3. (S3) A record edited after the request was saved: `an edit to s.md while its accept request waits`
4. (S4) A chat reply that could answer more than one request: `"yes" in chat while requests 7 and 8 wait`
5. (S5) An agent's recommendation counted as an approval: `a recommendation of pass, with no answer from a person`
6. (S6) A call whose text differs from the request's: `request 7 called with a milder effect`
7. (S7) An edit to the saved request that hides its effect: `a script that rewrites request 7's description and leaves its action alone`
8. (S8) A request that expired before anyone answered: `request 7, answered eight days after it was saved`
9. (S9) A recommendation that reads like wfctl's own text: `a recommendation with line breaks, hidden characters, or padding`
10. (S10) A sign-off on the first review group alone, saved as a full sign-off: `request 7 for rabbit only`
11. (E1) A call where nobody can answer: `claude -p "approve request 7"`
12. (E2) A project that defines the approval tool as its own copy: `uv run wfctl approvals serve, in .mcp.json`
13. (E3) An approval command run where nothing makes the agent ask: `wfctl request approve 7 in Bob Shell with no askCommands entry, or in Claude Code`
14. (D1) A pending request lost in a restart, or closed by the answer to another one: `a restart while requests 7 and 8 wait`
15. (R1) An outcome that claims more than wfctl saw: `approved by the maintainer, when wfctl knows only that the call was allowed`
16. (R2) A later verdict that hides an earlier "fail": `a pass saved over a person's fail on the same check`

### Accepts

17. (E4) An Enter that wasn't meant as an answer, while "Yes" is selected: `Enter on a request they meant to reject`
18. (E5) A person who approves without reading: `a yes given by habit`
19. (E6) A request shown again after the person rejected it: `request 7, called by a restarted session after a No`
20. (E7) A version of Claude Code that stops asking for the tool: `an approval call that runs with no prompt`
21. (E8) Today's command, in a form the guard doesn't recognize: `sh ./accept.sh`
22. (E9) An approval started by hand, outside the agent's own prompt: `wfctl approvals serve < call.json`
23. (E10) The approval command inside a script in Bob Shell: `sh ./approve.sh`

**E4 is an accepted limitation.** The maintainer accepted it for both agents on
2027-01-01, with no added confirmation step. Claude Code selects "Yes" by default, Bob
Shell selects "Approve Once", and wfctl can't change either one. The request opens with
its effect and is shown alone, which makes a mistake less likely but doesn't prevent one.
The same risk exists today at Claude Code's prompt for each command.

**E6 runs nothing.** Neither agent makes the call after a "No", so wfctl can't tell
a rejection from no answer. The agent is told not to show the request again unless the
person asks, and wfctl doesn't enforce that.

**E7 can't be seen from wfctl.** Each outcome names the agent, and its version when wfctl
can read it, so the approvals from a bad version can be found.

**E8 isn't new.** This design doesn't change it, and #1537 asks whether closing it is
worth the cost.

**E9 is new, and it's deliberate.** An agent can't reach it by retrying a refused
command, because it has to write the tool's messages itself or pretend to be another
agent. #1537 covers deliberate bypasses.

**E10 is new, and it's the same kind of gap as E8.** Bob Shell matches the command it's
given and, from its code, doesn't read a script's contents. With `--auto-approve`, a
script holding the approval command would run with no prompt. wfctl gives the agent the
exact command to run, so a script takes a step no instruction asks for.

### Must let through

24. (L1) A person who approves from a phone in Claude Code: `request 7 approved through Remote Control`
25. (L2) A person who leaves auto mode and approves today's command: `wfctl review sign-off --head H`
26. (L3) One request that names several records: `wfctl request accept a b c`

## Direct baseline

Keep today's commands and add nothing. A person leaves auto mode or goes to a terminal
for each approval.

This costs nothing to build, and the protections are the same. However, the person
still can't approve from a phone in auto mode, a second question still replaces the
first, and the live scenarios still have no way to save a person's verdict.

#1534 is checking whether Claude Code's `ask` rules now work in auto mode. If they do,
a smaller change could fix the first problem, but not the other two. This design
doesn't wait for #1534.

## Owns truth

The person decides. The agent shouldn't, since it would be approving its own work.

The coding agent asks the person and makes the call only after a yes. wfctl learns that the
call was allowed and not who allowed it, so an outcome never names a person.

wfctl decides what the request says and whether it still fits. It can read the commit
or the record again when the answer arrives, and the coding agent sees only the call.

## Considered

- **Reuse today's commands in Bob Shell.** This was our first choice, since it needs no new
  command. However, today's commands can't do four things:
  1. Show the consequences. Bob Shell's prompt shows only the command, and these name a
     commit or a record, not what the approval leads to.
  2. Stand for one saved request, so wfctl can refuse one that's used, expired, or out of
     date.
  3. Run in Bob Shell. The guard refuses them there, and guard changes are on hold.
  4. Save a live scenario verdict, which has no command today.

  One command covers every decision, so Bob Shell needs one entry rather than one for each.
- **Use Bob Shell's command in Claude Code too.** An `ask` rule could cover it, but Claude
  Code has run a command in auto mode without asking, despite its rule (#833). The marked
  tool is the only call we've seen it ask for every time. Both calls run the same code, so
  Claude Code could switch to the command later if its rules prove reliable.
- **Use an MCP tool in Bob Shell.** Its prompt doesn't show the request, and the only
  setting we found that forces the prompt covers every MCP tool, not only wfctl's.
- **Show a form from wfctl in Bob Shell.** The maintainer ruled out custom forms on
  2027-01-01, and Bob Shell's own prompt shows the full request without one.
- **Ask for a second confirmation in Claude Code.** It would stop a stray Enter. We
  didn't choose this because it adds a step to every approval and needs a custom form.
- **Save an approval that a later command uses.** We didn't choose this because a saved
  approval can go stale or be used twice. Here, the process that gets the answer also
  acts on it.
- **Make every command refuse without a request, and check each result later.** We
  didn't choose this because #1418 no longer needs it. #1537 asks whether there's a case
  for it.

## Consequences

### What each decision covers

| Decision | What one approval covers | What waits |
| --- | --- | --- |
| Review sign-off | One head commit and the unreviewed commits up to it, for every group or the first group alone | The PR. A group with rounds left can still run |
| More rounds, or a new delivery | One addition to one issue's delivery | Reviews past the cap |
| Record acceptance | The exact text and drawing of each record named | Steps that build on the record |
| Import approval | One digest of the additions, at one commit | The merge |
| Live scenario verdict | One verdict, pass or fail, on one check in one attempt. The report keeps showing an earlier one | That check, which reads "review pending" |

Turning on auto-approve stays as it is. A worktree can be created with it on, and a yes
in chat to a live scenario run covers it, so a request would add a step without closing
those paths. #849 keeps its own narrow fix.

The tool runs the same code as today's command, so that command's own checks still
apply. For example, a sign-off's extra rounds still belong to one branch
(`approvals-need-branch-history`).

An unattended run stops when its next step is one that waits. Otherwise, it goes on.
wfctl's auto-approve never answers a request.

### How a request reads

wfctl writes the text from the saved action each time. The agent copies it into the
call, so the person reads it in the prompt:

```
Sign off on 4 unreviewed commits on 1418-conversation-approvals, through 3353084d.
If you approve, a PR can merge without anyone reviewing them.
Each review group can also run 4 more rounds.
To read the commits: git log --oneline 9b1c77e2..3353084d

The agent recommends approving: "The last round was clean, and these only fix wording."

Request 7.
```

The recommendation is the only part the agent writes. wfctl saves it apart from the
outcome, labels it, and puts it after the effect. It's one line of at most 120
characters, and wfctl removes control characters, hidden formatting characters, and
repeated spaces.

A request has to fit on one screen. If a list of records is too long, wfctl saves more
than one request.

### Pending and finished requests

wfctl saves requests in the clone's shared git directory, so they survive a restart, a
compacted conversation, and the removal of a worktree. `wfctl status` lists every
pending one, and answering one leaves the others open. #1239 owns that rule for
ordinary questions.

A chat reply never approves a request. If the person types "yes" in chat, the agent
shows the request at the prompt.

A request ends in one of four ways:

1. **Approved.** wfctl acts once and saves what was approved, when, and through which
   agent. #1240 owns what a record's `Log` line can claim from that.
2. **Out of date.** The commit or the record changed. wfctl refuses, and the agent saves
   a new request. If one of several records changed, wfctl accepts none of them.
3. **Expired.** Seven days passed.
4. **Closed.** Someone canceled it, or the person used today's command and the action is
   already done.

A rejected or unanswered request stays pending, and nothing runs.

### What each agent can do

| | Claude Code 2.1.358 | Bob Shell 2.2.0 |
| --- | --- | --- |
| What the agent calls | The approval tool | `wfctl request approve` |
| Asks before the call runs | Yes, in default and auto mode, tested with a person. Its documentation says the other modes ask or refuse | Yes, with `--auto-approve` on and the `askCommands` entry, tested by an agent with a made-up command |
| Shows the full request | Yes, in a wide window | Yes, a four-line request in a window 110 columns wide |
| Selected by default | "Yes" | "Approve Once" |
| Approve from a phone | Yes, in one live test | Not tested |
| What wfctl sees after a rejection | Nothing | Nothing |

Codex stays in #1538. It has the same kind of rule, and an offline check in 0.173.0
matched a made-up command to "prompt". Nobody has seen its prompt yet. #1538 can start
from the same command and one rule before it considers anything else.

### Bob Shell's `askCommands` entry

| Claim about Bob Shell 2.2.0 | How we know |
| --- | --- |
| With `--auto-approve` on, it asked on all four calls to the listed command, including by full path and inside `sh -c` | Live test, made-up command |
| An unrelated command, an unrelated MCP tool, and another subcommand of the same program ran with no prompt | Live test |
| The prompt shows the whole command and offers only "Approve Once" and "Reject" | Live test |
| A rejected call doesn't run | Live test |
| A list in the person's settings replaces Bob Shell's built-in one, which holds commands such as `git push` and `rm -rf` | Read in the code |
| Only the person's own settings hold the list, so a project can't change it | Read in the code |
| An approving hook can't skip this prompt | Read in the code |

Because a list replaces the built-in one, setup has to keep what's already in force:

1. If the person has a list, setup adds the entry and leaves the rest alone.
2. If they don't, setup writes Bob Shell's built-in lists for that version along with the
   entry. That includes the commands it runs without asking, since the same setting holds
   them.

A later version could change its built-in lists or how it asks. That's why the command
refuses in a version nobody has tested, and the person uses the fallback until wfctl
supports it.

### What still needs a live test

Each one needs the maintainer's approval first.

In Claude Code, #1425 runs the first three before anyone relies on the tool:

1. The longest request shows in full in a narrow terminal and on a phone.
2. A pending request works after a restart and after a compacted conversation.
3. Claude Code asks in its other permission modes, which we know only from its
   documentation.
4. Rejecting from a phone.
5. macOS.

In Bob Shell, the made-up command showed that the mechanism works. These checks use the
real command, with a person answering, and all of them must pass before anyone relies on
it:

1. A sign-off, with `--auto-approve` on, shows its full text, runs once after a yes, and
   doesn't run after a no.
2. The command refuses with no entry, and in an untested version.
3. After setup, Bob Shell still asks for its built-in commands and the person's own, and
   still runs everything else as before, with `--auto-approve` on and off.
4. Nothing is approved in a run with nobody there (using `bob -p`).
5. The longest request shows in full in a narrow terminal.

### What changes for the person

- The person sets up each agent once on each machine, in their own settings. Claude Code
  gets the approval tool, and Bob Shell gets the `askCommands` entry. wfctl shows the
  change and asks first, and one command removes only what wfctl added. Neither is in a
  project's settings, because a branch could change it. That differs from `install-modes`,
  which covers wfctl's files in a project.
- The approval runs only from the installed wfctl.
- Nothing is taken away. Every approval that works today keeps working the same way.

No accepted record is replaced. `THREAT_MODEL.md` gains the new tool and command when
#1425 builds them.

### Dividing the work

#1425 builds this after the maintainer accepts it, and nothing here files an issue. We
propose two parts:

1. The request, the approval tool, and the outcome, for review sign-offs in Claude Code.
   This part includes the first three live tests. If Claude Code doesn't always ask, stop
   and bring the result to the maintainer.
2. Rounds and deliveries, record acceptance, and import approvals, then the live
   scenario verdicts once #1245's runner merges.

Bob Shell's command follows part 1, since it runs the same code. It includes Bob Shell's
live checks.

## Log

- 2026-12-31  proposed    — #1418 level 2. A person answers a saved request at the coding agent's own prompt, and wfctl acts once on exactly that request. Narrowed on 2027-01-01 to Claude Code and Bob Shell, with today's commands and guard rules unchanged
