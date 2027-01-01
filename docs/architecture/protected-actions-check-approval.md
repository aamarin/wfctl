---
status: accepted
diagram: data-flow
governs: worktree-guard, architecture-records, install-and-drift, evidence-and-derivation, agent-host
supersedes: prompt-approves-person-commands
---

# A person approves protected commands at the agent's own prompt

## Decision

The agent runs today's approval commands, and the person approves each run at the
coding agent's own prompt. This already works in Claude Code. It now works in Bob Shell
too, and the design adds no new command, tool, or form.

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

1. **Bob Shell can ask.** The worktree guard and the four commands accept Bob Shell when
   the person's own settings list all four in `askCommands`, the commands Bob Shell always
   asks about. Without them, both refuse, as they do today.
2. **Accepting a record names its version.** When an agent runs it, `wfctl arch accept`
   requires `--head <sha>`, as a sign-off and an import approval already do. It refuses if
   the branch is at another commit, or if the record or its drawing has uncommitted
   changes.
3. **Setup covers Bob Shell.** `install-skills --agent bob` adds the four entries after the
   person says yes, and keeps the permission settings already in force.
4. **The skills put the explanation first**, as step 1 describes.

The guard's matching doesn't change. It lets through only the plain commands it lets
through today, and refuses every other form it refuses today, in both agents.

In Claude Code's auto mode, the guard still refuses these commands, so the person leaves
auto mode to approve one. Approving there, including from a phone, remains a goal. #1534
tests whether Claude Code's `ask` rules now work in auto mode. The maintainer decides what
to change from that result, and nothing else is built for it first.

If a prompt can't be relied on, the person runs the same command in their own terminal.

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

It doesn't defend against an agent that hides the command on purpose or pretends to be
another agent. #1537 covers deliberate circumvention.

### Must keep catching

Every form under "Must keep catching" in `prompt-approves-person-commands` stays refused,
for all four commands and in both agents, except item 16. That item refused every plain
command in Bob Shell, and E5 and E6 replace it.

1. (E1) A wrapped, chained, or redirected command: `bash -c "wfctl arch accept s --head H"`
2. (E2) The branch's own copy of wfctl, which the agent may have edited: `uv run wfctl review sign-off --head H`
3. (E3) A plain command in a Claude Code mode that may not ask: `wfctl review sign-off --head H, in auto mode`
4. (E4) A plain command in Claude Code when its `ask` rule is missing: `wfctl arch approve-imports --head H, with no ask rule`
5. (E5) A plain command in Bob Shell when its entry is missing: `wfctl review sign-off --head H, with no askCommands entry`
6. (E6) A Bob Shell entry in the project's settings alone, where Bob Shell doesn't read it: `askCommands in .bob/settings.json`
7. (E7) A plain command in an agent wfctl doesn't know will ask, with no terminal: `wfctl arch accept s --head H, in Codex`
8. (S1) A commit added after the person saw the command: `wfctl review sign-off --head H, when the branch is at K`
9. (S2) A record or drawing edited after the person saw the command: `wfctl arch accept s --head H, when s.md has changed since H`
10. (S3) A "yes" in chat: `"yes" in chat while two approvals wait`
11. (S4) The same new delivery opened twice: `wfctl review authorize delivery 2, when delivery 2 is open`

### Accepts

12. (E8) An Enter that wasn't meant as an answer, while the prompt has yes selected: `Enter on a command they meant to reject`
13. (E9) A person who approves without reading: `a yes given by habit`
14. (E10) A form neither the prompt nor the guard reads, such as a script: `sh ./accept.sh`
15. (E11) Another agent started from Claude Code or Bob Shell, which looks like the one that started it: `wfctl arch accept s --head H, in an agent started from Bob Shell`
16. (E12) A version of Claude Code or Bob Shell that stops asking: `wfctl review sign-off --head H, run with no prompt`
17. (S5) The same extra rounds approved twice: `wfctl review authorize rounds 2 --delivery 2 --reason x, run twice`
18. (S6) An explanation that leaves out or misstates what follows: `"this only tidies up the review", before a sign-off`
19. (S7) A command shown again after the person rejected it: `the same sign-off, run again after a No`
20. (R1) A record's `Log` that claims a prompt wfctl never saw: `approved at the permission prompt`

**E8 and E9.** The maintainer accepted the stray Enter in both agents on 2027-01-01, with no
added confirmation. Claude Code selects "Yes" and Bob Shell selects "Approve Once", and
wfctl can't change either one.

