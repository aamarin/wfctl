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
2. **An answer.** The agent calls wfctl's approval tool with the request's number
   and nothing else. The tool shows the request in the agent host, as a form with
   two choices, approve and reject, and neither one selected. The host passes the
   person's choice back to the tool. The tool checks that nothing changed, carries
   out the action once, and closes the request. No saved approval waits on disk
   for a later command to use.
3. **A receipt.** wfctl saves what was approved, where, and when. Anything that
   later relies on the action, such as `wfctl review start` or the `review`
   check on GitHub, compares the current value with its newest receipt. A value
   that doesn't match it doesn't count.

The form is part of the Model Context Protocol (MCP), which Claude Code, Codex,
and Bob Shell all support, so no single host is required. wfctl uses the form on a
host only after a live test shows that it reaches a person there. On any other
host, the request waits, and the person answers it from a tested host or in their
own terminal.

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
`anthropic/requiresUserInteraction`, in default and auto mode. In one of them, the
person approved from a phone. They also showed a problem. "Yes" is selected by
default in that prompt, and the tester once pressed Enter on a request they meant
to reject. That's why the approval is a choice in wfctl's own form, and a yes at
the host's prompt isn't enough.

## Threat model

### Defends against

An agent that takes a protected action without a person approving it, by
mistake, by habit, because a document told it to, or by retrying a refused
command in another form. It also covers an approval that's accidental, ambiguous,
stale, or replayed. The agent reaches a protected action in four ways: a shell
command, the approval tool, a direct write to a file or a git note, and another
copy of wfctl.

Three checks stop the shell command, and none of them reads its text:

1. **The agent's marker.** Claude Code, Codex, and Bob Shell each set a variable
   in the shells they start, and child processes inherit it. If the variable is
   set, the command refuses.
2. **The terminal.** If the command isn't at a terminal, it refuses.
3. **The typed answer.** At a terminal, the command shows the request and waits for
   the person to type their choice and the request's number, such as `approve 7`.
   Enter alone does nothing.

The approval tool has three checks of its own:

1. **Before it asks,** the tool writes the text again from the saved action. It
   refuses if anything the request depends on has changed, or if the person
   already rejected the request. The agent sends only a number, so it can't change
   what the person reads.
2. **For the answer,** the tool counts only a form that came back with approve
   chosen. A form that's closed, times out, or can't be shown approves nothing.
3. **Once,** the tool marks the request as used before it acts, so a crash or a
   second call can't run the action again.

The tool runs only from the installed wfctl. Installing adds it to the person's
own host settings, outside any repository, with the full path to that copy. It
refuses to start from a copy inside a repository.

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
8. (E8) A new terminal that doesn't have the marker, where the command waits for a typed answer: `tmux new-window "wfctl arch accept s"`
9. (E9) The approval tool started by hand, with no host to show the form: `wfctl approvals serve < call.json`
10. (E10) An approval where nobody can answer: `claude -p "approve request 7"`
11. (E11) Another copy of wfctl, named in the command: `uv run wfctl arch accept s`
12. (E19) A branch that defines the approval tool as its own copy: `uv run wfctl approvals serve, in the project's .mcp.json`
13. (E21) An agent that removes a review setting or an accepted record's approval: `wfctl config review --unset`
14. (E25) Enter pressed while a request shows, with nothing chosen: `Enter, then Enter again, while request 7 shows`
15. (T1) A record's status changed by hand to look like a person's accept: `status: accepted, written with the agent's file tool`
16. (T2) The review settings file written or deleted by a script: `python3 fix.py, which writes .git/wfctl/config.json`
17. (T3) The auto-approve file written by hand, then read by any command that depends on the mode: `echo '{"auto_approve": true}' > mode.json; wfctl arch agent-accept s`
18. (T4) An edit to the delivery record that still reads correctly: `"rounds": 2 changed to "rounds": 20`
19. (T7) An edit to the saved sign-off, which would give each group new rounds: `a sign-off file written by a script at the round cap`
20. (T9) An accepted record on `main` retired by hand: `status: accepted changed to retired, with no receipt`
21. (T10) An accepted record on `main` deleted or renamed: `git rm docs/architecture/s.md`
22. (T5) A sign-off or import approval that an older wfctl wrote, with no receipt: `signed off by a person, from wfctl 0.38.0`
23. (S1) One approval used twice: `request 7, called again after it ran`
24. (S2) A commit added after the person saw the request: `git commit while the sign-off request waits`
25. (S3) A record edited after the person saw the request: `an edit to s.md while its accept request waits`
26. (S4) An earlier value put back to match an old receipt: `auto-approve approved, turned off by the person or by wfctl at the plan-review cap, then written again by a script`
27. (S5) A chat reply that could answer more than one request: `"yes" in chat while requests 7 and 8 wait`
28. (S7) An agent's recommendation counted as an approval: `a recommendation of pass, with no answer from a person`
29. (R1) A `Log` line that claims an answer wfctl never got: `accepted — approved at the permission prompt, with no receipt`
30. (D1) A pending request lost in a restart, or closed by the answer to another one: `a restart while requests 7 and 8 wait`
31. (S8) A request that expired before anyone answered: `request 7, answered eight days after it was saved`
32. (S9) A recommendation that reads like wfctl's own text: `a recommendation with line breaks, hidden characters, or enough spaces to start a new row`
33. (S10) A sign-off on the first review group alone, read as a full sign-off: `signed off by a person, with a receipt for rabbit only`
34. (S11) An auto-approve receipt, or the rounds from a sign-off, carried from a deleted branch to a new one with the same name: `a second 1418-conversation-approvals`
35. (S12) An edit to the saved request that gives the person a milder effect to read: `a script that rewrites request 7's effect and leaves its action alone`
36. (S13) A request shown again after the person rejected it: `request 7, called by a restarted session after a reject`
37. (S14) The approval for a live scenario run used again after the run ended: `a second run, or another clone, in a finished run's folder`
38. (S15) A person's "fail" on a scenario check taken back by the agent being tested: `a fail withdrawn without a request`

