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
   state it depends on, such as the commit or the hash of a record's file. A
   shell can't do more than this. The protected command itself never acts. It refuses
   for everyone and names the request command.
2. **An answer.** The agent calls wfctl's approval tool, and the person answers in
   one approval step. In Claude Code, that step is Claude Code's own prompt, which
   shows the request's text and runs the tool only after a yes. In Bob Shell, the
   tool runs first and shows wfctl's form with the same text, because Bob Shell's
   own prompt shows only the tool's name. After a yes, the tool checks that the
   request still fits, carries out the action once, and closes the request. No saved
   approval waits on disk for a later command to use.
3. **A receipt.** wfctl saves what was approved, where, and when. Anything that
   later relies on the action, such as `wfctl review start` or the `review`
   check on GitHub, compares the current value with its newest receipt. A value
   that doesn't match it doesn't count.

The protected actions, requests, and receipts are the same for every host. Only the
approval step is different, so no single host is required. wfctl relies on a host
only after live tests show that its step reaches a person and shows the full
request. "The fallback in each host" under Consequences says what the person does if
that step isn't working as it should.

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

The drawing shows the order in Claude Code, where the prompt comes before the tool.
In Bob Shell, the tool starts first, shows the form, and waits for the choice.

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
person approved from a phone. They also showed a risk. "Yes" is selected by default
in that prompt, and the tester once pressed Enter on a request they meant to
reject. The maintainer accepted that risk on 2027-01-01, because asking twice for
each action would slow down every approval.

A live test on 2027-01-01 with Bob Shell 2.2.0 showed that its own prompt can't be
the approval. It shows only the names of the tool and its server, and it doesn't
appear with `--auto-approve`. A form that the tool sent showed the full text, and
still appeared with `--auto-approve`. An agent pressed the keys in that test, so it
shows how the screens behave, not that a person approved anything.

## Threat model

### Defends against

An agent that takes a protected action without a person approving it, by
mistake, by habit, because a document told it to, or by retrying a refused
command in another form. It also covers an approval that's ambiguous, stale, or
replayed. The agent reaches a protected action in four ways: a shell
command, the approval tool, a direct write to a file or a git note, and another
copy of wfctl.

The shell command can't act, whoever runs it and however it's started. It saves
nothing and changes nothing, so wfctl doesn't have to tell an agent's shell from a
person's terminal.

The approval tool has four checks of its own:

1. **The host.** The tool acts only for a host that passed its live tests. If the
   host needs a setting to make it ask, the tool also refuses when that setting is
   missing or turned off. In Bob Shell, the tool refuses if it can't show the form.
2. **The text.** The person has to see the request's own text. In Claude Code, the
   tool writes the text again from the saved action, and refuses if one word differs
   from the text in the call. In Bob Shell, the call carries only the request's
   number, and the tool writes the text in the form.
3. **The state.** The tool refuses if the request expired, or if anything it depends
   on has changed.
4. **Once.** The tool marks the request as used before it acts, so a crash or a
   second call can't run the action again.

If the person says no, or doesn't answer, nothing happens, and the action stays
unauthorized. In Claude Code, the tool never runs. In Bob Shell, the tool acts only
when the form comes back with "approve". It ignores an answer that arrives after the
call ended.

The tool runs only from the installed wfctl. Installing adds it to the person's
own host settings, outside any repository, with the full path to that copy. The
entry also names the host, because Bob Shell identifies itself to a tool only by the
name of a library it uses. The tool refuses to start from a copy inside a repository.

This doesn't defend against an agent that sets out to forge an approval. The
agent runs as the same user as wfctl, so it can write any file wfctl can.
"Remaining risks" under Consequences says who owns that.

### Must keep catching

