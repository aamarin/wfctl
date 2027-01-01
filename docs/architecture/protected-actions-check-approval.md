---
status: accepted
diagram: data-flow
governs: worktree-guard, architecture-records, install-and-drift, evidence-and-derivation, agent-host
supersedes: prompt-approves-person-commands
---

# A person approves protected commands at the agent's own prompt

## Decision

The agent runs today's approval commands, and the person approves each run at the
coding agent's own prompt. This already works in Claude Code. It extends to interactive
Bob Shell sessions, and the design adds no new command, tool, or form.

The changes below take effect when #1425 ships them. Until then, wfctl refuses these
commands in Bob Shell, and accepting a record doesn't name its version.

The commands are `wfctl arch accept`, `wfctl review sign-off`, `wfctl review authorize`,
and `wfctl arch approve-imports`. Each approval has three steps:

1. **The agent explains.** Immediately before it runs the command, the agent says in the
   conversation exactly what the command will do and what follows from it. wfctl's skills
   tell it to, and wfctl doesn't check the wording.
2. **The person answers.** The agent's own prompt shows the exact command, which runs only
   after a yes. Every run asks again, and a "yes" in chat approves nothing.
3. **The command checks, then acts.** It refuses if the commit or the record isn't the one
   its text names.

Four things change from `prompt-approves-person-commands`, which this record replaces:

1. **Bob Shell can ask, in an interactive session.** The worktree guard and the four
   commands accept Bob Shell when two things are true. The person's own settings list all
   four commands in `askCommands`, which an interactive session always asks about. And
   wfctl can tell that the session is interactive, as E13 - E15 below describe. If either
   one is missing, both refuse.
2. **Accepting a record names its version.** When an agent runs it, `wfctl arch accept`
   requires `--head <sha>`, as a sign-off and an import approval already do. It refuses
   without it, if the branch is at another commit, or if the record or its drawing has
   uncommitted changes.
3. **Setup covers Bob Shell.** `install-skills --agent bob` adds the four entries after the
   person says yes at a terminal, and keeps the permission settings already in force.
4. **The skills put the explanation first**, as step 1 describes.

The guard's matching doesn't change. It lets through only the plain commands it lets
through today, and refuses every other form it refuses today, in both agents.

In Claude Code's auto mode, the guard still refuses these commands, so the person leaves
auto mode to approve one. Approving there, including from a phone, remains a goal. #1534
tests whether Claude Code's `ask` rules now work in auto mode. The maintainer decides what
to change from that result, and nothing else is built for it first.

If a prompt can't be relied on, the person runs the same command in their own terminal.

Bob Shell stays refused until every live check below passes. If one fails, or Bob Shell
can't reliably tell these sessions apart, it stays refused until the maintainer
reassesses. We won't build an approval system of our own to replace its prompt.

## Boundary

![The agent explains a protected command and runs it, the guard lets only the plain form reach the agent's own prompt, and the command acts after the person's yes.](drawings/protected-actions-check-approval-data-flow.svg)

Each arrow is a call the sender waits on. A red edge ending in ✗ approves nothing. Each
code is a form in the threat model below.

## Context

wfctl reserves some decisions for a person, such as signing off on unreviewed commits. In
Claude Code, an `ask` rule makes the prompt appear before each of these commands, outside
auto mode. In Bob Shell, the guard always refuses them, because we believed Bob Shell had
no way to ask. The person has to go to a terminal.

A live test on 2027-01-01 showed that it can ask. We ran Bob Shell 2.2.0 with
`--auto-approve` on and a made-up command in `askCommands`. An agent pressed the keys, so
the test shows how Bob Shell behaves, not that a person approved anything:

1. It asked on all four calls to that command, including by full path and inside `sh -c`.
2. An unrelated command, an unrelated MCP tool, and another subcommand of the same program
   ran with no prompt.
3. The prompt showed the whole command, right below the explanation the agent had printed.
4. The rejected call didn't run.

That test covered only the interactive screen. From its code, Bob Shell 2.2.0 reads
`askCommands` in two kinds of session: the interactive screen, and one that another program
drives through the Agent Client Protocol (ACP), where that program gives the answer. An
unattended run (using `bob -p` or `bob run`) never reads the list. Nobody has run the last
two cases.

Earlier drafts of this record added saved requests, an approval tool, and a shared
approval command. On 2027-01-01, the maintainer chose today's commands instead. They
already do most of what the acceptance criteria ask, and "What #1418 asked for" under
Consequences says where they don't.

## Threat model

### Defends against

An agent that runs one of the four commands without a person agreeing to that run. It might
copy the command from a skill or an issue, retry a refused one in another form, or act on
an approval for something that has since changed. The agent isn't trying to hide what it
runs.

