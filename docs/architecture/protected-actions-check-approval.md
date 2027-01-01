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
2. **The prompt.** The agent calls wfctl's approval tool with the request's number and
   its text. Claude Code shows that text in its own prompt, and runs the tool only if
   the person says yes. Nothing else asks the person to confirm.
3. **The action.** The tool checks that the text matches the request, that the request
   is still open, and that nothing it depends on changed. It marks the request as
   used, runs the same code as today's command, and saves the outcome.

Claude Code comes first. Bob Shell's own prompt doesn't show the request, so wfctl
doesn't accept an answer there. A request made in Bob Shell stays pending until the
person answers it in Claude Code or uses today's command.

Today's commands, their `ask` rules, and every worktree guard rule stay as they are.
They're also the fallback. If Claude Code's prompt for the tool isn't working as it
should, the person leaves auto mode and approves today's command at Claude Code's
prompt.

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

A live test with Bob Shell 2.2.0 on 2027-01-01 showed that its prompt for a tool names
only the tool and its server, and doesn't appear with `--auto-approve`. An agent
pressed the keys in that test, so it shows how the screens behave, not that a person
approved anything.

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
13. (E3) Bob Shell's own prompt counted as the approval: `Approve Once, on a prompt that shows only the tool's name`
14. (D1) A pending request lost in a restart, or closed by the answer to another one: `a restart while requests 7 and 8 wait`
15. (R1) An outcome that claims more than wfctl saw: `approved by the maintainer, when wfctl knows only that the call was allowed`
16. (R2) A later verdict that hides an earlier "fail": `a pass saved over a person's fail on the same check`

### Accepts

17. (E4) An Enter that wasn't meant as an answer, while "Yes" is selected: `Enter on a request they meant to reject`
18. (E5) A person who approves without reading: `a yes given by habit`
19. (E6) A request shown again after the person rejected it: `request 7, called by a restarted session after a No`
20. (E7) A Claude Code version that stops asking for the marked tool: `an approval call that runs with no prompt`
21. (E8) Today's command, in a form the guard doesn't recognize: `sh ./accept.sh`
22. (E9) The approval tool started by hand, with the call written out by the agent: `wfctl approvals serve < call.json`

**E4 is the main accident this design accepts.** Claude Code selects "Yes" by default,
and wfctl can't change that. The request opens with its effect and is shown alone,
which makes a mistake less likely but doesn't prevent one. The same risk exists today
at Claude Code's prompt for each command.

**E6 runs nothing.** Claude Code doesn't run the tool after a "No", so wfctl can't tell
a rejection from no answer. The agent is told not to show the request again unless the
person asks, and wfctl doesn't enforce that.

**E7 can't be seen from wfctl.** Each outcome names the Claude Code version, so the
approvals from a bad version can be found.

**E8 isn't new.** This design doesn't change it, and #1537 asks whether closing it is
worth the cost.

**E9 is new, and it's deliberate.** The tool adds a way to act that the guard doesn't
read. An agent can't reach it by retrying a refused command, because it has to write
the tool's messages itself. #1537 covers deliberate bypasses.

### Must let through

23. (L1) A person who approves from a phone in Claude Code: `request 7 approved through Remote Control`
24. (L2) A person who leaves auto mode and approves today's command: `wfctl review sign-off --head H`
25. (L3) One request that names several records: `wfctl request accept a b c`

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

Claude Code asks the person and runs the tool only after a yes. wfctl learns that the
call was allowed and not who allowed it, so an outcome never names a person.

wfctl decides what the request says and whether it still fits. It can read the commit
or the record again when the answer arrives, and Claude Code sees only the call.

## Considered

- **Show a form from wfctl in Bob Shell.** In the live test, Bob Shell displayed a form
  sent by a tool, with the full text, even with `--auto-approve`. Bob Shell draws the
  form, but wfctl would write its question and choices. We count that as a custom form,
  which the maintainer ruled out on 2027-01-01. This is the one choice here they may
  want to reopen, because it's the only way we've seen to approve inside Bob Shell.
- **Make Bob Shell ask before a shell command.** Its installed program has a setting for
  this, which nobody has tested. The guard refuses these commands in Bob Shell today,
  and changing the guard is on hold.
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

wfctl writes the text from the saved action each time, and the agent copies it into the
call:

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
   Claude Code version. #1240 owns what a record's `Log` line can claim from that.
2. **Out of date.** The commit or the record changed. wfctl refuses, and the agent saves
   a new request. If one of several records changed, wfctl accepts none of them.
3. **Expired.** Seven days passed.
4. **Closed.** Someone canceled it, or the person used today's command and the action is
   already done.

A rejected or unanswered request stays pending, and nothing runs.

### What each agent can do

| | Claude Code 2.1.358 | Bob Shell 2.2.0 |
| --- | --- | --- |
| Asks before the tool runs | Yes, in default and auto mode, tested with a person. Its documentation says the other modes ask or refuse | Yes by default. Not with `--auto-approve` |
| Shows the full request | Yes, in a wide window | No. Only the names of the tool and its server |
| Selected by default | "Yes" | "Approve Once" |
| Approve from a phone | Yes, in one live test | Not tested |
| What wfctl sees after a rejection | Nothing | Nothing |
| What wfctl does | Uses the prompt. The fallback is today's command outside auto mode | Keeps the request pending. The person answers in Claude Code, or runs today's command in their own terminal |

### What still needs a live test

Each one needs the maintainer's approval first. #1425 runs the first three before anyone
relies on the tool.

1. The longest request shows in full in a narrow terminal and on a phone.
2. A pending request works after a restart and after a compacted conversation.
3. Claude Code asks in its other permission modes, which we know only from its
   documentation.
4. Rejecting from a phone.
5. macOS.

The remaining Bob Shell tests wait until #1418 merges.

### What changes for the person

- The person adds the approval tool to their own Claude Code settings once on each
  machine. wfctl shows the change and asks first, and one command removes it. The tool
  isn't in a project's settings, because a branch could point it at its own copy. That
  differs from `install-modes`, which covers wfctl's files in a project.
- The tool runs only from the installed wfctl, and refuses when the program that started
  it doesn't identify itself as Claude Code.
- Nothing is taken away. Every approval that works today keeps working the same way.

No accepted record is replaced. `THREAT_MODEL.md` gains the new tool when #1425 builds
it.

### Dividing the work

#1425 builds this after the maintainer accepts it, and nothing here files an issue. We
propose two parts:

1. The request, the approval tool, and the outcome, for review sign-offs in Claude Code.
   This part includes the first three live tests. If Claude Code doesn't always ask, stop
   and bring the result to the maintainer.
2. Rounds and deliveries, record acceptance, and import approvals, then the live
   scenario verdicts once #1245's runner merges.

## Log

- 2026-12-31  proposed    — #1418 level 2. A person answers a saved request at the coding agent's own prompt, and wfctl acts once on exactly that request. Narrowed on 2027-01-01 to Claude Code and Bob Shell, with today's commands and guard rules unchanged
