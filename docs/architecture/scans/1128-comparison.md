# Comparison scan for #1128

This is an `evaluation`, the kind of scan file written when a branch's result is research. It compares six ways the worktree guard could decide which commands to refuse, and asks whether each one lowers the recurring cost of maintaining the guard or only moves it. The coverage rows come from the maintainer's directive of 2026-12-30, which was written before any comparison ran. Nothing here changes wfctl, and the maintainer decides whether to build any of it.

An earlier evaluation of Parable, a Bash parser written in Python, is delivered separately as `1128-evaluation.md`. This file reuses its commands and doesn't repeat its results.

## Session 2026-12-30

- Verdict: satisfied
- Scope: today's guard, four shell parsers, two sets of rules, and a check inside the protected command. The commands came from the guard issues, the guard's own tests, and 170 unseen commands plus 9 accepted gaps written by an agent that hadn't read any prototype.
- Ran against: wfctl at `6b2d8414`, `shfmt` 3.15.0 (the command-line tool for mvdan/sh), tree-sitter-bash 0.25.1, bashlex 0.18, Parable `9f7e1573`, Bash 5.2, zsh 5.9, and Git 2.43.0, on a shared Linux machine with a load of 4 to 26.
- Safety: the protected commands were only parsed or passed to the guard as input. Checks in a real shell used a harmless stand-in program in an empty folder.
- Detail: the scripts, commands, and results are in the branch's state folder, under `comparison-kit`. "How to repeat it" lists the commands.

**We recommend moving the approval check into the protected commands, and no longer reading shell text to protect them.** When the user approves a command at Claude Code's prompt, the guard would leave a one-time approval for those exact arguments. The command would refuse to run for an agent that has no matching approval. In a prototype, this stopped all 15 wrapped forms we tried in Bash and zsh, without reading any command text. It didn't stop a command sent to a tmux session that was already running, so the guard would keep a short text check for tools that start a command outside the agent's own shell.

Beyond that short check, reading text would remain for two jobs: opening or merging a PR, and writing to another worktree. We don't recommend adopting a parser for those yet.

Before anything is built, one short session in Claude Code has to confirm how its prompt behaves. Finding 5 lists what to check.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Today's guard, as the baseline for every comparison | Resolved (finding 1) |
| B | Today's rules with a parser in place of the hand-written splitting | Resolved (finding 2) |
| C | Keeping both readers permanently | Resolved: dropped (finding 3) |
| D | A short list of safe programs instead of a growing list of dangerous forms | Resolved (finding 3) |
| E | A check at the point where each protected action takes effect | Resolved on paper for every operation (finding 4). Prototypes covered approvals and review notes (finding 5). Deferred: a run inside Claude Code |
| F | The combined design | Deferred: it's the recommendation, but its parts were tested separately, so it has no score on the shared commands |
| G | Parable, tree-sitter-bash, bashlex, and mvdan/sh | Resolved (finding 6) |
| H | Dippy, Claude Code, Codex, and OpenCode | Resolved from source and documentation (finding 7) |
| I | Upkeep: past fixes and new variations | Resolved, with the measured and estimated figures kept apart (finding 8) |
| J | #965, #980, #985, and real zsh behavior | Resolved (findings 6 and 8) |
| K | Speed, memory, and very large input | Resolved (finding 6) |
| N | A parser that is missing, fails, or times out | Resolved for a missing parser (finding 6). The prototype treats a failure or a one-second timeout the same way |
| O | The costs the directive lists for each approach | Resolved (finding 9) |
| L | Parable's own test inputs, run again with the new rules | Deferred: the earlier evaluation ran them for the parser, and they hold no protected command, so they can't change this result |
| M | A second person checking the labels on the unseen commands | Deferred: one agent labeled them. It listed the labels it was less sure of, and we settled how to count those before any run |

### Findings

#### 1. Today's guard refuses too much, and misses little