**E10.** The maintainer accepted this for Bob Shell on 2027-01-01. Claude Code already has
the same gap. It covers items 1 - 7 under "Accepts" in `prompt-approves-person-commands`.
From its code, Bob Shell doesn't read a script's contents, so with `--auto-approve` on, a
script holding one of these commands would run with no prompt. Nobody has run that case.

**E11.** wfctl tells which agent it's in from a variable that agent sets, and every process
it starts inherits the variable. If both agents' variables are set, wfctl needs both
agents' protections in place.

**E12.** wfctl can check that the entry or rule is there, not that a prompt appeared. The
live checks below show whether it does in the versions we test.

**S5.** The maintainer accepted this on 2027-01-01, because each run needs its own yes.

**S6.** The prompt still shows the exact command, and the command does only what its text
says. Checking the wording would need the saved requests this design drops.

**S7.** Nothing runs after a "No", so wfctl can't tell a rejection from no answer. The
skills tell the agent not to run the command again unless the person asks.

**R1.** This gap exists today, and #1240 covers it.

### Must let through

Every form under "Must let through" in `prompt-approves-person-commands` still runs, such
as a commit message that only names a command.

21. (L1) A plain command in a Claude Code mode that asks: `wfctl review sign-off --head H`
22. (L2) A plain command in Bob Shell with its entries in place, with `--auto-approve` on or off: `wfctl arch accept s --head H`
23. (L3) Several records in one approval: `wfctl arch accept a b c --head H`
24. (L4) A plain command while wfctl's auto-approve is on, since the prompt still waits: `wfctl review authorize delivery 2 --reason x`
25. (L5) A command that only names one of the four: `grep -rn "wfctl review sign-off" wfctl/`
26. (L6) The person's own terminal: `wfctl arch accept s --yes`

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
| Asks before the command runs | Yes outside auto mode. In auto mode, it has run one without asking (#833) | Yes, with `--auto-approve` on, in a live test with a made-up command |
| Shows the exact command | Yes | Yes, in the same test |
| Selected by default | "Yes" | "Approve Once" |
| Approve from a phone | It worked for a marked tool in one live test. Nobody has tested it for these commands | Not tested |
| When the prompt can't be relied on | The guard refuses. The person leaves auto mode, or uses their own terminal | The guard refuses. The person uses their own terminal |

Codex stays in #1538, and nothing about it changes here. wfctl already ships Codex rules
for these commands, and the commands still need a terminal there.

### Setup in Bob Shell

From Bob Shell's code, a list in the person's settings replaces its built-in one, which
holds commands such as `git push` and `rm -rf`. To keep what's in force, setup does one of
two things:

1. If the person has a list, it adds the four entries and leaves the rest alone.
2. If they don't, it writes Bob Shell's built-in lists along with the entries. That
   includes the commands Bob Shell runs without asking, since the same setting holds them.

wfctl knows the built-in lists only for the versions we've checked. In any other version,
setup changes nothing and shows the person what to add. After that, a change Bob Shell
makes to its built-in lists doesn't reach a person whose settings hold a copy.

The entries cover every project on the machine. Removing wfctl from one project leaves them
in place and says so, since another project may need them.

### What still needs a live test

Each one needs the maintainer's approval first. In Bob Shell, #1425 runs these with the real
commands and a person answering, and all of them must pass before anyone relies on it:

1. Each of the four commands asks with `--auto-approve` on, runs after a yes, and doesn't
   run after a no.
2. The commands refuse when an entry is missing.
3. After setup, Bob Shell still asks for its built-in commands and the person's own, and
   runs everything else as before, with `--auto-approve` on and off.
4. Nothing is approved in a run with nobody there (using `bob -p`).
5. The explanation is still visible above the prompt in a narrow terminal.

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
2. Bob Shell: the guard, the four commands, setup, and the live checks.

Live scenario verdicts, which are in #1425's scope today, become a separate change.

The guard's tests that read the lists in `prompt-approves-person-commands` move to this
record's lists, along with the ones it carries over. `THREAT_MODEL.md` changes when #1425
adds Bob Shell.

## Log

- 2026-12-31  proposed    — #1418 level 2. A person approves each protected command at the coding agent's own prompt. Rewritten on 2027-01-01 around today's commands, and Bob Shell joins Claude Code
- 2027-01-01  accepted    — approved at the permission prompt · drawing drawings/protected-actions-check-approval-data-flow.svg sha256:42f0160f19f1
