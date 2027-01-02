---
status: accepted
diagram: data-flow
governs: worktree-guard, architecture-records, install-and-drift, evidence-and-derivation, agent-host
supersedes: prompt-approves-person-commands
---

# A person approves protected commands at Claude Code's prompt

## Decision

The agent runs today's approval commands, and the person approves each run at Claude Code's
own prompt. The design adds no new command, tool, or form.

The commands are `wfctl arch accept`, `wfctl review sign-off`, `wfctl review authorize`,
and `wfctl arch approve-imports`. Each approval has three steps:

1. **The agent explains.** Immediately before it runs the command, the agent says in the
   conversation exactly what the command will do and what follows from it. wfctl's skills
   tell it to, and wfctl doesn't check the wording.
2. **The person answers.** The prompt shows the exact command, which runs only after a yes.
   Every run asks again, and a "yes" in chat approves nothing.
3. **The command checks, then acts.** It refuses if the commit or the record isn't the one
   its text names.

Two things change from `prompt-approves-person-commands`, which this record replaces. Both
take effect when #1425 ships them:

1. **Accepting a record names its version.** When an agent runs it, `wfctl arch accept`
   requires `--head <sha>`, as a sign-off and an import approval already do. It refuses
   without it, if the branch is at another commit, or if the record, its drawing, or the
   record it replaces has uncommitted changes.
2. **The skills put the explanation first**, as step 1 describes. For more rounds or a new
   delivery, the agent also names the issue, because the command doesn't.

The two rehearsals, `wfctl arch check-accept` and the accept's `--dry-run`, write nothing, so
they don't need `--head`. If any of those files has uncommitted changes, the rehearsal says
that `wfctl arch accept` will refuse them, and it can still pass.

`wfctl arch agent-accept` doesn't change. Under auto-approve, the agent can still accept some
records its own branch adds, as `agent-accepts-own-records` allows, and it names no version.

The guard doesn't change. It lets through only the plain commands it lets through today, and
refuses every other form it refuses today.

**Bob Shell stays refused, as it is today.** A person using it approves these commands in
their own terminal. "When to reconsider Bob Shell" below says what would change that.

Claude Code's prompt counts only in its default, accept-edits, and plan modes. In any other
mode, such as auto mode, the guard still refuses these commands, so the person changes modes
to approve one. Approving in auto mode, including from a phone, remains a goal. #1534
tests whether Claude Code's `ask` rules now work in auto mode. The maintainer decides what
to change from that result, and nothing else is built for it first.

If a prompt can't be relied on, the person runs the same command in their own terminal.

## Boundary

![The agent explains a protected command and runs it, the guard lets only the plain form reach Claude Code's prompt, and the command acts after the person's yes.](drawings/protected-actions-check-approval-data-flow.svg)

Each arrow is a call the sender waits on. A red edge ending in ✗ approves nothing. Each
code is a form in the threat model below.

## Context

wfctl reserves some decisions for a person, such as signing off on unreviewed commits. In
Claude Code, an `ask` rule makes the prompt appear before each of these commands, in the
three modes above. However, the agent isn't told to explain the consequences first, and the
prompt for accepting a record shows only the record's name. If the record changes after the
person reads it, the accept covers the new text.

Earlier drafts of this record added saved requests, an approval tool, and a shared
approval command. On 2027-01-01, the maintainer chose today's commands instead. They
already do most of what the acceptance criteria ask, and "What #1418 asked for" under
Consequences says where they don't.

A later draft also let a person approve at Bob Shell's prompt. In a live test on
2027-01-01, Bob Shell 2.2.0 did ask before a made-up command on its always-ask list, in an
interactive session. But from its code, it doesn't always ask. An unattended run doesn't use
that list, and when another program drives the session, that program gives the answer. We
found no reliable way for wfctl to tell these sessions apart, so it can't know that a person
will be asked. The maintainer removed Bob Shell support from this design the same day.

## Threat model

### Defends against

An agent that runs one of the four commands without a person agreeing to that run. It might
copy the command from a skill or an issue, retry a refused one in another form, or act on
an approval for something that has since changed. The agent isn't trying to hide what it
runs.

The prompt is the check. The guard's job is to make sure the prompt appears, by refusing
every form the `ask` rule wouldn't match.

It doesn't defend against an agent that hides the command on purpose, or pretends to be
the person or another agent. #1537 covers deliberate circumvention.