The prompt is the check. The guard's job is to make sure the prompt appears, by refusing
every form the agent's rule wouldn't match.

It doesn't defend against an agent that hides the command on purpose, or pretends to be
the person or another agent. #1537 covers deliberate circumvention.

### Must keep catching

Every form under "Must keep catching" in `prompt-approves-person-commands` stays refused,
for all four commands and in both agents, except item 16. That item refused every plain
command in Bob Shell, and E5, E6, and E13 - E15 replace it.

1. (E1) A wrapped, chained, or redirected command: `bash -c "wfctl arch accept s --head H"`
2. (E2) The branch's own copy of wfctl, which the agent may have edited: `uv run wfctl review sign-off --head H`
3. (E3) A plain command in a Claude Code mode that may not ask: `wfctl review sign-off --head H, in auto mode`
4. (E4) A plain command in Claude Code when its `ask` rule is missing: `wfctl arch approve-imports --head H, with no ask rule`
5. (E5) A plain command in Bob Shell when its entry is missing: `wfctl review sign-off --head H, with no askCommands entry`
6. (E6) A Bob Shell entry in the project's settings alone, where Bob Shell doesn't read it: `askCommands in .bob/settings.json`
7. (E7) A plain command in an agent wfctl doesn't know will ask, with no terminal: `wfctl arch accept s --head H, in Codex`
8. (E13) A plain command in an unattended Bob Shell run, with its entries in place: `wfctl review sign-off --head H, in bob -p`
9. (E14) A plain command in a Bob Shell session another program drives, with its entries in place: `wfctl review sign-off --head H, in bob acp`
10. (E15) A plain command in Bob Shell when a marker is missing or the version hasn't been checked: `wfctl review sign-off --head H, with no BOB_SUPERVISED`
11. (E16) Setup changing the person's own Bob Shell settings with nobody asked: `wfctl install-skills --yes --agent bob`
12. (S1) A commit added after the person saw the command: `wfctl review sign-off --head H, when the branch is at K`
13. (S2) A record or drawing edited after the person saw the command: `wfctl arch accept s --head H, when s.md has changed since H`
14. (S8) An accept that names no version, when an agent runs it: `wfctl arch accept s`
15. (S3) A "yes" in chat: `"yes" in chat while two approvals wait`
16. (S4) The same new delivery opened twice: `wfctl review authorize delivery 2, when delivery 2 is open`

**E13 - E15.** Bob Shell 2.2.0 sets two variables that the agent's commands and the guard's
hook both inherit. `BOB_SESSION` says the session is Bob Shell. `BOB_SUPERVISED=1` says it
was started as the interactive screen, at a terminal. wfctl needs both, and refuses if
either is missing, so an unattended run and a session another program drives are refused
alike. That holds even if a person would have answered in the other program.

We read this in Bob Shell's code. The documentation we checked, which is what ships with it
and two of its public pages, doesn't mention either variable, so a new version could change
them. wfctl accepts only the versions that passed the live checks, and refuses any other.
The variables show how the session was started, not who answered the prompt.

E5, E13, E14, and E15 are each tested at the guard and at the command on its own, so one
can't hide a gap in the other.

**E16.** `settings-edit-asks-first` covers the project's settings files and lets install
create a missing one without asking. The person's own Bob Shell settings apply to every
project, so here both changing and creating the file need a yes at a terminal. `--yes` isn't
that yes. With no terminal, setup leaves the file byte-identical and says what it skipped.

### Accepts

17. (E8) An Enter that wasn't meant as an answer, while the prompt has yes selected: `Enter on a command they meant to reject`
18. (E9) A person who approves without reading: `a yes given by habit`
19. (E10) A form neither the prompt nor the guard reads, such as a script: `sh ./accept.sh`
20. (E11) Another agent started from Claude Code or Bob Shell, which looks like the one that started it: `wfctl arch accept s --head H, in an agent started from Bob Shell`
21. (E12) A version of Claude Code or Bob Shell that stops asking: `wfctl review sign-off --head H, run with no prompt`
22. (S5) The same extra rounds approved twice: `wfctl review authorize rounds 2 --delivery 2 --reason x, run twice`
23. (S6) An explanation that leaves out or misstates what follows: `"this only tidies up the review", before a sign-off`
24. (S7) A command shown again after the person rejected it: `the same sign-off, run again after a No`
25. (R1) A record's `Log` that claims a prompt wfctl never saw: `approved at the permission prompt`

**E8 and E9.** The maintainer accepted the stray Enter in both agents on 2027-01-01, with no
added confirmation. Claude Code selects "Yes" and Bob Shell selects "Approve Once", and
wfctl can't change either one.

