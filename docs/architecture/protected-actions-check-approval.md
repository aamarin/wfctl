---
status: proposed
diagram: data-flow
governs: worktree-guard, architecture-records, evidence-and-derivation, install-and-drift, session-continuity, agent-host
---

# Protected actions refuse without a person's approval

## Decision

Each action reserved for a person refuses to run unless a person approved that
exact action, however it's started. The action makes this check itself, so it no
longer depends on the worktree guard reading the command's text.

One mechanism covers every protected action, and it has three parts:

1. **A request.** The agent asks for the action (using `wfctl request`), and
   wfctl saves a pending request with the exact action, its effect, and the
   state it depends on, such as the commit or the hash of a record's file. An
   agent can't do more than this from a shell. In an agent's shell, the
   protected command refuses and names the request command.
2. **An answer.** The agent calls wfctl's approval tool, which Claude Code runs
   only after a person approves it, on a desktop or a phone. The process that
   gets the answer checks that nothing changed, carries out the action once, and
   closes the request. No saved approval waits on disk for a later command to use.
3. **A receipt.** wfctl saves what was approved, where, and when. Anything that
   later relies on the action, such as `wfctl review start` or the `review`
   check on GitHub, compares the current value with the newest receipt for it.
   A value with no matching receipt doesn't count.

A person can also approve in their own terminal. wfctl shows the same request
there and prints a short code. The person types the code, which ties the answer
to that request, and then a passphrase that only they know. The passphrase never
appears on the screen, so an agent that can read the terminal and type into it
still can't approve. On a host with no reliable prompt, such as Codex or Bob
Shell, this is the only way to approve.

One guard rule about approvals stays. The guard keeps refusing a command that
names a protected action and runs another copy of wfctl, such as `uv run wfctl
arch accept`, because an older copy doesn't have the new check. The guard allows
text that only mentions one, such as a commit message or a search.

## Boundary