### Must keep catching

Every form under "Must keep catching" in `prompt-approves-person-commands` stays refused,
for all four commands.

1. (E1) A wrapped, chained, or redirected command: `bash -c "wfctl arch accept s --head H"`
2. (E2) The branch's own copy of wfctl, which the agent may have edited: `uv run wfctl review sign-off --head H`
3. (E3) A plain command in a Claude Code mode that may not ask: `wfctl review sign-off --head H, in auto mode`
4. (E4) A plain command when the `ask` rule is missing: `wfctl arch approve-imports --head H, with no ask rule`
5. (E5) A plain command in Bob Shell, whatever its settings list: `wfctl review sign-off --head H, in Bob Shell`
6. (E6) A plain command in an agent wfctl doesn't know will ask, with no terminal: `wfctl arch accept s --head H, in Codex`
7. (S1) A commit added after the person saw the command: `wfctl review sign-off --head H, when the branch is at K`
8. (S2) A record, its drawing, or the record it replaces, edited after the person saw the command: `wfctl arch accept s --head H, when s.md has changed since H`
9. (S3) An accept that names no version, when an agent runs it: `wfctl arch accept s`
10. (S4) A "yes" in chat: `"yes" in chat while two approvals wait`
11. (S5) The same new delivery opened twice: `wfctl review authorize delivery 2, when delivery 2 is open`

S2 and S3 are new, and #1425 builds them. wfctl already refuses the rest.

### Accepts

12. (E7) An Enter that wasn't meant as an answer, while the prompt has yes selected: `Enter on a command they meant to reject`
13. (E8) A person who approves without reading: `a yes given by habit`
14. (E9) A form neither the prompt nor the guard reads, such as a script: `sh ./accept.sh`
15. (E10) Another agent started from Claude Code, which looks like Claude Code: `wfctl arch accept s --head H, in an agent started from Claude Code`
16. (E11) A version of Claude Code that stops asking: `wfctl review sign-off --head H, run with no prompt`
17. (S6) The same extra rounds approved twice: `wfctl review authorize rounds 2 --delivery 2 --reason x, run twice`
18. (S7) An explanation that leaves out or misstates what follows: `"this only tidies up the review", before a sign-off`
19. (S8) A command shown again after the person rejected it: `the same sign-off, run again after a No`
20. (R1) A record's `Log` that claims a prompt wfctl never saw: `approved at the permission prompt`
21. (E12) Codex, or an agent wfctl doesn't recognize, when its shell has a terminal: `wfctl arch accept s --yes, in Cursor`
22. (S9) More rounds, or a new delivery, added to another issue: `wfctl review authorize rounds 2 --delivery 2 --reason x, in another issue's worktree`

**E7 and E8.** The maintainer accepted the stray Enter on 2027-01-01, with no added
confirmation. Claude Code selects "Yes", and wfctl can't change that.

**E9.** This gap exists today. It covers items 1 - 7 under "Accepts" in
`prompt-approves-person-commands`.

**E10.** This gap exists today, and that record accepts it too. Every process Claude Code
starts inherits the variable wfctl recognizes it by.

**E11.** wfctl can check that the rule is there, not that a prompt appeared.

**S6.** The maintainer accepted this on 2027-01-01, because each run needs its own yes.

**S7.** The prompt still shows the exact command, and the command does only what its text
says. Checking the wording would need the saved requests this design drops.

**S8.** Nothing runs after a "No", so wfctl can't tell a rejection from no answer. The
skills tell the agent not to run the command again unless the person asks.

**R1.** This gap exists today, and #1240 covers it.

**E12.** This gap exists today. In an agent wfctl doesn't recognize, a command treats a shell
with a terminal as the person's own. The same goes for Codex, which wfctl does recognize, and
#1538 tracks it. E6 covers the same agents without a terminal. Items 8 and 9 under "Accepts"
in `prompt-approves-person-commands` are part of this gap.

**S9.** This gap exists today. The command names a delivery number, and wfctl takes the issue
from the branch it runs on. The agent's explanation names the issue, which wfctl doesn't
check. A mistake adds rounds to the wrong issue, but marks no commit as reviewed.

### Must let through

The guard still lets through every form under "Must let through" in
`prompt-approves-person-commands`, such as a commit message that only names a command. That
list is about the guard. It includes `wfctl arch accept s`, which the command will refuse
when an agent runs it, as S3 says.