On the unseen commands, today's guard missed 0 of the 90 it should refuse. It refused 20 of the 80 harmless ones. Those included a search for a command's name, a comment on an issue, and a word count.

It also refused four of this session's own commands as approvals, and none of them ran one. Three only read, edited, or scored research files. In each case, the text held the tool's name near a `$` variable or named an approval inside a script.

#### 2. A parser alone doesn't reduce false refusals

We kept today's rules and replaced only the code that splits a command into words. The table uses `shfmt`.

| Commands | Today: missed | Swapped: missed | Today: harmless refused | Swapped: harmless refused |
| --- | --- | --- | --- | --- |
| Unseen | 0 of 90 | 0 of 90 | 20 of 80 | 22 of 80 |
| From the guard issues | 12 of 81 | 6 of 81 | 40 of 95 | 40 of 95 |
| From other issues | 7 of 29 | 10 of 29 | 24 of 29 | 21 of 29 |
| From the guard's tests | 8 of 338 | 24 of 338 | 4 of 116 | 4 of 116 |

The existing rules carry over well. Of the 1,345 different calls that the guard's tests make to the review check, 1,321 kept the same answer. We sorted the other 24 by reading them:

1. About 16 come from the reading. Half of those are zsh forms, and most of the rest are nested commands that our throwaway adapter didn't pass on.
2. About 8 come from rules that depend on how today's code splits text, or from tests that expect a harmless dry run to be refused.

These counts come from the second version of the adapter that feeds the parser's facts to today's rules. The first version failed on 84 calls because the rules read some words twice, and it missed 48. With the second version, Parable changed 63 answers and tree-sitter-bash changed 55. We didn't sort those.

The false refusals stay because the rules cause them, not the splitting. This means that replacing only the parser would cost a migration and leave the daily problem in place.

The worktree check gave the same answer on all 717 of its calls. That says little, because it finds most paths with its own text patterns and rarely uses the code we replaced.

#### 3. Better rules matter more than the choice of parser

We then wrote new rules around one idea. If a command mentions a protected operation, every program that receives that text must be on a short list of programs known only to read or store it. An unknown program keeps the refusal.

| Approach, on the unseen commands | Missed | Harmless refused |
| --- | --- | --- |
| Today's guard | 0 of 90 | 20 of 80 |
| Today's rules with a parser | 0 of 90 | 22 of 80 |
| New rules with `shfmt`, Parable, or tree-sitter-bash | 3 of 90 | 8 of 80 |
| Refuse when either today's guard or the new rules do | 0 of 90 | 20 of 80 |

Each row ran once on the unseen commands. The new rules were frozen by hash before that run, and the run is logged. The run with only the parser replaced came later and wasn't logged or hashed.

Four of the harmless commands had labels we'd marked as open to question before any run. Without them, today's guard refuses 17 of 76, and the new rules refuse 8 of 76.

All three parsers gave the same answer on every unseen command. The 3 misses each wrote to a protected place through a relative folder or a variable. Of the 8 false refusals, 3 were commands that copy or read from another worktree, and 2 were Python snippets that only print.

**Keeping both readers is dropped.** Refusing when either one refuses gives the same 20 false refusals as today, and leaves two readers to maintain.

The new rules are a real improvement, but they're still rules about text. They took two rounds of changes to reach these numbers on the known commands, and the unseen ones still found 11 wrong answers.

#### 4. Most protected operations can be checked where they take effect

