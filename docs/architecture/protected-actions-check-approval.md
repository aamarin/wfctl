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
2. **The prompt.** The agent calls wfctl's approval tool for that request, and the
   coding agent's own prompt asks the person. The tool runs only if they say yes.
   Nothing else asks them to confirm.
3. **The action.** The tool checks that the request is still open and that nothing it
   depends on changed. It marks the request as used, runs the same code as today's
   command, and saves the outcome.

The person reads the request in a different place in each agent:

- **Claude Code,** which comes first, shows the request's text in the prompt. The tool
  refuses if that text doesn't match the request.
- **Bob Shell** shows only the tool's name in its prompt. So the agent first shows the
  request's text in the conversation, then calls a tool named for that one request. The
  prompt's title reads "Approve Request 7 Sign Off 3353084d (wfctl)", so the person can
  match it to the text above it.

wfctl uses Bob Shell's prompt only after the live tests listed under Consequences pass.
Until then, a request made in Bob Shell stays pending, and the person answers it in
Claude Code or uses today's command.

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
approved anything. Bob Shell's installed code shows two ways around those limits, which
"Bob Shell's prompt" under Consequences describes. Nobody has run either one.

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
6. (S6) A call in Claude Code whose text differs from the request's: `request 7 called with a milder effect`
7. (S7) An edit to the saved request that hides its effect: `a script that rewrites request 7's description and leaves its action alone`
8. (S8) A request that expired before anyone answered: `request 7, answered eight days after it was saved`
9. (S9) A recommendation that reads like wfctl's own text: `a recommendation with line breaks, hidden characters, or padding`
10. (S10) A sign-off on the first review group alone, saved as a full sign-off: `request 7 for rabbit only`
11. (E1) A call where nobody can answer: `claude -p "approve request 7"`
12. (E2) A project that defines the approval tool as its own copy: `uv run wfctl approvals serve, in .mcp.json`
13. (E3) A call in Bob Shell while its settings let the prompt be skipped: `request 7 called with --auto-approve, and no setting that forces the prompt`
14. (D1) A pending request lost in a restart, or closed by the answer to another one: `a restart while requests 7 and 8 wait`
15. (R1) An outcome that claims more than wfctl saw: `approved by the maintainer, when wfctl knows only that the call was allowed`
16. (R2) A later verdict that hides an earlier "fail": `a pass saved over a person's fail on the same check`

### Accepts

17. (E4) An Enter that wasn't meant as an answer, while "Yes" is selected: `Enter on a request they meant to reject`
18. (E5) A person who approves without reading: `a yes given by habit`
19. (E6) A request shown again after the person rejected it: `request 7, called by a restarted session after a No`
20. (E7) A version of Claude Code or Bob Shell that stops asking for the tool: `an approval call that runs with no prompt`
21. (E10) Text in a Bob Shell conversation that differs from the saved request: `the agent shortens request 7 before the prompt`
22. (E8) Today's command, in a form the guard doesn't recognize: `sh ./accept.sh`
23. (E9) The approval tool started by hand, with the call written out by the agent: `wfctl approvals serve < call.json`

**E4 is an accepted limitation.** The maintainer accepted it for Claude Code on
2027-01-01, with no added confirmation step. Claude Code selects "Yes" by default, and
wfctl can't change that. The request opens with its effect and is shown alone, which
makes a mistake less likely but doesn't prevent one. The same risk exists today at Claude
Code's prompt for each command. Bob Shell selects "Approve Once", so the risk is the same
there, and the maintainer hasn't decided on that one.

**E6 runs nothing.** Neither agent runs the tool after a "No", so wfctl can't tell
a rejection from no answer. The agent is told not to show the request again unless the
person asks, and wfctl doesn't enforce that.

**E7 can't be seen from wfctl.** Each outcome names the agent, and its version when wfctl
can read it, so the approvals from a bad version can be found.

**E10 is the cost of Bob Shell's short prompt.** The agent writes the text in the
conversation, and wfctl can't see what it wrote. The title limits the damage, because
wfctl writes it, and it names the request, the kind of action, and the commit. It doesn't
say what the action leads to, such as a PR merging unreviewed.

**E8 isn't new.** This design doesn't change it, and #1537 asks whether closing it is
worth the cost.