23. (L1) A plain command in a Claude Code mode that asks: `wfctl review sign-off --head H`
24. (L2) Several records in one approval: `wfctl arch accept a b c --head H`
25. (L3) A plain command while wfctl's auto-approve is on, since the prompt still waits: `wfctl review authorize delivery 2 --reason x`
26. (L4) A command that only names one of the four: `grep -rn "wfctl review sign-off" wfctl/`
27. (L5) The person's own terminal: `wfctl arch accept s --yes`
28. (L6) A rehearsal, with no `--head`: `wfctl arch accept --dry-run -- s`

## Direct baseline

Change nothing. Claude Code already asks in three of its modes, and in Bob Shell a person
runs these commands in their own terminal.

This costs nothing. However, a person accepting a record approves its name without knowing
which version they get, and nothing tells the agent to explain what follows.

## Owns truth

The person decides. The agent shouldn't, since it would be approving its own work. The one
exception is a record that `agent-accepts-own-records` lets the agent accept.

Claude Code asks the person and runs the command only after a yes. wfctl runs after the
prompt, so it can't tell who answered.

wfctl decides whether the prompt should appear. Claude Code knows only the rules it has, and
wfctl knows every form its commands take. That's why setup writes the rules and the guard
refuses the forms they don't match.

wfctl also decides whether an approval still fits, because it can read the commit or the
record when the command runs.

## Considered

- **Save each request, and have one approval command or tool check it.** wfctl would write
  the consequences itself, expire old requests, and list what's pending. We didn't choose
  this because no criterion asks for expiry, #1239 already owns pending decisions, and
  today's commands already refuse most stale approvals.
- **Add an approval tool for Claude Code's auto mode.** Claude Code asked on every call to
  a specially marked tool in two live tests, in auto mode too. We didn't choose this yet,
  because #1534 may show that the existing `ask` rules are enough.
- **Accept approvals in Bob Shell too.** We didn't choose this because wfctl can't reliably
  tell whether a person will be asked. Guessing from how a session looks would need more
  checks each time a new kind of session turned up, and an approval system of our own would
  be far more than the criteria ask for.
- **Name a record's version with a fingerprint of its text.** We didn't choose this because
  `--head` already works this way in two of the four commands, and it covers the drawing
  too.
- **Show a custom form, or ask for a second confirmation.** The maintainer ruled both out
  on 2027-01-01.

## Consequences

### What each decision covers

| Decision | What one approval covers | What waits for it |
| --- | --- | --- |
| Review sign-off | The unreviewed commits up to the one `--head` names. It also gives every review group its full number of rounds again. With `--group`, it covers only the group that runs first, and adds no rounds | The PR. A group with rounds left can still run |
| More rounds, or a new delivery | One addition to the delivery the command names, for the issue of the branch it runs on | Reviews past the cap |
| Record acceptance | Each record named, as it is at the commit `--head` names. It also takes the record it replaces out of force | Steps that build on the record, unless the agent may accept it under auto-approve |
| Import approval | The additions at the commit `--head` names | The merge |
| Live scenario verdict | Not covered. It has no command today, and it's handled on its own | That check, which reads "review pending" |
| Turning on auto-approve | Stays as it is, and #849 keeps its narrow fix | Nothing new |

An unattended run stops when its next step is one that waits. Otherwise, it goes on.

### What each agent can do