| Operation | Who may do it | Where it takes effect | Can it be checked there? | What the guard still has to do | What remains |
| --- | --- | --- | --- | --- | --- |
| Accepting a record, so no design is approved without the user | The user, or the agent for its own records under auto-approve | wfctl writes the record's status and `Log` line | Yes, with a one-time approval (finding 5) | Recognize the plain command and leave the approval | An agent can edit the file by hand. The PR diff shows it |
| Signing off, adding rounds, and approving imports, so no unreviewed work passes CI | The user | wfctl writes a review note | Yes, the same way | The same | An agent that removes Claude Code's marker or writes its own approval gets through |
| Review notes, so CI reads only real reviews | wfctl | Git changes the notes ref | Yes, with a Git hook (finding 5) | Nothing for the usual forms | Turning Git's hooks off gets past it. #658 covers deliberate forgery |
| Changing the review settings, so an agent can't shrink its own review | The user | `wfctl review start` reads the settings file | Yes for the command. For the file, `review start` could ignore settings that wfctl didn't write. We didn't test that | Recognize the plain command | Deleting the file returns to the project's own settings |
| Merging a PR, so only reviewed work reaches `main` | The user | GitHub | Yes, already. The `review` check runs from `main`'s copy | An early, clearer refusal | None added |
| Opening a PR, so reviewers see only reviewed work | The agent, after the reviews | GitHub | No. The check runs once the PR is open | Today's check | An unreviewed PR can open, but can't merge |
| Writing to another worktree, so one session can't damage another's work | That worktree's own session | The file system | Only by the agent host's sandbox | Today's check | A path built at run time |

GitHub can't close the gap for notes. Its documented rules cover branches and tags, not notes refs, and the agent uses the maintainer's own token, so GitHub can't tell them apart.

#### 5. A one-time approval stopped the wrapped forms we tried, except through tmux

We tested this with a stand-in program, because the real commands are only for a person to run. The stand-in refuses when Claude Code's marker is in its environment and no approval matches its exact arguments.

| Forms tried | Bash | zsh |
| --- | --- | --- |
| Wrapped forms like the ones the guard must refuse today | 15 of 15 stopped | 15 of 15 stopped |
| Forms like the ones the accepted record lists as gaps, and like #965, #980, and #985 | 10 of 10 stopped | 9 of 10 stopped, and zsh never ran the other |
| Commands that only mention the stand-in | 0 of 4 refused | 0 of 4 refused |
| The plain command with a matching approval | Ran | Ran |
| Different arguments with the same approval | Stopped | Stopped |

The check depends on Claude Code's marker, `CLAUDECODE`, and some tools start a command without it. wfctl already requires a terminal when the marker is missing, so we tested the stand-in with that rule added:

| How the marker was lost | Result with the terminal rule |
| --- | --- |
| The environment was cleared, as `sudo` and `ssh` usually do | Stopped |
| The environment was cleared, and `script` supplied a terminal | Ran |
| The command was sent to a tmux session started without the marker | Ran |

We didn't run `sudo` or `ssh` themselves. An agent could use tmux without meaning to hide anything, so the guard should keep refusing a protected command that is passed to tmux, workmux, `script`, `sudo`, or `ssh`. That list would need upkeep, but it's much shorter than today's. Removing the marker on purpose also gets past the check. The accepted record already leaves out an agent that hides what it runs.

This also changes one statement in that record, `prompt-approves-person-commands.md`. It says wfctl can't determine whether the user approved a run. With the one-time approval, wfctl would know that the plain command went to the prompt.

For review notes, a Git hook refused all 8 ways of changing or pushing the ref that we tried. It allowed wfctl's own write, ordinary commits and pushes, and other notes. Pushing with `--no-verify` or turning hooks off got past it.

Four things have to be confirmed in a real Claude Code session before building this:

1. The approval is cleared when the user says no. The guard could clear any leftover approval each time it runs.
2. A command the user types with `!` still works, since the guard may not see it.
3. It works the same for a command that a subagent runs.
4. A branch with an older copy of wfctl doesn't have the check. Until those branches update, the guard has to keep refusing `uv run wfctl` for these commands.

The Git hook has one more question to settle, which is how it works in a project that already sets its own hooks folder.

#### 6. All three permissive parsers read well enough, and only one reads zsh