### Accepts

39. (E13) An older copy of wfctl, started in a form the guard can't read, or on a host with no guard, such as Codex: `sh ./accept.sh, where the script runs an older wfctl`
40. (E14) A host version that answers the form without showing it: `an approval that runs with no form`
41. (E15) A person who approves without reading: `approve chosen by habit on a request they meant to reject`
42. (E16) A program or a hook that answers the form itself: `a Claude Code Elicitation hook that accepts every form`
43. (E26) An agent that opens a new terminal and types the answer there: `"approve 7", typed by the agent`
44. (T6) A receipt or a note forged beside the change it covers: `a receipt written by hand for the current head`
45. (T8) The agent's own accept written by hand while auto-approve is off: `accepted by the agent under auto-approve, on a record the branch adds`

E16, E26, and T6 are deliberate. An agent has to set out to give the answer
itself, or to write a receipt. No check inside wfctl can stop that, because the
agent can change any file wfctl reads.

**E26 is the limit of the terminal option.** A program can type into a terminal as
well as a person can, and wfctl can't tell them apart. The maintainer decides
whether to keep that option, as "On a host with no tested form" says.

T8 is already accepted in `agent-accepts-own-records`. It works only on a new
record with no threat model, and the PR diff shows the agent's `Log` line.

E13 is the form this design can't stop. What limits it depends on the action:

**Sign-offs, import approvals, and record acceptance:** the `review` check runs
`main`'s wfctl. It finds no receipt and fails the PR.

**Review rounds and auto-approve:** the installed wfctl ignores the change. The
older copy still believes its own file, so an agent using it gets more rounds or
fewer stops. Neither one lets a PR merge without a review.

**Review settings:** the older copy can run a smaller review, and CI passes it,
since CI requires groups and not reviewer counts. `local-review-overrides`
already accepts that limit in CI.