**E9 is new, and it's deliberate.** The tool adds a way to act that the guard doesn't
read. An agent can't reach it by retrying a refused command, because it has to write
the tool's messages itself. #1537 covers deliberate bypasses.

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

The coding agent asks the person and runs the tool only after a yes. wfctl learns that the
call was allowed and not who allowed it, so an outcome never names a person.

wfctl decides what the request says and whether it still fits. It can read the commit
or the record again when the answer arrives, and the coding agent sees only the call.

## Considered

- **Show a form from wfctl in Bob Shell.** In the live test, it displayed the full text
  even with `--auto-approve`, and wfctl would know what the person read. We didn't choose
  this because the maintainer ruled out custom forms on 2027-01-01.
- **Use one approval tool for every request in Bob Shell.** The prompt would read the same
  for each request, so the person couldn't tell which one they were approving.
- **Make Bob Shell ask before a shell command.** Its code has a setting for this, but the
  guard refuses these commands in Bob Shell today, and changing the guard is on hold.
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

wfctl writes the text from the saved action each time. The agent copies it into the call in
Claude Code, and into the conversation in Bob Shell:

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
| Asks before the tool runs | Yes, in default and auto mode, tested with a person. Its documentation says the other modes ask or refuse | Yes by default. Not with `--auto-approve`, unless a setting forces it |
| Shows the full request | Yes, in a wide window | Not in the prompt. The text is in the conversation above it |
| Selected by default | "Yes" | "Approve Once" |
| Approve from a phone | Yes, in one live test | Not tested |
| What wfctl sees after a rejection | Nothing | Nothing |
| What wfctl does when it can't rely on the prompt | The person leaves auto mode and approves today's command | The request stays pending. The person answers in Claude Code, or runs today's command in their own terminal |

### Bob Shell's prompt

| Claim about Bob Shell 2.2.0 | How we know |
| --- | --- |
| The prompt names the tool and its server, and none of the call's text | Live test |
| "Approve Once" is selected, and Enter alone approves | Live test |
| A rejected call never reaches the tool | Live test |
| `--auto-approve` skips the prompt with the default settings | Live test |
| The title is the tool's own name, so a tool named for request 7 shows "Request 7" | Live test for the fixed name we used. Read in the code for the rest |
| Putting `mcp` in `approval.forbiddenApprovalGroups` forces the prompt, even with `--auto-approve`, an approving hook, or an earlier "Approve for task". It also removes the "Approve for task" choice | Read in the code |
| Bob Shell picks up a tool added during a session | Read in the code |
| A person can match the title to the text above it | Inferred from the request number in both. Nobody has tried it |
| The new tool is ready in the same turn, long text shows in full, and nothing comes between the text and the prompt | Unknown |

wfctl offers one tool for each pending request, and removes it when the request ends. The
tool refuses unless the person's own Bob Shell settings have that `mcp` entry. The entry
makes Bob Shell ask before every MCP tool, not only wfctl's, so the person decides whether
to add it.

### What still needs a live test

Each one needs the maintainer's approval first.

In Claude Code, #1425 runs the first three before anyone relies on the tool:

1. The longest request shows in full in a narrow terminal and on a phone.
2. A pending request works after a restart and after a compacted conversation.
3. Claude Code asks in its other permission modes, which we know only from its
   documentation.
4. Rejecting from a phone.
5. macOS.

In Bob Shell, wfctl doesn't use the prompt until all three pass:

1. The prompt appears for a tool added during the session, and its title names the request.
2. With the `mcp` entry, the prompt still appears with `--auto-approve`.
3. With two requests pending, the full text is right above its own prompt, and a person can
   tell which one they're answering.

### What changes for the person

- The person adds the approval tool to their own settings for each agent, once on each
  machine. wfctl shows the change and asks first, and one command removes it. The tool
  isn't in a project's settings, because a branch could point it at its own copy. That
  differs from `install-modes`, which covers wfctl's files in a project.
- The tool runs only from the installed wfctl. Its entry names the agent, because Bob Shell
  identifies itself to a tool only by the name of a library it uses.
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

Bob Shell joins whichever part is under way when its live tests pass.

## Log

- 2026-12-31  proposed    — #1418 level 2. A person answers a saved request at the coding agent's own prompt, and wfctl acts once on exactly that request. Narrowed on 2027-01-01 to Claude Code and Bob Shell, with today's commands and guard rules unchanged
