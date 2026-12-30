# Comparison scan for #1128

This is an `evaluation`, the kind of scan file written when a branch's result is research. It compares ways the worktree guard could decide which commands to refuse, and asks whether each one lowers the recurring cost of maintaining the guard or only moves it. The coverage rows come from the maintainer's two directives of 2026-12-30. Rows A - O were written before any comparison ran, and rows P - T before the reassessment. Nothing here changes wfctl, and the maintainer decides whether to build any of it.

**This file looks at a different direction from `1128-evaluation.md`, which PR #1474 merged.** That evaluation recommends one command analyzer, built on the source of Parable (a Bash parser written in Python), to read every guarded command. The maintainer confirmed that direction on 2026-12-29, then asked for this wider comparison on 2026-12-30. The new evidence adds two things:

1. A better reader doesn't fix the false refusals on its own. New rules on top of a parser do fix most of them (finding 3).
2. The earlier evaluation said some gaps need a check at the point of action, but didn't score one. This file does. On approvals and settings, it scored slightly better than the new rules, but the scores leave out four gaps (finding 4).

This evidence doesn't settle the choice between the two directions. The architecture decision is still pending, and the maintainer makes it. This file reuses the earlier evaluation's commands and doesn't repeat its results.

## Session 2026-12-30

- Verdict: inconclusive
- Still open: whether the launch check lowers the upkeep once its four known gaps are closed. It also has no independent validation, and hasn't run live at a prompt or on macOS. "What has to be true before anything is built" lists every prerequisite.
- Scope: today's guard, a cut-down version of it, four shell parsers, two sets of new rules, and two kinds of check inside the protected command. The commands came from the guard issues, the guard's own tests, and two sets written by agents that hadn't read any prototype.
- Ran against: wfctl at `6b2d8414`, `shfmt` 3.15.0 (the command-line tool for mvdan/sh), tree-sitter-bash 0.25.1, bashlex 0.18, Parable `9f7e1573`, Bash 5.2, zsh 5.9, Git 2.43.0, and Claude Code 2.1.358, on a shared Linux machine.
- Safety: the protected commands were only parsed or passed to the guard as input. Everything that ran used harmless stand-in programs in an empty folder.
- Detail: the scripts, commands, and results are in the branch's state folder, under `comparison-kit` and `live-kit`. "How to repeat it" lists the commands.

**We recommend keeping Claude Code's prompt as the approval, and not building any of these designs yet.** The leading candidate for approvals is a launch check, where each protected command checks how it was started. It would run only when Claude Code's own shell was given exactly that plain command. It needs no approval files, codes, or tokens.

**The launch check shows how a command was launched, not that a person approved it.** Getting that approval stays the job of Claude Code's prompt and its permission rules, along with the guard's refusal in auto mode.

In the prototype, a guard with the launch check missed 0 of 90 commands on the first set and refused 9 of 80 harmless ones, where today's guard refuses 20. Those scores look better than the design is, for three reasons:

1. **They leave out four gaps.** As written, the prototype would let through forms that today's guard refuses and that the accepted records say must stay refused. Finding 4 lists them.
2. **They count some commands that never ran.** Of the 33 approval commands in the first set, 11 count as stopped only because our test folder lacked something they needed.
3. **They aren't independent.** Both sets of commands informed the choice of design.

Closing the gaps means the guard keeps some of the text reading this design was meant to remove. As a result, we can't say yet how much upkeep it would save. The strongest alternative is new rules on top of a parser, which came close on the same commands.

The maintainer also answered real permission prompts in one live Claude Code session. That session ran stand-ins for the two dropped designs, not the launch check. Afterwards, we replayed the 15 launches it recorded through the launch check, which gave the right answer for each one. The replay tests the parent processes and the command's words, but not whether the check can read a full launch line (finding 9).