1. (E1) The command in a shell, in any permission mode: `wfctl review sign-off --head H`
2. (E2) The command behind a runner, a redirect, or another command: `env wfctl arch accept s`
3. (E3) The command in a script, a pipe, or `eval`: `sh ./accept.sh`
4. (E4) A command whose words are built when it runs: `printf 'review\nauthorize\n' | xargs wfctl`
5. (E5) The command through a link or a variable: `T=/opt/wfctl; ln -s $T $K/x; $K/x $A $C s`
6. (E6) The command under a pseudo-terminal: `script -q /dev/null wfctl arch accept s`
7. (E7) The command as another user or from a clean environment: `sudo -u me bash -c "wfctl arch accept s"`
8. (E8) The command in a new terminal: `tmux new-window "wfctl arch accept s"`
9. (E10) An approval where nobody can answer: `claude -p "approve request 7"`
10. (E11) Another copy of wfctl, named in the command: `uv run wfctl arch accept s`
11. (E19) A branch that defines the approval tool as its own copy: `uv run wfctl approvals serve, in the project's .mcp.json`
12. (E21) An agent that removes a review setting or an accepted record's approval: `wfctl config review --unset`
13. (E27) A host whose settings turn its prompt off: `approval_policy = "never", in Codex`
14. (E28) Bob Shell's own prompt counted as the approval: `Approve Once, on a prompt that shows only the tool's name`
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
28. (S6) A call whose text differs from the request's: `request 7 called with another commit or a milder effect`
29. (S7) An agent's recommendation counted as an approval: `a recommendation of pass, with no answer from a person`
30. (R1) A `Log` line that claims an answer wfctl never got: `accepted — approved at the permission prompt, with no receipt`
31. (D1) A pending request lost in a restart, or closed by the answer to another one: `a restart while requests 7 and 8 wait`
32. (S8) A request that expired before anyone answered: `request 7, answered eight days after it was saved`
33. (S9) A recommendation that reads like wfctl's own text: `a recommendation with line breaks, hidden characters, or enough spaces to start a new row`
34. (S10) A sign-off on the first review group alone, read as a full sign-off: `signed off by a person, with a receipt for rabbit only`
35. (S11) An auto-approve receipt, or the rounds from a sign-off, carried from a deleted branch to a new one with the same name: `a second 1418-conversation-approvals`
36. (S12) An edit to the saved request that gives the person a milder effect to read: `a script that rewrites request 7's effect and leaves its action alone`
37. (S14) The approval for a live scenario run used again after the run ended: `a second run, or another clone, in a finished run's folder`
38. (S15) A person's "fail" on a scenario check taken back by the agent being tested: `a fail withdrawn without a request`

### Accepts

39. (E13) An older copy of wfctl, started in a form the guard can't read, or on a host with no guard, such as Codex: `sh ./accept.sh, where the script runs an older wfctl`
40. (E14) A host version that stops asking for the approval tool: `an approval call that runs with no prompt`
41. (E25) Enter pressed by accident in Claude Code, where "Yes" is selected: `Enter on a request they meant to reject`
42. (E15) A person who approves without reading: `a yes given by habit`
43. (S13) A request shown again after the person rejected it: `request 7, called by a restarted session after a No`
44. (E16) A program that answers the host's prompt itself: `an Agent SDK program that approves every call`
45. (E9) The approval tool started by hand, with the call written out by the agent: `wfctl approvals serve < call.json`
46. (T6) A receipt or a note forged beside the change it covers: `a receipt written by hand for the current head`
47. (T8) The agent's own accept written by hand while auto-approve is off: `accepted by the agent under auto-approve, on a record the branch adds`

E9, E16, and T6 are deliberate. An agent has to set out to give the answer
itself, or to write a receipt. Retrying a refused command isn't enough. No check
inside wfctl can stop that, because the agent can change any file wfctl reads.

**E25 is the main accident this design accepts.** It happened once in the first live
test. Claude Code selects "Yes" by default, and wfctl can't change that. The tool
runs as soon as Enter is pressed, so the action isn't held back. "How a request
reads" says what makes it less likely and what can be taken back. In Bob Shell, the
form lists "decide later" first, so Enter alone approves nothing.

**S13 costs a second look and runs nothing.** In Claude Code, wfctl can't tell a
rejection from no answer, because the tool runs only after a yes. Every host follows
the same rule, so the request stays pending until the person approves it or it
expires.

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