**E10.** The maintainer accepted this for Bob Shell on 2027-01-01. Claude Code already has
the same gap. It covers items 1 - 7 under "Accepts" in `prompt-approves-person-commands`.
From its code, Bob Shell doesn't read a script's contents, so with `--auto-approve` on, a
script holding one of these commands would run with no prompt. Nobody has run that case.

**E11.** wfctl tells which agent it's in from variables that agent sets, and every process
it starts inherits them. If both agents' variables are set, wfctl needs both agents'
protections in place.

**E12.** wfctl can check that the entry or rule is there, not that a prompt appeared. The
live checks below show whether it does in the versions we test.

**S5.** The maintainer accepted this on 2027-01-01, because each run needs its own yes.

**S6.** The prompt still shows the exact command, and the command does only what its text
says. Checking the wording would need the saved requests this design drops.

**S7.** Nothing runs after a "No", so wfctl can't tell a rejection from no answer. The
skills tell the agent not to run the command again unless the person asks.

**R1.** This gap exists today, and #1240 covers it.

### Must let through

The guard still lets through every form under "Must let through" in
`prompt-approves-person-commands`, such as a commit message that only names a command. That
list is about the guard. It includes `wfctl arch accept s`, which the command now refuses
when an agent runs it, as S8 says.

26. (L1) A plain command in a Claude Code mode that asks: `wfctl review sign-off --head H`
27. (L2) A plain command in an interactive Bob Shell session with its entries in place, with `--auto-approve` on or off: `wfctl arch accept s --head H`
28. (L3) Several records in one approval: `wfctl arch accept a b c --head H`
29. (L4) A plain command while wfctl's auto-approve is on, since the prompt still waits: `wfctl review authorize delivery 2 --reason x`
30. (L5) A command that only names one of the four: `grep -rn "wfctl review sign-off" wfctl/`
31. (L6) The person's own terminal: `wfctl arch accept s --yes`

## Direct baseline

Change nothing. Claude Code already asks outside auto mode, and a person using Bob Shell
runs these commands in their own terminal.

This costs nothing. However, the prompt Bob Shell already has goes unused, and a person
accepting a record approves its name without knowing which version they get.

## Owns truth

The person decides. The agent shouldn't, since it would be approving its own work.

The coding agent asks the person and runs the command only after a yes. wfctl runs after
the prompt, so it can't tell who answered.

wfctl decides whether the prompt should appear. The agent knows only the rules it has, and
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
- **Use an MCP tool in Bob Shell.** Its prompt shows only the tool's name, and the only
  setting we found that forces the prompt covers every MCP tool.
- **Name a record's version with a fingerprint of its text.** We didn't choose this because
  `--head` already works this way in two of the four commands, and it covers the drawing
  too.
- **Show a custom form, or ask for a second confirmation.** The maintainer ruled both out
  on 2027-01-01.

## Consequences

### What each decision covers

| Decision | What one approval covers | What waits for it |
| --- | --- | --- |
| Review sign-off | The unreviewed commits up to the one `--head` names | The PR. A group with rounds left can still run |
| More rounds, or a new delivery | One addition to the delivery the command names | Reviews past the cap |
| Record acceptance | Each record named, as it is at the commit `--head` names | Steps that build on the record |
| Import approval | The additions at the commit `--head` names | The merge |
| Live scenario verdict | Not covered. It has no command today, and it's handled on its own | That check, which reads "review pending" |
| Turning on auto-approve | Stays as it is, and #849 keeps its narrow fix | Nothing new |

An unattended run stops when its next step is one that waits. Otherwise, it goes on.

### What each agent can do