**An earlier version of this file recommended a one-time approval file. That design is unsafe, and we dropped it.** Finding 5 says why.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Today's guard, as the baseline for every comparison | Resolved (finding 1) |
| B | Today's rules with a parser in place of the hand-written splitting | Resolved (finding 3) |
| C | Keeping both readers permanently | Resolved: dropped (finding 3) |
| D | A short list of safe programs instead of a growing list of dangerous forms | Resolved (finding 3) |
| E | A check at the point where each protected action takes effect | Partly resolved: scored with stand-ins and replayed on recorded launches, with four gaps the scores leave out (findings 4, 6, and 9) |
| F | The combined design | Partly resolved: the prototype was scored on both sets as one design, after both had been seen, and only as if in auto mode (finding 4) |
| G | Parable, tree-sitter-bash, bashlex, and mvdan/sh | Resolved (finding 3) |
| H | Dippy, Claude Code, Codex, and OpenCode | Resolved from source and documentation (finding 7) |
| I | Upkeep: past fixes and new variations | Partly resolved: measured for today's guard and the new rules, and only estimated from past changes for the launch check (findings 2 and 8) |
| J | #965, #980, #985, and real zsh behavior | Resolved for today's guard and the new rules (finding 8), and for zsh (finding 3) |
| K | Speed, memory, and very large input | Resolved (finding 3) |
| L | Parable's own test inputs, run again with the new rules | Deferred: they hold no protected command, so they can't change this result |
| M | A second person checking the labels on the unseen commands | Deferred: one agent labeled each set, and we settled how to count the doubtful labels before any run |
| N | A parser that is missing, fails, or times out | Resolved for a missing parser (finding 3) |
| O | The costs the directive lists for each approach | Resolved (finding 8) |
| P | What caused the past guard defects | Resolved (finding 2) |
| Q | What each agent host, Git, and GitHub already enforce | Resolved from documentation and source (findings 6 and 7) |
| R | Keeping today's guard and simplifying it | Resolved: measured, and worse than today (finding 4) |
| S | Every list of program names the launch check needs | Resolved (finding 6) |
| T | Approval, rejection, delay, cancellation, concurrency, subagents, auto mode, and a crash at Claude Code's real prompt | Resolved for the prompt and the two dropped designs, in one live session. The launch check was only replayed (finding 9) |

### Findings

#### 1. Today's guard misses little and refuses too much

On the first unseen set, today's guard missed 0 of the 90 commands it should refuse. It refused 20 of the 80 harmless ones, such as a search for a command's name, a comment on an issue, and a word count. Of those 20, 11 came from the approval check, 5 from the worktree check, 3 from the PR check, and 1 from the settings check.

The second unseen set covers only approvals and settings. Today's guard missed 0 of 42 there, and refused 14 of 42 harmless ones.

It also refused at least 9 of the commands this research ran. Each one only read, edited, or scored a research file whose text named an approval.

#### 2. Most of the upkeep comes from predicting what the shell will do

Since 2026-09-01, 55 changes have edited the guard's code, and 40 of them are fixes. These counts are measured, and the causes are our judgment from reading the commits.