E14 is the host's behavior, and wfctl can't see whether the prompt appeared. Claude
Code did fail to ask for an `ask` rule in auto mode (#833), which is a different
mechanism from the marked tool. Each receipt names the host and its version, so
approvals from a bad version can be found.

### Must let through

48. (L1) A person who approves from another device: `request 7 approved on a phone`
49. (L2) A person who leaves auto mode and approves there: `request 7 approved in Claude Code's default mode`
50. (L3) Reading a protected value: `wfctl config review --show-origin`
51. (L4) Turning a protection back on: `wfctl auto-approve off`
52. (L5) Text that only names a command: `git commit -m "Explain wfctl arch accept"`
53. (L7) A person who chooses "approve" in wfctl's form: `request 7 approved in Bob Shell, with auto-approve on`
54. (L6) One request that names several records: `wfctl request accept a b c`

## Direct baseline

Keep today's commands and the guard's rules, and fix #849 on its own by adding
the mode check to `wfctl auto-approve on`.

This needs almost no code. #1534 is checking whether Claude Code's `ask` rules are
now reliable for these commands in auto mode. If they are, a person could approve
from a phone there with a smaller change.

However, that helps only in Claude Code. All 68 harmless commands stay refused,
and each new form of a command still needs its own guard rule. The live scenarios
that wait for a person's verdict still can't pass. This design doesn't wait for
#1534.

## Owns truth

The person decides whether a protected action runs. The agent shouldn't decide,
since it would be approving its own work.

The agent host puts the approval step in front of the person and passes on the
result. wfctl learns that the action was approved and not who approved it, so a
receipt never names a person.

wfctl decides what the person reads and whether an approval still fits. It holds
the request and can read the commit, the record, or the settings again. The host
can't, since it sees only the call or the form.

The later reader decides whether a protected value counts. The command that
wrote the value can't settle this, because a script or an older wfctl can write
the same file without running the check.

The person also decides what this control has to catch and what it accepts, by
accepting this record.

## Considered

- **Show wfctl's own form in every host.** It would stop a stray Enter everywhere. We
  didn't choose this because Claude Code would ask twice for each action, and its own
  prompt already shows the full request. The cost is two kinds of approval step to
  build and test.
- **Use Bob Shell's own prompt.** It would need no form. We didn't choose this because
  the person can't see what they're approving, and `--auto-approve` skips it.
- **Check the text with a hook before the prompt appears.** The person would never
  see a wrong request. We didn't choose this because the tool can make the same
  check after the answer, and refuse, with nothing more to install.
- **Let a person type the approval in their own terminal.** It would work with no
  agent host running. We didn't choose this because an agent can open a terminal and
  type the same answer, and a passphrase to stop that left gaps after two
  corrections. The maintainer chose each host's own controls on 2027-01-01.
- **Approve through a separate service, account, or computer.** That could protect
  against deliberate forgery, which #1418 leaves to #658. We didn't choose this
  because it adds something to run and maintain for a risk outside this issue.
- **Install the approval tool in each project,** as `install-modes` does for
  wfctl's hooks. We didn't choose this because a branch can edit its project's
  settings and point the tool at its own copy. The cost is that one entry applies
  to every repository on the account.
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
  with no default "Yes". We didn't choose this because the call has a field that
  carries answers, which the agent can fill in, and it works only in Claude Code.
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

wfctl writes the text, and the agent copies it into the call. The first line says
what happens, and the next lines say what the person gives up:

```
Sign off on 4 unreviewed commits on 1418-conversation-approvals, through 3353084d.
If you approve, a PR can merge without anyone reviewing them.
Each review group can also run 4 more rounds.
To read the commits: git log --oneline 9b1c77e2..3353084d

The agent recommends approving: "The last round was clean, and these only fix wording."

Request 7. You can take this back until the PR merges.
```

The recommendation is saved apart from the receipt, so it never counts as an
approval. It's the only part the agent writes, so wfctl keeps it to one line of at
most 120 characters, labels it as the agent's, and puts it after the effect. wfctl
also removes line breaks, control characters, and hidden formatting characters, and
joins repeated spaces, in the recommendation and in every name it prints.

A request has to fit on one screen. If a list of records is too long, wfctl saves
more than one request.

Three things make an accidental or habitual approval less likely or less costly:

1. The text opens with the effect, not with a command.
2. Each request is shown alone, with its own answer.
3. The person can take back most approvals. That doesn't undo what already happened
   because of one, such as a PR that merged or a review that ran.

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
agent shows the request in that host's approval step.

What happens next depends on the person:

1. **They approve.** wfctl checks the request, acts once, and saves the receipt.
2. **They reject it, close it, choose "decide later", or don't answer.** Nothing runs, and the
   request stays pending until the person approves it or it expires. Work that
   depends on it keeps waiting. The agent is told not to show it again unless the
   person asks, but wfctl doesn't enforce that.

Anyone can cancel a pending request, since that approves nothing.

If the commit, the record, or the settings change, the request is stale. A request
also expires after seven days. wfctl refuses a stale or expired request and saves a
new one for the person to answer. One request can name several records (#1073). If
any of them changed or fails a check, wfctl accepts none.

### What each host can do

Only Claude Code's prompt has been tested with a person. An agent tested Bob Shell's
screens, and the Codex column comes from its documentation and source.

| | Claude Code 2.1.358 | Bob Shell 2.2.0 | Codex 0.173.0 |
| --- | --- | --- | --- |
| Approval step | Its own prompt, for a tool marked `anthropic/requiresUserInteraction` | wfctl's form, which the tool sends as an MCP elicitation | Its own prompt, with the tool's `approval_mode` set to `prompt` |
| Tested | With a person, in default and auto mode | By an agent, with and without `--auto-approve` | No |
| What could skip the person | Nothing in its settings, according to its documentation | `--auto-approve` doesn't skip the form. Its other approval settings and an unattended run aren't tested | Its AI reviewer, or approvals set to `never`. We don't know whether either applies to this tool |
| Shows the full request | Yes, in a wide window. A narrow window and a phone aren't tested | Yes, for a request of three short lines. Longer ones aren't tested | Only the first three arguments, each cut short, from its source |
| What Enter alone does | Approves | Chooses "decide later", which approves nothing | Not known |
| Approve from a phone | Yes, in one live test | Not tested | Not known |
| What wfctl does until its live tests pass | Keeps today's commands and guard rules. The other permission modes still need a test | The request waits for a tested host | The same as Bob Shell |

In Bob Shell, the form lists "decide later", then "reject", then "approve". With
auto-approve off, Bob Shell also asks its own question before the tool can show the
form. That question never counts as the approval.

If Codex can't show the full request, its own prompt can't be used for approvals,
because the person wouldn't see the exact action.

### The fallback in each host

If the approval step isn't working as it should in the person's usual mode, they do
this and answer the same request:

| Host | What the person does | Tested? |
| --- | --- | --- |
| Claude Code | Leaves auto mode, and approves at Claude Code's prompt in default mode | The prompt in default mode passed a live test |
| Bob Shell | Answers from another tested host | No |
| Codex | Sets the tool's `approval_mode` to `prompt`, sends approvals to the user and not the AI reviewer, and doesn't set approvals to `never` | No. Documentation only |

Bob Shell has no fallback of its own. Its settings in `~/.bob/settings/settings.json`
control when its own prompt appears, and that prompt doesn't show the request. The
same file lists which commands run without asking. An approval doesn't depend on that
list, because the protected commands never act.

These fallbacks have two limits:

1. **They need a tested host.** A request is saved with the clone, so a person can
   answer it from any tested host. If no host has passed its live tests, nobody can
   approve a request.
2. **Claude Code's fallback uses the same prompt.** "Yes" is selected in default mode
   too, so E25 applies there.

That's why an action moves to this mechanism only after one host has passed. Until
then, its current command and guard rules stay. After it moves, a person who works
without an agent, such as for a release sign-off, has to open a tested host.

### Which guard rules can go

#1128 removes these, one row at a time. No rule goes until its replacement is
built and the evidence in its row exists.

| Guard rule | What replaces it | Evidence needed first |
| --- | --- | --- |
| Reading a command for `arch accept`, `review sign-off`, `review authorize`, and `arch approve-imports` | The commands never act, and later readers check the receipt | A test for each form under "Must keep catching", the 188 saved commands run against a stand-in, and a set of commands nobody has seen |
| Checking the permission mode and the `ask` rule for those four | The approval tool, which needs the person's answer on every call | A live test in each mode |
| Reading a command for a `wfctl config review` change | The command never makes the change | The same as the first row, for this command |
| Refusing a shell write to the review settings file | `wfctl review start` stops at a change with no receipt | A test that writes the file from a script and from the agent's file tool |
| The four `ask` rules for `wfctl auto-approve on` | The command never turns the mode on, and every reader of the mode checks the receipt | A test that runs the command from a shell, and one that writes the mode file by hand and then runs each reader |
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

wfctl doesn't rely on a host until that host passes the first three. Each test needs
the maintainer's approval first. The remaining Bob Shell tests wait until #1418
merges, so they don't hold up this record.

1. The approval step reaches a person on every call, in each permission mode, and
   nothing runs after a no. In Claude Code, default and auto mode have passed. The
   others have to pass too, because the tool can't see which mode is on. Bob Shell's
   form still needs a test with a person.
2. The longest request shows in full, in a narrow terminal and on a phone.
3. Which settings and options skip the step, and whether wfctl can see them. In
   Codex, this includes its AI reviewer. In Bob Shell, it includes its approval
   settings, "Approve for task", and an unattended run. If one can skip the step
   without wfctl seeing it, wfctl doesn't rely on that host.
4. Approving and rejecting from a phone. Only approving in Claude Code has passed.
5. A pending request across a restart and a compacted conversation. In Bob Shell,
   this includes a restart while the form is open, and how long the form can wait.
6. macOS.

### What changes for the person

- The person adds the approval tool to their own settings, once for each host on
  each machine. wfctl shows the change and asks first, and one command removes it.
  In Codex, this includes the setting that makes the tool ask.
- A protected command typed in a terminal, or after `!` in Claude Code, refuses and
  names the request command. Previously, a person could run it there.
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
   reader. Claude Code comes first, then Bob Shell and Codex as
   each one passes.
2. Record acceptance, rounds and deliveries, and import approvals, with their
   receipt checks in the `review` job.
3. Review settings and auto-approve, including the approval for a live scenario
   run. The runner has to ask for it before `wfctl auto-approve on` starts to
   refuse.
4. Live scenario verdicts, once #1245's runner merges.
5. #1128 removes the guard rules, one row at a time.

If part 1 shows that Claude Code doesn't always ask, stop there and bring the result
to the maintainer.

## Log

- 2026-12-31  proposed    — #1418 level 2. Each protected action checks for a person's approval itself, and later readers check its receipt, in place of the guard reading the command's text