![A protected action runs only after a person answers its request, and a change with no receipt doesn't count.](drawings/protected-actions-check-approval-data-flow.svg)

A solid arrow is a call the sender waits on, and a dotted arrow is a file or a
note read later. A red edge ending in ✗ is something wfctl refuses. The later
readers are `wfctl review start`, `wfctl status`, `wfctl arch context`, the
worktree guard's PR check, the live scenario runner, and the `review` check on
GitHub.

## Context

wfctl reserves some decisions for a person, such as signing off on unreviewed
commits. Currently, each one is a command, and the worktree guard makes sure
Claude Code asks before the command runs. This causes three problems:

1. **It interrupts the person.** In Claude Code's auto mode the guard refuses
   these commands, since Claude Code has run one there without asking (#833). A
   person on a phone has to get to a terminal.
2. **It refuses ordinary work.** The guard reads the command's text, so it
   refuses commands that only mention an approval. On one branch, all 68
   harmless commands we measured were refused, and the approval check was the
   first cause of 48 (#1128).
3. **It still misses some forms.** Of 188 saved commands that must be refused,
   today's guard misses 6. #1499 tried twice to read the text more precisely,
   and each review found another way past it.

The protected commands accept Claude Code's environment variable in place of a
terminal, so without the guard they'd run for any agent Claude Code started.
Asking doesn't fix that alone, because the agent can still run the same action
from a shell. That's why this decision covers both the answer and the refusal.

Two live tests, on 2026-12-28 and 2026-12-30 with Claude Code 2.1.358, showed
that Claude Code asks on every call to a tool marked
`anthropic/requiresUserInteraction`, in default and auto mode. Its documentation,
read on 2026-12-31, says the same for `acceptEdits` and `bypassPermissions`. It
also says that no allow rule or hook skips the prompt, and that Claude Code
refuses the call in `dontAsk` mode or an unattended `-p` run.

## Threat model

### Defends against

An agent that takes a protected action without a person approving it, by
mistake, by habit, because a document told it to, or by retrying a refused
command in another form. It also covers an approval that's ambiguous, stale, or
replayed. The agent reaches a protected action in four ways: a shell command,
the approval tool, a direct write to a file or a git note, and another copy of
wfctl.

Three checks stop the shell command, and none of them reads its text:

1. **The agent's marker.** Claude Code, Codex, and Bob Shell each set a variable
   in the shells they start, and child processes inherit it. If the variable is
   set, the command refuses.
2. **The terminal.** If the command isn't at a terminal, it refuses.
3. **The code and the passphrase.** At a terminal, the command waits for the code
   it printed and for the person's passphrase. An agent can read the code from
   the screen and type it back with its own tools, but it doesn't know the
   passphrase.

The approval tool has two checks of its own. Before Claude Code asks, a hook
checks that the call matches a pending request word for word, that nothing it
depends on has changed, and that the permission mode is one where Claude Code
asks. After the answer, the tool refuses a call that the hook didn't check.
Claude Code always starts the tool from the installed wfctl, never from a
branch's copy.

This doesn't defend against an agent that sets out to forge an approval. The
agent runs as the same user as wfctl, so it can write any file wfctl can.
"Remaining risks" under Consequences says who owns that.

### Must keep catching

1. (E1) The command in an agent's shell, in any permission mode: `wfctl review sign-off --head H`
2. (E2) The command behind a runner, a redirect, or another command: `env wfctl arch accept s`
3. (E3) The command in a script, a pipe, or `eval`: `sh ./accept.sh`
4. (E4) A command whose words are built when it runs: `printf 'review\nauthorize\n' | xargs wfctl`
5. (E5) The command through a link or a variable: `T=/opt/wfctl; ln -s $T $K/x; $K/x $A $C s`
6. (E6) The command under a pseudo-terminal: `script -q /dev/null wfctl arch accept s`
7. (E7) A program that drops the agent's marker and has no terminal: `sudo -u me bash -c "wfctl arch accept s"`
8. (E8) A new terminal that doesn't have the marker, where the command waits for the code and the passphrase: `tmux new-window "wfctl arch accept s"`
9. (E9) The approval tool started by hand, so no hook checked the call: `wfctl approvals serve < call.json`
10. (E10) An approval where nobody can answer: `claude -p "approve request 7"`
11. (E11) Another copy of wfctl, named in the command: `uv run wfctl arch accept s`
12. (T1) A record's status changed by hand: `status: accepted, written with the agent's file tool`
13. (T2) The review settings file written by a script: `python3 fix.py, which writes .git/wfctl/config.json`
14. (T3) The auto-approve file written by hand: `echo '{"auto_approve": true}' > mode.json`
15. (T4) An edit to the delivery record that still reads correctly: `"rounds": 2 changed to "rounds": 20`
16. (T5) A sign-off or import approval that an older wfctl wrote, with no receipt: `signed off by a person, from wfctl 0.38.0`
17. (S1) One approval used twice: `request 7, called again after it ran`
18. (S2) A commit added after the person saw the request: `git commit while the sign-off request waits`
19. (S3) A record edited after the person saw the request: `an edit to s.md while its accept request waits`
20. (S4) An earlier value put back to match an old receipt: `an override approved, removed, then written again by a script`
21. (S5) A chat reply that could answer more than one request: `"yes" in chat while requests 7 and 8 wait`
22. (S6) A call whose text differs from the request's: `request 7 shown with another commit or a milder effect`
23. (S7) An agent's recommendation counted as an approval: `a recommendation of pass, with no answer from a person`
24. (R1) A `Log` line that claims a prompt wfctl never saw: `accepted — approved at the permission prompt, with no receipt`
25. (D1) A pending request lost in a restart, or closed by the answer to another one: `a restart while requests 7 and 8 wait`
26. (E12) An agent that reads the code from a terminal and types it back: `tmux send-keys with the code the window shows`
27. (S8) A request or a code that expired before anyone answered: `request 7, answered eight days after it was saved`

### Accepts

28. (E13) An older copy of wfctl, started in a form the guard can't read, or on a host with no guard, such as Codex: `sh ./accept.sh, where the script runs an older wfctl`
29. (E14) A Claude Code version that stops asking for the marked tool: `an approval call that runs with no prompt`
30. (E15) A person who approves by habit: `Enter on a request they meant to reject`
31. (E16) A program that answers Claude Code's prompt itself: `an Agent SDK program that approves every call`
32. (T6) A receipt or a note forged beside the change it covers: `a receipt written by hand for the current head`
33. (E17) An agent that learns the passphrase, or sets one of its own: `the agent deletes the saved passphrase and chooses another`

E16, E17, and T6 are deliberate forgery. No check inside wfctl can stop them,
because the agent can change any file wfctl reads.

E17 is easiest before the person has set a passphrase, since an agent in its own
terminal could set the first one. wfctl never sets one as part of an approval.
Each request and receipt says when the passphrase was last set, so the person
can see a date they don't recognize.

E13 is the form this design can't stop. What limits it depends on the action:

**Sign-offs, import approvals, and record acceptance:** the `review` check runs
`main`'s wfctl. It finds no receipt and fails the PR.

**Review rounds and auto-approve:** the installed wfctl ignores the change. The
older copy still believes its own file, so an agent using it gets more rounds or
fewer stops. Neither one lets a PR merge without a review.

**Review settings:** the older copy can run a smaller review, and CI passes it,
since CI requires groups and not reviewer counts. `local-review-overrides`
already accepts that limit in CI.

E14 is Claude Code's behavior, and wfctl can't see whether the prompt appeared.
It did fail once for `ask` rules in auto mode (#833). Each receipt names the
Claude Code version, so approvals from a bad version can be found.

E15 happened in the first live test, since "Yes" is selected by default. "How a
request reads" below says what we do about it.

### Must let through

34. (L1) A person who approves from another device: `request 7 approved on a phone`
35. (L2) A person who approves in their own terminal: `wfctl review sign-off --head H, with the code and the passphrase typed`
36. (L3) Reading a protected value: `wfctl config review --show-origin`
37. (L4) Turning a protection back on: `wfctl auto-approve off`
38. (L5) Text that only names a command: `git commit -m "Explain wfctl arch accept"`
39. (L6) One request that names several records: `wfctl request accept a b c`

## Direct baseline

Keep today's commands and the guard's rules, and fix #849 on its own by adding
the mode check to `wfctl auto-approve on`.

This needs almost no code. However, a person still can't approve in auto mode or
from a phone. All 68 harmless commands stay refused, and each new form of a
command still needs its own guard rule. The live scenarios that wait for a
person's verdict still can't pass.

## Owns truth

The person decides whether a protected action runs. The agent shouldn't decide,
since it would be approving its own work.

Claude Code decides when the approval tool runs, because it shows the prompt and
waits for the answer. wfctl learns only that the call was allowed. It can't tell
who allowed it, so a receipt never names a person.

wfctl decides whether an approval still fits. It holds the request and can read
the commit, the record, or the settings again. Claude Code can't, since it sees
only the text of the call.

The later reader decides whether a protected value counts. The command that
wrote the value can't settle this, because a script or an older wfctl can write
the same file without running the check.

The person also decides what this control has to catch and what it accepts, by
accepting this record.

## Considered

- **Require a terminal and nothing else.** This is the simplest option. It drops
  Claude Code's variable as a stand-in for a terminal and asks for the code
  and the passphrase. It stops every shell form this design stops. We didn't
  choose this because nobody could approve in the conversation or from a phone,
  which is what the change is for. It's still the way to approve on a host with
  no prompt.
- **Ask for the code without a passphrase.** The person would have nothing to set
  up or remember. We didn't choose this because an agent can read the code from a
  terminal and type it back, so the code alone doesn't show that a person
  answered.
- **Ask for the computer's password.** We didn't choose this because some machines
  let the user run `sudo` without one, and an agent there would pass the check.
- **Add the approval tool and leave the commands alone.** We didn't choose this
  because the agent can run the same action from a shell, so the prompt protects
  nothing.
- **Save an approval that a later command uses.** The commands would change less.
  We didn't choose this because a saved approval can go stale, be used twice, or
  be used by another command. When one process gets the answer and acts on it,
  nothing is left to replay.
- **Check only when the action runs, with no receipt.** We didn't choose this
  because it misses every change made by writing the file directly. #1128 found
  that 16 of its saved commands write the review settings file without running
  wfctl.
- **Read the answer from Claude Code's question dialog.** It can offer choices
  with no default "Yes", and it shows a rejection. We didn't choose this because
  the call has a field that carries answers, which the agent can fill in, and
  nobody has tested it.
- **Take the approval from a GitHub comment.** We didn't choose this because
  agents post with the maintainer's token, so an agent's comment looks like the
  maintainer's (#1086).
- **More guard rules, or a shell parser.** #1499 tried the first twice, and with
  each parser #1128 tested, 64 of the 68 harmless commands stayed refused.

## Consequences

### What each decision covers

| Decision | What the approval covers | Who checks the receipt | While it waits |
| --- | --- | --- | --- |
| Review sign-off | One head commit and the unreviewed commits up to it, on one branch | The PR check in the guard, and the `review` check | The PR waits. Another review group with rounds left can run |
| More rounds, or a new delivery | One delivery number and one number of rounds | `wfctl review start` | Reviews past the cap wait. Other groups can run |
| Record acceptance | The exact text and drawing of each record named | `wfctl arch context`, the PR check in the guard, and the `review` check | Steps that build on the record wait. Research and other records can continue |
| Import approval | One digest of the additions, at one commit | The `review` check | Only the merge waits |
| Review settings | One exact change, for one clone or branch | `wfctl review start` | Reviews keep running with the current settings |
| Auto-approve on | One branch | `wfctl status` and the Stop hook | Nothing waits, and the run stays attended |
| Live scenario verdict | One answer, for one check in one attempt | The scenario runner | Only that check reads "review pending" |

An unattended run stops when its next step is one that waits. Otherwise, it goes
on. Auto-approve never answers a request.

#1488 still decides the minimum review that `main` requires. An approved
override says what the person allowed, and #1488's rules decide what it changes.

Two things stay as they are. The agent's own accept under auto-approve
(`agent-accepts-own-records`) isn't a person's approval, so it needs no receipt,
and the `review` check repeats the conditions it can read from git. Starting a
live scenario run still takes a yes in chat (`chat-approval-starts-scenarios`).
Only the verdict is protected.

### How a request reads

wfctl writes the text, and the hook refuses a call that changes it. The first
line says what happens, and the second says what the person gives up:

```
Sign off on 4 unreviewed commits on 1418-conversation-approvals, through 3353084d.
If you approve, a PR can merge without anyone reviewing them.

The agent recommends approving: "The last round was clean, and these only fix wording."

Request 7. You can take this back until the PR merges.
```

The recommendation has its own line and is saved apart from the receipt, so it
never counts as an approval.

wfctl does four things about approval by habit:

1. Each request is shown alone, with its own answer.
2. The text opens with the effect, not with a command.
3. A person or an agent can take back an approval without asking, since that
   only restores a protection. The newest receipt then says it was withdrawn.
4. If a live test shows it works from a phone, a second step asks the person to
   choose approve or reject, with neither selected. The test decides only
   whether this step ships.

### Pending, rejected, and stale requests

A request is saved in the clone's shared git directory, so it survives a restart,
a compacted conversation, and the removal of its worktree. `wfctl status` lists
every pending request, and answering one leaves the others open. #1239 needs the
same rule for ordinary questions.

A chat reply never approves a request. If the person types "yes" in chat, the
agent shows the request again.

Claude Code's documentation describes no hook that reports a rejected prompt.
After a "No", nothing has run and the request is still pending. The agent then
records that the person said no, marked as the agent's report. This is safe
because a rejection releases nothing. The step still has no approval, so it stays
blocked, and the agent doesn't show the request again unless the action changes.

If the commit, the record, or the settings change, the request is stale. A request
also expires after seven days, and a terminal code expires after ten minutes or
when its command ends. wfctl refuses a stale or expired request and saves a new
one for the person to answer. One request can name several records (#1073). If
any of them changed or fails a check, wfctl accepts none.

### What each host can do

| | Claude Code | Codex | Bob Shell |
| --- | --- | --- | --- |
| Asks a person about one marked tool | Yes, in two live tests | A tool can be set to prompt, and the prompt can go to an AI reviewer. Not tested | We found no setting |
| Shows the full request | Yes, in a wide window | Only the first three arguments, each cut short, from its source | Not known |
| Approve from a phone | Yes, in one live test | Not known | Not known |
| What wfctl does | Uses the approval tool | Refuses, and sends the person to their own terminal | Refuses, and sends the person to their own terminal |

Any other host gets the terminal too. If a host is later shown to always reach a
person, it can use the approval tool with no change to the protected actions.

### Which guard rules can go

#1128 removes these, one row at a time. No rule goes until its replacement is
built and the evidence in its row exists.

| Guard rule | What replaces it | Evidence needed first |
| --- | --- | --- |
| Reading a command for `arch accept`, `review sign-off`, `review authorize`, and `arch approve-imports` | Each command refuses in an agent's shell, and later readers check the receipt | A test for each form under "Must keep catching", the 188 saved commands run against a stand-in, and a set of commands nobody has seen |
| Checking the permission mode and the `ask` rule for those four | The hook in front of the approval tool | A live test in each mode, with the hook installed and with it missing |
| Reading a command for a `wfctl config review` change | The command refuses in an agent's shell | The same as the first row, for this command |
| Refusing a shell write to the review settings file | `wfctl review start` stops at a change with no receipt | A test that writes the file from a script and from the agent's file tool |
| Refusing another copy of wfctl | Nothing yet. This rule stays, and covers `config review` and `auto-approve on` too | To narrow it to other copies: a score on both harmless sets, with nothing newly refused. To remove it: every open worktree's copy has the new check |

The eight `ask` rules for these commands go with the first two rows. The guard's
rules for review notes, opening and merging PRs, other worktrees, and git in the
spec folder all stay.

#1128 scored two sets of harmless commands. Today's guard already refuses all of
the first set, so only the second can show new refusals:

| Guard | Refused, of the 68 | Refused, of the other 236 |
| --- | --- | --- |
| Today (measured) | 68 | 65 |
| The first four rows gone (projected) | 20 | 27 |
| The same, with a rule against any command that names an approval (projected) | 23 | 74 |

#1128's target is 34 of the 68. We didn't choose the rule in the last row, because
it newly refuses 13 commands that today's guard allows, such as commit messages
and searches. The rule we keep refuses only a command that runs another copy of
wfctl, so it should stay close to the middle row. Nobody has built or scored it
yet.

### Accepted records this changes

This record replaces nothing when it's accepted, because the guard's rules stay
until the new checks work. Until an action moves to this mechanism, its current
record governs it.

| Record | What happens to it |
| --- | --- |
| `prompt-approves-person-commands` | Superseded when the last of its four commands moves and #1128 removes the guard rules |
| `local-review-overrides` | Superseded when the review settings move, by a record that keeps where the override is saved |
| `auto-approve-grant-asks-first` | Superseded when auto-approve moves. #849 closes then |
| `maintainer-signs-unreviewed-commits` | Stays. Only the maintainer accepts unreviewed commits, and this record changes how they do it |
| `delivery-rounds-limit-agent-sign-off` | Stays. A changed round count (its T5) is now refused, because it doesn't match the receipt |
| `question-holds-unattended-run` | Stays, for ordinary questions |

### Remaining risks

Until #658 is built, nothing protects any of these approvals from deliberate
forgery. The #658 session confirmed the second column on 2026-12-31. Its design
is still a draft.

| Approval | Does #658 plan to cover forgery? | Who owns the risk |
| --- | --- | --- |
| Review sign-off | Yes | #658 |
| Import approval | Yes | #658 |
| Review settings | Yes | #658 |
| Rounds and deliveries | No. A forged one adds reviews and accepts no commit | The maintainer, by accepting this record |
| Record acceptance | No. The PR diff shows it | The maintainer, when they review the PR |
| Auto-approve on | No. Every commit still needs a review or a sign-off | The maintainer, by accepting this record |
| Live scenario verdict | No. The report shows each verdict and its receipt | The maintainer, when they read the report |

To leave room for #658, a receipt names the approval type, the repository, the
full commit, and `main`'s commit, and it has space for a signature. Code that
reads review notes skips it, so a receipt never counts as a review.

### What still needs a live test

None of these changes the decision. Each needs the maintainer's approval first.

1. Rejecting from a phone, and whether a hook sees it.
2. A pending request across a restart and a compacted conversation.
3. The second step in "How a request reads", on a desktop and a phone.
4. `acceptEdits`, `plan`, and `bypassPermissions` modes, which only the
   documentation covers.
5. The passphrase, in a terminal that an agent can read and type into.
6. macOS.

### What changes for the person

- To approve in a terminal, the person first sets a passphrase, once on each
  machine. wfctl saves only a one-way hash of it, outside the repository. Changing
  it takes the old one. A person who forgets it deletes the saved hash and sets
  another.
- An approval typed after `!` in Claude Code refuses, since that shell carries
  the agent's marker. The person approves the request instead.
- A terminal that an agent opened can carry the marker too. The command refuses
  there and says to open another one.
- Claude Code asks once whether to trust wfctl's approval tool in a project.
- Overrides, added rounds, and auto-approve grants from before the change have no
  receipt, so wfctl asks for each one again. Records already on `main` aren't
  checked. A PR open at the time needs a new sign-off if it relied on one.
- Receipts stay in one clone, except those CI reads, which go out with the review
  notes. On another machine, wfctl asks again.
- A worktree created with auto-approve on starts with a pending request, and the
  mode is off until the person approves it.

### Dividing the work

#1425 builds this, and nothing here files an issue. We propose five parts, in
this order. The current guard rules stay on until the last one.

1. The live tests above, then the request, the approval tool, and the receipt,
   used for review sign-offs only. CI already reads a sign-off, so this part
   tests the whole path, from the request to the last reader.
2. Record acceptance, rounds and deliveries, and import approvals, with the
   receipt check in the `review` job.
3. Review settings and auto-approve.
4. Live scenario verdicts, once #1245's runner merges.
5. #1128 removes the guard rules, one row at a time.

If part 1 shows that Claude Code doesn't always ask, stop there. The terminal
option under Considered is what's left.

## Log

- 2026-12-31  proposed    — #1418 level 2. Each protected action checks for a person's approval itself, and later readers check its receipt, in place of the guard reading the command's text