We compared each parser with Bash on whether 753 commands are valid.

| Parser | Disagreed with Bash | Middle time per decision | License | Distribution |
| --- | --- | --- | --- | --- |
| mvdan/sh, through `shfmt` | 6 | 4.3 ms, reading as Bash and as zsh | BSD-3-Clause | A separate program. Last change in December 2026, with 22 open issues. A PyPI package wraps it, with no build for musl Linux |
| Parable | 5 | 0.8 ms | MIT | One Python file to copy in. Last change in March 2026 |
| tree-sitter-bash | 8 | 0.3 ms | MIT | Compiled packages for macOS, Windows, and most Linux. Last change in September 2026, with 110 open issues. We found no `tree-sitter` build for musl Linux on ARM |
| bashlex | 78 | Not measured | GPLv3+ | Dropped, since its license rules it out and it rejects valid commands |

Today's guard has a middle time of 1.7 ms on the same commands. Each process used about 30 MB. A 100 KB commit message took today's guard 1.3 seconds and the prototypes 0.2 to 0.6 seconds. The machine's load was 4 during these timings.

If the parser is missing, the new rules refuse any command whose text names a protected operation. On the known commands, that refuses 112 of 211 harmless ones instead of 3, and misses 30 of 419 instead of 14. A missing parser would need its own message, since it would interrupt work often and still let some commands through.

zsh matters because it can change what a command does. In Bash, `>! --dry-run` writes to a file named `!` and keeps the dry run. In zsh, it writes to a file named `--dry-run`, so the real command runs. Only `shfmt` reads both shells. The check in finding 5 doesn't depend on the shell.

#### 7. Existing tools solve part of this

1. **Claude Code** asks the user before a command that a rule names, and its sandbox can block writes outside the working folder. Its documentation says that command rules aren't a security boundary. It also says an `ask` rule always prompts, but wfctl's record describes one that didn't in auto mode, so that needs a new test.
2. **Codex** relies on its sandbox. Its command rules don't look inside a script that has a redirect or a variable.
3. **OpenCode** refuses a command it can't read when any deny rule applies, which is the same choice as our new rules.
4. **Dippy** sorts commands into safe and unknown, using 85 handlers and about 8,600 lines. It approves everything in Claude Code's bypass mode and makes no decision when it fails, so it can't enforce an approval. We'd still have to write every rule that is specific to wfctl.

None of them checks whether a branch was reviewed, protects review notes, or records who accepted a design. Those jobs belong to wfctl.

#### 8. What each approach would cost to maintain

These figures were measured:

1. Since 2026-09-01, 41 commits have changed the two guard files. They added 4,476 lines and removed 596.
2. About 84% of the commands in the review check's tests, 890 of 1,058, are about approvals, settings, or review notes. A text pattern sorted them.
3. Of the 37 commits that added guard tests still in use, the new rules give the same answer as today's guard for every command in 26, apart from 8 commands where we think today's answer is wrong. The rules were tuned on many of these commands, so this count favors them. Of the other 11 commits, 2 differ only because we scored the rules as if Claude Code were in auto mode. The other 9 would need rule changes for 27 commands, mostly ones that run text a commit message had just stored.
4. For run 015 of #937, the new rules refuse 28 of 34. The other 6 pass a value to `cp` or `ls`, which never runs it, so letting them through is correct.
5. On #1154's 11 commands, today's guard misses all 11 and the new rules miss none. On the 29 harmless commands shared with #1245 and #1424, both refuse none. The rules were tuned on both groups.
6. We wrote 10 variations of the forms in #965, #980, and #985. Today's guard refuses 7, and the new rules refuse 4.

These are estimates:

| Approach | Past fixes | New ways to write a command | Code wfctl owns |
| --- | --- | --- | --- |
| Today's guard | Each needed its own change | Usually a new rule | About 2,480 lines of definitions in the review check |
| Today's rules with a parser | Fixes to splitting go away. Fixes to rules stay | Usually a new rule | Somewhat less, plus a parser to keep current |
| New rules with a parser | Most need nothing | A new harmless program needs one list entry. A new way to hide a write needs a rule | The prototype is about 400 lines and still uses today's tables, plus a parser to keep current |
| One-time approval | Those about wrapping an approval need nothing | Nothing, since the text isn't read | About 1,430 lines of definitions could go, and a small check and a Git hook are added |

We can't say how many review rounds or tokens this would save, because no approach has been through a review. The expected saving comes from removing the code that most of the guard's test commands exercise.

#### 9. The approaches side by side

| | Today's guard | New rules with a parser | One-time approval, with today's PR and worktree checks |
| --- | --- | --- | --- |
| Missed, on the unseen commands | 0 of 90 | 3 of 90 | Not measured |
| Commands built at run time | Some refused, some missed | Some refused, some missed | Stopped for approvals. The same as today for PRs and worktrees |
| Bash and zsh | Rules for each zsh form | Both only with `shfmt` | The same in both for approvals |
| If it fails | Refuses, and says to stop and ask | Refuses any mention of a protected command | The command refuses to run |
| New dependency | None | A parser | None. Git 2.28 or later for the hook |
| Risk in the change | None | Every rule is rewritten at once, or two readers run side by side | The new check is added before any text check is removed |
| Interruptions | 20 of 80 harmless unseen commands refused | 8 of 80 | 8 of 80 if the text checks for approvals, settings, and notes are removed. This is an estimate |

If we designed this today, we wouldn't build a general shell reader. We'd check each action where it takes effect, use the agent host's prompt as the evidence that a person agreed, and read command text only where neither can help.

### What each approach still gets wrong

1. **The recommendation** needs a short list of tools that start a command elsewhere, such as tmux. It doesn't stop an agent that hides the marker, writes its own approval, or turns off Git's hooks. It leaves today's false refusals for PR and worktree commands in place, which were 8 of 28 on the unseen commands. It doesn't cover the review settings file until `review start` checks who wrote it. In the unseen commands, 9 of the 13 that change the settings write that file directly.
2. **New rules with a parser**, the strongest alternative, missed 3 of 90 and still need upkeep. They'd be the better choice if the session in finding 5 shows that an approval can't be tied to Claude Code's prompt.
3. **Today's guard** has the fewest misses and the most false refusals, and it's the most expensive to keep.

### Proposed order of work

1. Confirm the four points in finding 5 in a real Claude Code session.
2. Add the one-time approval, the Git hook, and the check on the settings file, while the guard's text checks stay on.
3. Remove the text checks for approvals, settings, and notes. This changes accepted records, so the maintainer approves each change.
4. Watch the PR and worktree checks. If they keep needing fixes, use the safe-program rules with a parser there.

### How to repeat it

The kit is in the state folder that `wfctl state-dir --branch 1128-compare-guard-approaches` prints, under `comparison-kit`. The scripts look for the parsers in a `dl` folder beside the kit, and `protocol.md` lists the rules we followed. Run these from the repository with `uv run python`:

1. `viability.py <case files>` compares the parsers with Bash and zsh.
2. `replay.py <recorded calls> shfmt` replays the guard's tests with the splitting replaced, and `replay_control.py <recorded calls> none` replays them with nothing replaced.
3. `score.py shfmt <case files>` scores the new rules on the known commands.
4. `holdout_score.py` and `swap_holdout.py` score the unseen commands. `holdout-runs.log` records the main run.
5. `point.py <zsh>` tests the one-time approval and the Git hook with stand-ins, and `point2.py` tests what happens when the marker is lost.
6. `shells.py <zsh>` shows what Bash and zsh do with the unusual forms.
7. `history.py`, `reach.py`, `by_issue.py`, and `cost.py` produce the upkeep, code size, per-issue, and timing figures.