| | Claude Code 2.1.358 | Bob Shell 2.2.0 |
| --- | --- | --- |
| What makes it ask | An `ask` rule in the project's settings | An `askCommands` entry in the person's own settings |
| Asks before the command runs | Yes outside auto mode. In auto mode, it has run one without asking (#833) | Yes in an interactive session with `--auto-approve` on, in a live test with a made-up command. From its code, not in an unattended run |
| Shows the exact command | Yes | Yes, in the same test |
| Selected by default | "Yes" | "Approve Once" |
| Approve from a phone | It worked for a marked tool in one live test. Nobody has tested it for these commands | Not tested |
| When the prompt can't be relied on | The guard refuses. The person leaves auto mode, or uses their own terminal | The guard refuses. The person uses their own terminal |

Codex stays in #1538, and nothing about it changes here. wfctl already ships Codex rules
for these commands, and the commands still need a terminal there.

### Setup in Bob Shell

From Bob Shell's code, a list in the person's settings replaces its built-in one, which
holds commands such as `git push` and `rm -rf`. The same setting also holds the commands
Bob Shell runs without asking and the ones it refuses. To keep what's in force, setup does
one of three things:

1. If the person has an `askCommands` list, it adds the four entries and leaves the rest
   alone.
2. If they have the setting but no `askCommands`, it writes Bob Shell's built-in ask list
   along with the four entries. It leaves their other lists alone.
3. If they don't have the setting, it writes all of Bob Shell's built-in lists along with
   the four entries.

Setup never adds a command to a list the person already has of what runs without asking, and
never removes one they refuse.

wfctl knows the built-in lists only for the versions we've checked. In any other version,
setup changes nothing and shows the person what to add. After that, a change Bob Shell
makes to its built-in lists doesn't reach a person whose settings hold a copy.

The entries cover every project on the machine. Removing wfctl from one project leaves them
in place and says so, since another project may need them.

### What still needs a live test

Each one needs the maintainer's approval first. In Bob Shell, #1425 runs these with the real
commands, and all of them must pass before wfctl accepts Bob Shell:

1. In an interactive session, each of the four commands shows Bob Shell's own prompt with
   `--auto-approve` on, runs after a person's yes, and doesn't run after a no.
2. Nothing is approved in an unattended run (using `bob -p` and `bob run`).
3. Nothing is approved in a session another program drives (using `bob acp`), even when that
   program answers yes.
4. The guard and the command each refuse when an entry or a marker is missing, or the
   version hasn't been checked. Each one is tested with the other out of the way.
5. Setup keeps the person's existing permission settings, in each of its three cases.
   Afterward, Bob Shell still asks for its built-in commands and the person's own, and runs
   everything else as before, with `--auto-approve` on and off.
6. The explanation is still visible above the prompt in a narrow terminal.

In Claude Code, #1534 tests auto mode, including from a phone. Rejecting from a phone also
still needs a test.

### What #1418 asked for

| Criterion | Result |
| --- | --- |
| 1. An approval works once and covers one exact action | Met, because every run asks again and the command names the action. wfctl doesn't count approvals itself |
| 2. An ambiguous reply approves nothing, and wfctl asks again | Partly met. A chat reply never approves. Asking again is up to the agent, and keeping each question open depends on #1239 |
| 3. A stale or replayed approval is refused | Met, with one exception the maintainer accepted: extra rounds can be approved twice |
| 4. The request shows the action and its effect in plain language, and addresses habit | Partly met. The prompt shows the exact command, and the agent explains the effect, which wfctl doesn't check. Approval by habit is an accepted limitation |
| 5. A pending decision survives a restart and a compacted conversation, and answering one leaves the others open | Not met here. It depends on #1239, which doesn't mention a compacted conversation yet |
| 6. An unattended run holds dependent work, and the design says what can continue | Met for one open question, which `wfctl ask` holds today. Several at once depend on #1239 |
| 7. A person can answer from another device where the agent supports it, and the design names what needs a test | Partly met. The tests are named above. Claude Code's auto mode depends on #1534 |
| 8. A table shows what each agent can do, and what wfctl does without a reliable prompt | Met above |
| 9. A recommendation is stored and shown separately, and never counts as an approval | Partly met. It never counts as one, and the agent shows it in the conversation. Nothing stores it as a recommendation, except in the live scenario runner |
| 10. The design covers each decision, or says why one stays as it is | Met above. Live scenario verdicts need their own change |
| 11. The design compares a simpler alternative and divides the work | Met by the baseline above and the division below |

### Dividing the work

Nothing here files an issue. #1425 builds the first two parts after the maintainer accepts
this record:

1. `--head` for `wfctl arch accept`, and the skills' explanation step. This helps Claude
   Code right away.
2. Bob Shell: the guard, the four commands, setup, and the live checks. wfctl starts
   accepting Bob Shell only after the checks pass.

Live scenario verdicts, which are in #1425's scope today, become a separate change.

The guard's tests that read the lists in `prompt-approves-person-commands` move to this
record's lists, along with the ones it carries over. `THREAT_MODEL.md` changes when #1425
adds Bob Shell.

## Log

- 2026-12-31  proposed    — #1418 level 2. A person approves each protected command at the coding agent's own prompt. Rewritten on 2027-01-01 around today's commands, and Bob Shell joins Claude Code
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:42f0160f19f1
- 2027-01-01  amended     — #1418 security review. Bob Shell approvals need an interactive session and stay refused until the live checks pass. Setup asks at a terminal and never loosens the person's lists, and an agent's accept without `--head` is refused
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:3a133d2a1569