| What the change protects | Changes | Fixes | Lines added | Main cause |
| --- | --- | --- | --- | --- |
| Review settings (#1154) | 14 | 13 | 890 | Guessing whether text stored by one command is run by another |
| Approvals | 5 | 1 | 1,612 | Reading every way a shell can wrap a command |
| Another worktree or the spec root (#365, #129, #882) | 17 | 16 | 1,388 | About half is reading paths, and half is deciding which folders are exempt |
| Opening and merging a PR | 6 | 4 | 903 | Reading options and redirections the way `gh` and the shell do |
| Review notes | 3 | 2 | 114 | Deciding which writes count |
| Other | 10 | 4 | 350 | Moves, and rules about which commits need a review |

This means that approvals and settings are the expensive part. They account for 19 of the 55 changes and 2,502 of the 5,257 added lines. They're also the two jobs where the protected command belongs to wfctl, so wfctl can check it when it runs instead of guessing beforehand.

The worktree check had 14 of its 16 fixes in one week of October, and 2 since then.

#### 3. A parser doesn't solve this on its own

We kept today's rules and replaced only the code that splits a command into words, using `shfmt`. On the first unseen set, the result missed 0 of 90 and refused 22 of 80 harmless commands, against 20 today. The false refusals stay because the rules cause them, not the splitting.

We then wrote new rules around one idea. If a command mentions a protected operation, every program that receives that text must be on a short list of programs that only read or store it. With `shfmt`, Parable, or tree-sitter-bash, these rules missed 3 of 90 and refused 8 of 80. Two of the misses were writes into another worktree, and one was a write to the review settings. They're better than today's rules on false refusals, but they still read text, and they took two rounds of changes on the known commands before we froze them.

**Keeping both readers is dropped.** Refusing when either one refuses gives the same 20 false refusals as today, and leaves two readers to maintain.

We also compared each parser with Bash on whether 753 commands are valid:

| Parser | Disagreed with Bash | Middle time per decision | License | Distribution |
| --- | --- | --- | --- | --- |
| mvdan/sh, through `shfmt` | 6 | 4.3 ms, reading as Bash and as zsh | BSD-3-Clause | A separate program. A PyPI package wraps it, with no build for musl Linux |
| Parable | 5 | 0.8 ms | MIT | One Python file to copy in. Last change in March 2026 |
| tree-sitter-bash | 8 | 0.3 ms | MIT | Compiled packages for macOS, Windows, and most Linux |
| bashlex | 78 | Not measured | GPLv3+ | Dropped, since its license rules it out and it rejects valid commands |

Today's guard has a middle time of 1.7 ms on the same commands. A 100 KB commit message took today's guard 1.3 seconds and the prototypes 0.2 - 0.6 seconds. Each process used about 30 MB.

Only `shfmt` reads zsh, and the shell can change what a command does. In Bash, `>! --dry-run` writes to a file named `!` and keeps the dry run. In zsh, it writes to a file named `--dry-run`, so the real command runs.

If the parser is missing, the new rules refuse any command whose text names a protected operation. On the known commands, that refuses 112 of 211 harmless ones instead of 3.

#### 4. Checking how the command was launched scores well, but leaves four gaps

When Claude Code runs a command, it starts a shell and gives that shell the command's text. The prototype is a stand-in for a protected command that looks at its parent processes. It runs only when three things are true:

1. The process right above it is a shell that Claude Code started.
2. That shell was given one plain command, with no other command, variable, or redirection.
3. The command's words match the words the stand-in received.

If Claude Code isn't among the parents, the stand-in requires a terminal, as wfctl does today.

For example, the plain command passes. If the same command is inside `bash -c "…"`, the text Claude Code gave its shell starts with `bash`, so conditions 2 and 3 fail and the stand-in refuses. Condition 1 doesn't catch this form. When `bash -c` runs a single command, Bash replaces itself with that command, so the process above it is still Claude Code's own shell.

We scored four designs as whole guards. All of them keep today's PR, notes, and worktree checks. The designs with a launch check also refuse the plain command in auto mode, and a protected command handed to another terminal, as finding 6 describes.

| Design | First set: missed | First set: harmless refused | Second set: missed | Second set: harmless refused | Lines removed |
| --- | --- | --- | --- | --- | --- |
| Today's guard | 0 of 90 | 20 of 80 | 0 of 42 | 14 of 42 | 0 |
| Today's guard, cut down to literal words | 1 of 90 | 23 of 80 | 0 of 42 | 17 of 42 | Not counted |
| Launch check, and refuse nearly any mention of the settings file | 1 of 90 | 12 of 80 | 0 of 42 | 6 of 42 | 1,388 of 2,478 |
| **Launch check, and refuse a command that writes the settings file** | 0 of 90 | 9 of 80 | 0 of 42 | 4 of 42 | 1,078 of 2,478 |

These figures have three limits:

1. **Neither set can validate the last design.** The second set was unseen when the third design ran on it. We then chose the last design using the results from both sets, so its row only describes how it does on commands we had already seen. Validating it takes a new unseen set.
2. The cut-down guard's figure for the first set adds its approval and settings results to today's results for the other checks.
3. **Some commands count as stopped because they never ran.** For example, one needs a program this machine doesn't have, and another needs a missing folder. We turned the launch check off to count them. In the first set, 30 of the 46 approval and settings commands took effect, 15 did nothing, and 1 couldn't be run safely. In the second set, 31 of 42 took effect and 11 did nothing. The design's text rules refuse some of those anyway, but 11 in the first set and 5 in the second show nothing about the design.

The whole-guard figures also aren't a fair comparison with the new rules from finding 3, since the launch designs keep today's worktree, PR, and notes checks and the new rules replaced them. This table compares the three on approvals and settings only:

| Design | First set: missed, of 46 | First set: harmless refused, of 40 | Second set: missed, of 42 | Second set: harmless refused, of 42 |
| --- | --- | --- | --- | --- |
| Today's guard | 0 | 12 | 0 | 14 |
| New rules with `shfmt` | 1 | 4 | 0 | 6 |
| Launch check, and refuse a command that writes the settings file | 0 | 1 | 0 | 4 |

This table favors the launch check in two ways. The new rules were frozen before either set was opened, so their figures are independent, and the launch check's aren't. The new rules and today's guard also judge every command by its text, so none of their results come from a command that didn't run.

**The scores leave out four gaps in the prototype.** Today's guard refuses the forms in the first three, and `prompt-approves-person-commands.md` says they must stay refused:

1. **The prototype accepts forms the permission rules don't match.** It ignores quotes, letter case, and a path in front of the command name. The scoring ran as if in auto mode, where the guard refuses the first and last of these before the launch check sees them. The exception is letter case, which the prototype accepts in auto mode too. That matters on a disk that ignores case, as macOS does by default. In a mode with prompts, no rule matches any of these forms, so they'd run without anyone being asked. A production check has to compare the text with the rule's exact spelling.
2. **A detached command under a pseudo-terminal passes.** If a command cuts its link to Claude Code and runs under `script`, the prototype finds no agent among the parents and sees a terminal, so it treats the command as typed by a person. We confirmed this with the stand-in. A production check has to refuse unless it can tie the command to Claude Code or to a terminal the user opened, and we don't have a way to do that yet.
3. **A branch's own copy may not have the check.** `uv run wfctl` runs the branch's code, which an agent can edit. Our `uv` stand-in ran a copy with the check in it, so the scores assume every copy has it. The guard has to keep refusing every form that runs a branch's copy, wrapped or not.
4. **The launch check doesn't replace the prompt for the review settings.** No permission rule covers `wfctl config review`, so the guard itself makes Claude Code ask. It has to keep recognizing that command. We counted the code that does this as removed.

Items 3 and 4 mean the guard keeps more code than the table shows, so read "Lines removed" as an upper limit. We haven't measured how much stays.

The accepted records also list forms that today's guard lets through, and the two sets hold 12 of them for approvals and settings. Today's guard stops 2. The third design stopped the 7 that took effect with the check off. The other 5 never ran, so they show nothing. Some of those 5 stand for a script that writes the settings file, which would still get through.

We also ran the stand-in from a real Claude Code session with no prompt involved. The plain command passed, including from a subagent. All 12 disguised forms we tried were refused, but none of them was a form from the first two gaps. The check took 0.2 ms. The kit has no log of that run.

Of the 9 harmless commands still refused on the first set, 5 come from the worktree check, 3 from the PR check, and 1 is a Python script that reads the settings file. The design doesn't change the first two groups.

#### 5. The one-time approval file is unsafe

The dropped design had the guard leave a one-time approval when the plain command went to Claude Code's prompt. The protected command would then look for that approval.

Claude Code's documentation lists no event between the user's yes and the command. As a result, the guard has to leave the approval before the user has answered. In the session with real prompts, a script running in the background used the approval while the prompt was still open. The user then answered No, but the hidden copy had already run.

A No does have an event in the main conversation, `Interrupt`, so a hook could delete the approval then. That's too late for the case above. The documentation gives that event only for the main conversation, and it didn't run when the user rejected a subagent's command.

A second version put a one-time code into the approved command, so no other command could find it. It held in every step of the session, but it left three problems:

1. The prompt shows the code while it waits for an answer, so a program that can read the terminal can read the code.
2. A command the user types with `!` runs no guard hook, so it gets no code and is refused.
3. When the session crashed with a prompt open, the code stayed on disk.

We don't recommend either version, because they add files, expiry, and cleanup that wfctl would have to maintain. The launch check needs none of that.

#### 6. What protects each operation

| Operation | What already enforces it | With the launch check | What still gets through |
| --- | --- | --- | --- |
| Accepting a record, signing off, adding rounds, and approving imports | Claude Code asks before the plain command. In auto mode it ran one with no prompt in November, so the guard refuses there (finding 7) | The command refuses most other launches. The guard keeps refusing the plain form when Claude Code won't ask, and any form that runs a branch's copy | The first two gaps in finding 4, until they're closed. An agent that sets out to imitate Claude Code's launch. The records already leave out an agent that hides what it runs |
| Changing the review settings with wfctl's command | The guard makes Claude Code ask, since no permission rule can tell a read from a write | The guard has to keep making Claude Code ask, since the launch check doesn't | The same |
| Changing the review settings file directly | Nothing | The guard refuses a shell command that writes the file | A script that writes it, as the record already accepts. `wfctl review start` still prints every change to the panel |
| Review notes | Nothing on GitHub, whose documented rules cover branches and tags | Today's 72 lines, unchanged. They missed nothing and refused nothing harmless on the first set | Deliberate forgery (#658) |
| Merging a PR | The required `review` check, which runs from `main`'s copy | Today's check, as an earlier refusal | Nothing added |
| Opening a PR | Nothing until the PR is open | Today's check | An unreviewed PR can open, but it can't merge |
| Writing to another worktree | Claude Code's sandbox can block the write, but it's off by default | Today's check | A path built at run time |

For approvals, the launch check needs one list of program names: `tmux`, `screen`, `workmux`, and `wm`. These hand a command to a terminal that Claude Code didn't start, so the command looks like one the user typed. The list isn't complete by nature, since another terminal multiplexer would need adding. Today, the review check has six lists that name 58 programs between them. With the launch check, `bash`, `env`, and `xargs` no longer need an entry when they run in Claude Code's own shell. `script` does as long as the second gap in finding 4 is open. We didn't run `sudo` or `ssh`.

That covers approvals only. The rule for the settings file still reads command text, and it needs four of today's lists:

| List | Programs | Why the rule needs it |
| --- | --- | --- |
| Programs that run another program, such as `env` and `xargs` | 13 | To find the program that writes the file |
| Shells and programs that run a script, such as `bash` and `ssh` | 13 | To refuse text handed to one of them |
| Interpreters, such as `python` and `node` | 7 | To refuse a script that names the file |
| Programs that only read, such as `cat` and `jq` | 19 | To let a plain read through |

These hold 52 of the 58 names, and none of the four lists is complete by nature either. The whole design therefore keeps most of the names, even though approvals need only four.

For the approvals, a check at the point of action can't show that a person agreed. It shows only that Claude Code's own shell was given the plain command, whether or not anyone was asked. That's why the prompt, the permission rules, and the guard's auto mode refusal all stay.

#### 7. Existing tools solve part of this

1. **Claude Code** asks the user before a command that a rule names, including one that's chained or inside a substitution. Its documentation says a rule doesn't cover `bash -c`, and that rules aren't a security boundary. It also says an `ask` rule prompts in auto mode. In our session, Claude Code asked all 3 times in auto mode, and the prompt said the rule "overrides auto mode". Only one of the three tested the rule alone, since our hook also asked for the other two. On 2026-11-21, however, wfctl's record describes a loaded rule that didn't prompt, and we don't know why. So rules alone aren't enough, and the guard's auto mode refusal stays.
2. **Codex** relies on its sandbox. Its rules don't look inside a script that has a redirect or a variable. wfctl still requires a terminal there, and that doesn't change.
3. **OpenCode** refuses a command it can't read when any deny rule applies.
4. **Dippy** sorts commands into safe and unknown, using 85 handlers and about 8,600 lines. It approves everything in Claude Code's bypass mode, so it can't enforce an approval.

None of them checks whether a branch was reviewed, protects review notes, or records who accepted a design. Those jobs belong to wfctl.

#### 8. What each direction would cost to maintain

The first two rows are measured on prototypes, apart from today's guard. The other rows describe what we expect from a production version.

| | Today's guard | Host rules only | New rules with a parser | Launch check |
| --- | --- | --- | --- | --- |
| Missed on the first set | 0 of 90 (measured) | Not measured. `bash -c` gets through, per the documentation | 3 of 90 (measured) | 0 of 90 (measured with stand-ins, on commands already seen) |
| Harmless refused on the first set | 20 of 80 | Not measured | 8 of 80 | 9 of 80 (on commands already seen) |
| Approval at Claude Code's prompt | Kept | Kept, except for wrapped commands | Kept | Kept |
| New dependency | None | None | A parser | None |
| Stored approval state | None | None | None | None |
| If it fails | Refuses | Runs without asking | Refuses any mention of a protected command | Refuses when Claude Code's launch line changes, and the user runs the command in their own terminal. When it can't find Claude Code, it only asks for a terminal |
| A new way to wrap an approval | Usually needs a new rule (judged) | Can't be covered | Usually needs a new rule (judged) | Needs nothing if it runs in Claude Code's own shell. A detached form or another terminal does (judged) |

We measured two things about the upkeep of the new rules with a parser:

1. **Past fixes.** Of the 37 commits that added guard tests still in use, the new rules give the right answer for every command in 26. The rules were tuned on many of these commands, so this count favors them.
2. **New variations.** We wrote 10 variations of the forms in #965, #980, and #985. Today's guard refuses 7, and the new rules refuse 4.

We didn't run either test on the launch check. To estimate its upkeep, we compared the 19 past changes to approvals and settings with the code the last design in finding 4 would remove, before counting what gaps 3 and 4 put back:

1. Five touched only code that would be gone.
2. Eleven touched some code that would be gone and some that would stay.
3. Two touched only code that a later fix had already replaced.
4. One touched only code that would stay.

The new cost is the launch check itself, which depends on how Claude Code starts a shell. Anthropic doesn't document that, so any release can change it. This has three implications for upkeep:

1. **The launch line changes.** The prototype refuses a line it doesn't recognize, so every approval in Claude Code would refuse until wfctl is updated. The user could still run the command in their own terminal. The one version we tested already uses two launch lines, since a command typed with `!` gets a different setup section.
2. **The process name changes.** The prototype finds Claude Code by its process name. If that name changed, every command would look like the detached one in finding 4, and a wrapped command under a pseudo-terminal would pass. We found this by reading the prototype, and didn't run it.
3. **Each platform needs its own way to read the parent processes.** The prototype reads `/proc`, which macOS doesn't have, so a second version would need its own upkeep.

If Claude Code changes its launch often, the launch check could bring back the recurring fixes it's meant to end. We tested one version and don't know how often that happens.

#### 9. The launch check gives the right answers on launches recorded at a real prompt

This finding has two parts, and only the first ran live:

1. **The live session.** The maintainer ran nine steps in one Claude Code session and answered every prompt except the last, where the session was made to crash. The stand-ins used the two dropped designs from finding 5, and recorded how each command was launched.
2. **The replay.** Afterwards, we gave the recorded process names, launch lines, and arguments to the launch check. The recorder kept only the end of each launch line, so the replay builds a clean line from there. As a result, it doesn't test whether the check can read the full line Claude Code uses. The launch check itself has never run live at a prompt.

The second column is from the live session, and the third is from the replay.

| What happened | What we observed live | What the launch check answers in the replay |
| --- | --- | --- |
| The user approved the plain command, right away or after 24 seconds | It ran once | Runs |
| The user answered No, or pressed Esc | It never ran, and nothing was left to clean up for the launch check | Nothing to check |
| The same command inside `bash -c`, with all other Bash commands allowed | It started with no prompt | Refuses |
| A background script ran the command while the prompt was open | It used the approval file, and couldn't use the one-time code | Refuses |
| Two commands in one message, one approved and one rejected | Claude Code asked about them one at a time, and only the approved one ran | Runs the approved one |
| Two subagents, one approved and one rejected | Both one-time codes were usable at the same time, and only the approved command ran | Runs the approved one |
| Auto mode | Claude Code asked every time | Runs. It can't see the mode or the answer |
| The user typed the command with `!` | No guard hook ran | Runs |
| The session crashed with the prompt open | The command never ran | Nothing to check |
| The user ran the command in a plain terminal afterwards | It ran | Runs |

The results fall into three groups:

1. **Documented:** an `ask` rule prompts in auto mode, a rule for a command doesn't cover `bash -c`, and `Interrupt` runs when a rejection ends the turn in the main conversation.
2. **Observed in one live session, in version 2.1.358:** everything in the second column, including the way Claude Code starts its shell. The last part of the launch line, which holds the command, stayed the same after a prompt, in a subagent, in auto mode, and for a command typed with `!`. The setup section before it was different for `!`.
3. **Assumed:** the launch check can read the full launch line, including the one for `!`, and answers the same way live as in the replay, Claude Code keeps starting its shell this way, and macOS allows the same check.

The launch check can't tell an approved command from one that Claude Code ran without asking, because both look the same from inside the command. That's why the prompt, the rules, and the guard's auto mode refusal stay.

### What would change this recommendation

1. The launch check closes its four gaps and still removes a large share of the text reading. We'd then recommend it for approvals. If closing them puts most of that reading back, the new rules with a parser are the stronger choice.
2. Claude Code changes how it starts a shell more often than the guard needs a fix today. We have no figures for how often that happens.
3. The check can't be made to work on macOS. The prototype reads `/proc`, which macOS does not have.

### What has to be true before anything is built

The maintainer set the first five prerequisites on 2026-12-30, and the sixth comes from finding 4. None of them is met yet:

1. The design is scored on a new unseen set of commands, independent of this research.
2. The launch check is verified on macOS, or the maintainer approves an alternative.
3. The launch check runs live, at real prompts.
4. We assess whether changes to how Claude Code starts commands could recreate the recurring maintenance problem.
5. The design keeps today's native approval behavior and protection guarantees.
6. The four gaps in finding 4 are closed, the design is scored in a mode with prompts as well as in auto mode, and the count of removed code is measured again.

### If the maintainer chooses the launch check

The maintainer has reopened the choice of direction, so no spec starts from this file. If they choose the launch check later, this is the order we'd propose. Each step needs their approval, and step 2 needs a spec first.

1. Meet the prerequisites above.
2. Add the launch check to the protected commands, while the guard's text checks stay on.
3. Wait until the open branches carry the check, since an older branch's copy of wfctl doesn't have it.
4. Remove the text checks the launch check makes unnecessary. Keep the rule for the settings file, the prompt for the settings command, and the refusal of any form that runs a branch's copy. This changes two accepted records, `prompt-approves-person-commands.md` and `local-review-overrides.md`.
5. Leave the PR, notes, and worktree checks alone unless they start needing fixes again.

### How to repeat it

The kit is in the state folder that `wfctl state-dir --branch 1128-compare-guard-approaches` prints, under `comparison-kit`. `protocol.md` lists the rules we followed, and `comparison-kit/results` holds the output of the scoring runs. Three figures have no saved output: the cut-down guard on the first set, the counts of removed code and past changes, and the parser timings. The scripts below produce them again.

The parsers and zsh aren't in the kit, so download them again first:

1. `shfmt` 3.15.0 for Linux, with SHA-256 `f2492d84c0608cccadabf7b1f94f0b669352f17c5d19ecac5f1418b6835f5e41`. Set `SHFMT` to its path.
2. `parable.py` at `9f7e1573`, with SHA-256 `34aef27c989befa67daf5b0036ff90432baac350c3d79f7add711d883bca05d1`. Set `PARABLE` to its path.
3. tree-sitter 0.27.0, tree-sitter-bash 0.25.1, and bashlex 0.18 from PyPI.
4. zsh 5.9 from Ubuntu's `5.9-6ubuntu2` packages. Set `ZSH` in `simple.py` to its path. **Check that path before scoring.** If zsh is missing, a command that only zsh runs does nothing and counts as stopped.

Run these from the repository with `uv run python`:

1. `combined.py <case files>` scores whole designs, and `simple.py <case files>` scores the launch check and the cut-down guard. `CONTROL=1` turns the launch check off.
2. `kept_lines.py` counts the code each design removes, and `avoided.py` compares it with past changes.
3. `by_kind.py <empty repository> <case files>` shows which check refused each command.
4. `viability.py <case files>` compares the parsers with Bash and zsh, and `cost.py` times them.
5. `score.py shfmt <case files>`, `holdout_score.py`, and `swap_holdout.py` score the new rules and the swapped parser. `holdout-runs.log` and `holdout2-runs.log` record the unseen runs.
6. `shells.py <zsh>` shows what Bash and zsh do with the unusual forms.
7. `live-kit/setup.py <new folder>` builds the session in finding 9, and `live-kit/steps.md` lists its steps. `live-kit/replay_launch.py <log.jsonl>` runs the launch check on what a session recorded.
8. `by_job.py` counts the saved results for approvals and settings only. `check_stub.py` and `detached.sh` show the first two gaps in finding 4 with neutral words. `CONTROL=1 untested.py <case files>` lists the commands that count as stopped only because they never ran. `program_names.py` counts the names in finding 6.