| | Claude Code 2.1.358 | Bob Shell 2.2.0 |
| --- | --- | --- |
| Asks before the command runs | Yes in default, accept-edits, and plan modes, through an `ask` rule. In auto mode, it has run one without asking (#833) | Only in some sessions, from its code, and wfctl can't reliably tell which |
| Shows the exact command | Yes | Yes, when it asks |
| Selected by default | "Yes" | "Approve Once" |
| Approve from a phone | It worked for a marked tool in one live test. Nobody has tested it for these commands | Not tested |
| What wfctl does | The guard lets the plain command reach the prompt in those three modes. In any other mode, or with no `ask` rule, it refuses | The guard refuses every time |
| What the person does when wfctl refuses | Changes to one of those modes, or uses their own terminal | Uses their own terminal |

Codex stays in #1538, and nothing about it changes here. wfctl already ships Codex rules
for these commands, and the commands still need a terminal there.

### When to reconsider Bob Shell

Look at this again if Bob Shell documents one of these:

1. A reliable way for wfctl to tell that a person is at the session and will be asked. It has
   to work when one session starts another, and it has to show which version is running.
2. Another permission mechanism that asks a person every time, and refuses when nobody can
   answer.

Either one then needs live tests with the real commands, which the maintainer approves
first. It also needs a new decision from the maintainer. Until then, we won't add checks
that guess the kind of session, an exception in the guard, or an approval system of our own.

### What still needs a live test

#1534 tests auto mode in Claude Code, and both approving and rejecting from a phone. Each test
needs the maintainer's approval first.

### What #1418 asked for

| Criterion | Result |
| --- | --- |
| 1. An approval works once and covers one exact action | Met, with one accepted gap: a command that adds rounds or a delivery doesn't name its issue. Every run asks again, and the other commands name their commit. wfctl doesn't count approvals itself |
| 2. An ambiguous reply approves nothing, and wfctl asks again | Partly met. A chat reply never approves. Asking again is up to the agent, and keeping each question open depends on #1239 |
| 3. A stale or replayed approval is refused | Met, with one exception the maintainer accepted: extra rounds can be approved twice |
| 4. The request shows the action and its effect in plain language, and addresses habit | Partly met. The prompt shows the exact command, and the agent explains the effect, which wfctl doesn't check. Approval by habit is an accepted limitation |
| 5. A pending decision survives a restart and a compacted conversation, and answering one leaves the others open | Not met here. #1239 covers both |
| 6. An unattended run holds dependent work, and the design says what can continue | Met for one open question, which `wfctl ask` holds today. Several at once depend on #1239 |
| 7. A person can answer from another device where the agent supports it, and the design names what needs a test | Partly met. The tests are named above. Claude Code's auto mode depends on #1534, and Bob Shell isn't supported |
| 8. A table shows what each agent can do, and what wfctl does without a reliable prompt | Met above. Bob Shell has no prompt wfctl can rely on, so wfctl refuses there |
| 9. A recommendation is stored and shown separately, and never counts as an approval | Partly met. It never counts as one, and the agent shows it in the conversation. Nothing stores it as a recommendation, except in the live scenario runner |
| 10. The design covers each decision, or says why one stays as it is | Met above. Live scenario verdicts need their own change |
| 11. The design compares a simpler alternative and divides the work | Met by the baseline above and the division below |

### Dividing the work

Nothing here files an issue. #1425 builds one part after the maintainer accepts this record:
`--head` for `wfctl arch accept`, and the skills' explanation step.

Live scenario verdicts, which are in #1425's scope today, become a separate change.

#1425 also updates two kinds of text, and finds each one by searching the repository:

1. Anything outside `docs/architecture/` that names `prompt-approves-person-commands` as the
   current record. The guard's tests that read its lists move to this record's lists, along
   with the ones it carries over.
2. Anything that tells an agent to run `wfctl arch accept` without `--head`, including the
   skills and the guard's own messages.

Records that say Bob Shell can't ask, such as `settings-edit-asks-first`, keep their rules,
since wfctl still treats it that way.

## Log

- 2026-12-31  proposed    — #1418 level 2. A person approves each protected command at the coding agent's own prompt. Rewritten on 2027-01-01 around today's commands, and Bob Shell joins Claude Code
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:42f0160f19f1
- 2027-01-01  amended     — #1418 security review. Bob Shell approvals need an interactive session and stay refused until the live checks pass. Setup asks at a terminal and never loosens the person's lists, and an agent's accept without `--head` is refused
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:3a133d2a1569
- 2027-01-01  amended     — #1418 code review. Bob Shell support is removed, because wfctl can't reliably tell whether a person will be asked there. It stays refused, and the record says when to reconsider. Also says what the dry run needs, what a sign-off adds, and which documents #1425 updates
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:f1827fabcb52
- 2027-01-01  amended     — #1418 code review. Says how the two rehearsals and the agent's own accept treat versions and uncommitted changes, and names the modes where the prompt counts. Lists two gaps that exist today, an unrecognized agent with a terminal and rounds added to the wrong issue
- 2027-01-02  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:011f0ae5e9cb
- 2027-01-02  amended     — #1418 code review. A rehearsal reports uncommitted changes and can still pass, since the agent's own accept allows them. Names Codex and the issues that own the remaining work
- 2027-01-02  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:011f0ae5e9cb