E14 is the host's behavior, and wfctl can't see whether the form appeared. Claude
Code did fail once to ask for an `ask` rule in auto mode (#833). Each receipt
names the host and its version, so approvals from a bad version can be found.

### Must let through

46. (L1) A person who approves from another device: `request 7 approved on a phone`
47. (L2) A person who approves in their own terminal: `wfctl review sign-off --head H, then "approve 7"`
48. (L3) Reading a protected value: `wfctl config review --show-origin`
49. (L4) Turning a protection back on: `wfctl auto-approve off`
50. (L5) Text that only names a command: `git commit -m "Explain wfctl arch accept"`
51. (L6) One request that names several records: `wfctl request accept a b c`

## Direct baseline

Keep today's commands and the guard's rules, and fix #849 on its own by adding
the mode check to `wfctl auto-approve on`.

This needs almost no code. #1534 is checking whether Claude Code's own prompt is
now reliable for these commands in auto mode. If it is, a person could approve
from a phone there with a smaller change.

However, that helps only in Claude Code. All 68 harmless commands stay refused,
and each new form of a command still needs its own guard rule. The live scenarios
that wait for a person's verdict still can't pass. This design doesn't wait for
#1534.

## Owns truth

The person decides whether a protected action runs. The agent shouldn't decide,
since it would be approving its own work.

The agent host shows the form and passes back what the person chose. wfctl learns
the choice and not who made it, so a receipt never names a person.

wfctl decides what the person reads and whether an approval still fits. It holds
the request and can read the commit, the record, or the settings again. The host
can't, since it sees only the text wfctl sends.

The later reader decides whether a protected value counts. The command that
wrote the value can't settle this, because a script or an older wfctl can write
the same file without running the check.

The person also decides what this control has to catch and what it accepts, by
accepting this record.

## Considered

- **Use the host's permission prompt as the approval.** This is what the live tests
  covered, and it needs no form. We didn't choose this because "Yes" is selected by
  default, so one stray Enter approves. wfctl also can't see a rejection there, so
  a rejected request could come back after a restart.
- **Require a terminal and nothing else.** This stops every shell form this design
  stops. We didn't choose this because nobody could approve in the conversation or
  from a phone, which is what the change is for.
- **Add a passphrase to the terminal option.** An earlier draft did this to stop
  E26. We didn't choose this because an agent can reach each step that sets,
  replaces, or finds the passphrase, and two corrections still left gaps. The
  maintainer dropped it on 2027-01-01.
- **Approve through a separate service, account, or computer.** That could protect
  against deliberate forgery, which #1418 leaves to #658. We didn't choose this
  because it adds something to run and maintain for a risk outside this issue.
- **Install the approval tool in each project,** as `install-modes` does for
  wfctl's hooks. We didn't choose this because a branch can edit its project's
  settings and point the tool at its own copy. The cost is that one entry applies
  to every repository on the account.
- **Add the approval tool and leave the commands alone.** We didn't choose this
  because the agent can run the same action from a shell, so the form protects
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
  with no default "Yes". We didn't choose this because the agent makes that call,
  and the call has a field that carries answers, which the agent can fill in. In
  this design, wfctl sends the form and gets the answer.
- **Take the approval from a GitHub comment.** We didn't choose this because
  agents post with the maintainer's token, so an agent's comment looks like the
  maintainer's (#1086).
- **More guard rules, or a shell parser.** #1499 tried the first twice, and with
  each parser #1128 tested, 64 of the 68 harmless commands stayed refused.

## Consequences

### What each decision covers

| Decision | What the approval covers | Who checks the receipt | While it waits |
| --- | --- | --- | --- |
| Review sign-off | One head commit and the unreviewed commits up to it, on one branch, for every group or for the first group alone | The PR check in the guard, the `review` check, and `wfctl review start`, since a full sign-off also gives each group new rounds | The PR waits. Another review group with rounds left can run |
| More rounds, or a new delivery | One addition to one issue's delivery, with its number of rounds | `wfctl review start` | Reviews past the cap wait. Other groups can run |
| Record acceptance, or retiring, renaming, or deleting an accepted record | The exact text and drawing of each record named, and any record it supersedes | `wfctl arch context`, the PR check in the guard, and the `review` check | Steps that build on the record wait. Research and other records can continue |
| Import approval | One digest of the additions, at one commit | The `review` check | Only the merge waits |
| Review settings | One exact change, for one clone or branch | `wfctl review start` | Reviews keep running with the current settings |
| Auto-approve on | One branch, or the throwaway repositories of one live scenario run | Every command and hook that reads the mode, through one shared function. That includes `wfctl status`, the Stop hook, and `wfctl arch agent-accept` | Nothing waits, and the run stays attended |
| Live scenario verdict | One answer, for one check in one attempt | The scenario runner | Only that check reads "review pending" |

How a reader uses receipts depends on the kind of value:

**One current value,** such as auto-approve, a review setting, a record's status, or
a sign-off. Only the newest receipt counts. Turning a value off writes a receipt
too, whether a person does it or wfctl does, as at the plan-review cap. As a
result, putting an old value back doesn't bring its old approval back.

**Rounds,** which add up. Each addition has its own receipt, and the total has to
match every addition that nobody took back.

What a receipt is tied to depends on the action:

- **Auto-approve and a branch's review settings** belong to one branch. The receipt
  names the branch's ID, so a new branch with the same name can't use it. Git
  keeps that ID in the clone, so only wfctl on that machine checks it.
- **Sign-offs, record acceptances, and import approvals** name a commit, a record's
  text, or a digest, and CI can check those. A sign-off's receipt also names the
  branch's ID. `wfctl review start` checks it before it gives the branch new rounds,
  and CI ignores it.
- **Added rounds** belong to an issue, so every branch that names the issue can use
  them.

If the newest receipt names a review setting that's missing, `wfctl review start`
stops and asks. If a branch deletes, renames, or gives any other status to a record
that `main` lists as accepted, the guard's PR check and the `review` check refuse
it until a receipt covers the change.

An unattended run stops when its next step is one that waits. Otherwise, it goes
on. Auto-approve never answers a request.

#1488 still decides the minimum review that `main` requires. An approved
override says what the person allowed, and #1488's rules decide what it changes.

The agent's own accept under auto-approve (`agent-accepts-own-records`) isn't a
person's approval, so it needs no receipt of its own. The command checks the
receipt for auto-approve, and the `review` check repeats the conditions it can read
from git.

A live scenario run that uses auto-approve needs one approval before it starts.
Currently, a yes in chat starts the run, and the runner turns the mode on in each
throwaway repository. This design refuses that command, so the run asks first. The
receipt names the run's ID, its new and empty folder, and the number of sessions
the person saw. It stops counting when the run ends. A run without auto-approve
still starts on a yes in chat.

### How a request reads

wfctl writes the text. The first line says what happens, and the next lines say
what the person gives up:

```
Sign off on 4 unreviewed commits on 1418-conversation-approvals, through 3353084d.
If you approve, a PR can merge without anyone reviewing them.
Each review group can also run 4 more rounds.
To read the commits: git log --oneline 9b1c77e2..3353084d

The agent recommends approving: "The last round was clean, and these only fix wording."

Request 7. You can take this back until the PR merges.

( ) Approve    ( ) Reject
```

The recommendation is saved apart from the receipt, so it never counts as an
approval. It's the only part the agent writes, so wfctl keeps it to one line of at
most 120 characters, labels it as the agent's, and puts it after the effect. wfctl
also removes line breaks, control characters, and hidden formatting characters, and
joins repeated spaces, in the recommendation and in every name it prints.

A request has to fit on one screen. If a list of records is too long, wfctl saves
more than one request.

wfctl does three things about approval by accident or by habit:

1. Nothing is selected when the form opens, and the form can't be sent without a
   choice. Enter alone approves nothing.
2. Each request is shown alone, with its own answer.
3. The text opens with the effect, not with a command.

In Claude Code, the host's own prompt comes before the form, because that prompt is
what the live tests showed to work in auto mode. A yes there only opens the form.
We don't know yet whether the form alone would be enough, so a live test tries
both. The maintainer then decides whether one step is enough.

Anyone can take back a sign-off, added rounds, an import approval, auto-approve, or
a scenario "pass" without asking, since that only restores a protection. Removing a
review setting or an accepted record can weaken a protection, and removing a "fail"
hides a result, so each of those needs its own request.

A sign-off that's taken back can leave a passing `review` check on GitHub, because
the check ran before the change. wfctl sends the change to GitHub and starts the
check again. Until both work, it says that the PR can still merge.

### Pending, rejected, and stale requests

A request is saved in the clone's shared git directory, so it survives a restart,
a compacted conversation, and the removal of its worktree. `wfctl status` lists
every pending request, and answering one leaves the others open. #1239 needs the
same rule for ordinary questions.

A chat reply never approves a request. If the person types "yes" in chat, the
agent shows the request again.

What happens next depends on how the form comes back:

1. **Approved.** wfctl checks the request again, acts once, and saves the receipt.
2. **Rejected.** wfctl saves the rejection itself and never shows that request
   again. The step stays blocked. A new request for the same action says that the
   person rejected it before, and when.
3. **Closed, timed out, or lost in a restart.** The request stays pending. The next
   time it's shown, it says when the person last saw it and that they didn't
   answer.

If the commit, the record, or the settings change, the request is stale. A request
also expires after seven days. wfctl refuses a stale or expired request and saves a
new one for the person to answer. One request can name several records (#1073). If
any of them changed or fails a check, wfctl accepts none.

### What each host can do

Only Claude Code's own prompt has been tested with a person. Everything else in
this table comes from documentation or from the installed program.

| | Claude Code 2.1.358 | Codex 0.173.0 | Bob Shell 2.2.0 |
| --- | --- | --- | --- |
| Shows a tool's form | Documented. Not tested | Its settings name these forms, and the feature is on. Not tested | The installed program draws one, with decline and cancel buttons. Not tested |
| Always asks before one marked tool | Yes, in two live tests | A tool can be set to `prompt`. Not tested | A group of tools can be made to ask even with auto-approve on, such as all MCP tools. Not tested |
| What could answer without the person | A hook that the user installed | Its AI reviewer answers some prompts. We don't know whether it can answer a form | We found nothing |
| Approve from a phone | The prompt worked in one live test. The form isn't tested | Not known | Not known |
| What wfctl does until its live test passes | The request waits for the terminal | The same | The same |

Bob Shell 2.2.0 changes an assumption in #1418, which found no setting that forces
a prompt.

### On a host with no tested form

The request stays pending, and nothing runs. The person has two ways to answer it:

1. **From a tested host.** Requests are saved with the clone, so a session in any
   tested host can show one that another host's agent saved.
2. **In their own terminal.** The protected command shows the same request and waits
   for the person to type `approve 7` or `reject 7`. It refuses in an agent's
   shell.

We recommend keeping the terminal, because it works with no agent host running and
needs nothing installed. Its limit is E26. An agent that opens a new terminal and
types the answer gets past it, though one that only retries a refused command
doesn't. Without the terminal, a person whose hosts all fail the live test couldn't
approve anything. The maintainer decides, since their direction on 2027-01-01 was
that an agent shouldn't be able to approve by typing a code.

### Which guard rules can go

#1128 removes these, one row at a time. No rule goes until its replacement is
built and the evidence in its row exists.

| Guard rule | What replaces it | Evidence needed first |
| --- | --- | --- |
| Reading a command for `arch accept`, `review sign-off`, `review authorize`, and `arch approve-imports` | Each command refuses in an agent's shell, and later readers check the receipt | A test for each form under "Must keep catching", the 188 saved commands run against a stand-in, and a set of commands nobody has seen |
| Checking the permission mode and the `ask` rule for those four | The form, which needs the person's choice in every mode | A live test in each mode |
| Reading a command for a `wfctl config review` change | The command refuses in an agent's shell | The same as the first row, for this command |
| Refusing a shell write to the review settings file | `wfctl review start` stops at a change with no receipt | A test that writes the file from a script and from the agent's file tool |
| The four `ask` rules for `wfctl auto-approve on` | The command refuses in an agent's shell, and every reader of the mode checks the receipt | A test that runs the command from an agent's shell, and one that writes the mode file by hand and then runs each reader |
| Refusing another copy of wfctl | Nothing yet. This rule stays, and covers `config review` and `auto-approve on` too | To narrow it to other copies: a score on both harmless sets, with nothing newly refused. To remove it: every open worktree's copy has the new check |

Accepting this record removes no rule. The four `ask` rules for the commands in
the first row go with the second row. The guard's rules for review notes, opening and merging PRs, other worktrees, and git in the
spec folder all stay.

#1128 scored two sets of harmless commands. Today's guard already refuses all of
the first set, so only the second can show new refusals:

| Guard | Refused, of the 68 | Refused, of the other 236 |
| --- | --- | --- |
| Today (measured) | 68 | 65 |
| The approval and settings rules gone, which are the first four rows (projected) | 20 | 27 |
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
| `prompt-approves-person-commands` | Superseded in part 1 of the work, by a record that keeps its rules for `arch accept` and `arch approve-imports` until they move |
| `amended-record-needs-new-accept` | Superseded in part 2, by a record that keeps its `amended` rules. A status or a `Log` line written by hand, a drawing edited alone, and a deleted record, which it accepts today, no longer count without a receipt |
| `local-review-overrides` | Superseded when the review settings move, by a record that keeps where the override is saved |
| `auto-approve-grant-asks-first` | Superseded when auto-approve moves. #849 closes then |
| `maintainer-signs-unreviewed-commits` | Stays. Only the maintainer accepts unreviewed commits, and this record changes how they do it |
| `delivery-rounds-limit-agent-sign-off` | Superseded in part 2, by a record that keeps its rules for rounds and deliveries. The agent's plain command now refuses, and so does a changed round count, which it accepts today |
| `agent-accepts-own-records` | Superseded in part 3, by a record that keeps when the agent can accept. A mode file or a status written by hand, which it accepts today, no longer counts |
| `approval-mode-is-stored-intent` and `approvals-need-branch-history` | Superseded in part 3, by a record that keeps the stored mode and the branch ID. Both promise auto-approve when a worktree is created, which now takes an approval |
| `chat-approval-starts-scenarios` | Superseded in part 3, by a record that keeps the yes in chat for a run without auto-approve |
| `first-review-group-sign-off` | Stays. S10 carries its rule over to receipts |
| `question-holds-unattended-run` | Stays, for ordinary questions |
| `install-modes` | Stays. It covers files in a project, and the approval tool goes in the account's settings |

Each part also updates the threats it changes in `THREAT_MODEL.md`, which are T6,
T8, and T21.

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

To leave room for #658, a receipt names the approval type, the review group, the
repository, the branch, the full commit, and `main`'s commit, and it has space for
a signature. Code that
reads review notes skips it, so a receipt never counts as a review.

### What still needs a live test

The decision depends on the first one. A host that fails it can't use the form, and
if every host fails it, only the terminal is left. Each test needs the maintainer's
approval first.

1. In each host, the form reaches a person with nothing selected, Enter alone sends
   nothing, and wfctl can tell approve, reject, and close apart. In Claude Code,
   this covers each permission mode, and the form both with and without the host's
   own prompt before it.
2. Reading, approving, and rejecting from a phone.
3. Whether Codex's AI reviewer can answer the form, and what happens when its
   approvals are set to `never`.
4. The longest request, in a narrow terminal and on a phone, including a
   recommendation that wraps.
5. A form left open for hours. Claude Code's documentation says some dialogs sent
   to a phone expire after five minutes.
6. A pending request across a restart and a compacted conversation.
7. macOS.

### What changes for the person

- The person adds the approval tool to their own settings, once for each host on
  each machine. wfctl shows the change and asks first, and one command removes it.
  Without the tool, requests wait for the terminal.
- An approval typed after `!` in Claude Code refuses, since that shell carries
  the agent's marker. The person approves the request instead.
- A terminal that an agent opened can carry the marker too. The command refuses
  there and says to open another one.
- When a refusal reaches an agent, it names the request command and tells the agent
  to ask the person. It doesn't say how to approve in a terminal.
- Overrides, added rounds, and auto-approve grants from before the change have no
  receipt, so wfctl asks for each one again. Records already on `main` aren't
  checked. A PR open at the time needs a new sign-off if it relied on one.
- Receipts are saved in the clone's shared git directory, beside the requests. Only
  those CI reads leave the machine, with the review notes. On another machine,
  wfctl asks again.
- A worktree created with `WFCTL_AUTO_APPROVE=1` starts with a pending request, and
  auto-approve stays off until the person approves it. Previously, the variable
  turned it on. An agent can set the variable too, and wfctl can't tell who did. As
  a result, an overnight run needs one approval before the person leaves.

### Dividing the work

#1425 builds this, and nothing here files an issue. We propose five parts, in
this order. The current guard rules stay on until the last one.

1. The live tests above, then the request, the approval tool, and the receipt,
   used for review sign-offs only. This part includes the `review` job's check of
   the receipt for a sign-off, so it tests the path from the request to the last
   reader. Claude Code comes first, then Codex and Bob Shell as each one passes.
2. Record acceptance, rounds and deliveries, and import approvals, with their
   receipt checks in the `review` job.
3. Review settings and auto-approve, including the approval for a live scenario
   run. The runner has to ask for it before `wfctl auto-approve on` starts to
   refuse.
4. Live scenario verdicts, once #1245's runner merges.
5. #1128 removes the guard rules, one row at a time.

If part 1 shows that the form doesn't reach a person in any host, stop there and
bring the result to the maintainer.

## Log

- 2026-12-31  proposed    — #1418 level 2. Each protected action checks for a person's approval itself, and later readers check its receipt, in place of the guard reading the command's text
