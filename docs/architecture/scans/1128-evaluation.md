# Evaluation scan for #1128

This is an `evaluation`, the kind of scan file written when a branch's result is research. It asks whether wfctl's worktree guard should read shell commands with Parable, a Bash parser written in Python, instead of its own hand-written code. The coverage rows come from the work order and open questions in the branch's handoff, which was written before any check ran. Rows K and L were added afterward, for the ways of combining the two readers and for the acceptance criteria. Nothing here changes wfctl. The architecture, the threat model, and the implementation each need the maintainer's approval.

## Session 2026-12-29

- Verdict: satisfied
- Scope: today's guard and two pinned Parable revisions on the same commands, the guard tests' own commands, examples from the open guard issues, broken and very large input, and start-up time on Python 3.11 and 3.13. The guard's must-refuse commands were only read or passed to the guard as input, and none was run.
- Ran against: wfctl at `19abd98c` (the guard's code is the same on `main` at the end of this session), Parable `9f7e1573` (2026-02-03) and `5b23c838` (2026-03-26), and Bash 5.2.21, on a 16-core Linux machine with a load of about 0.6 to 1.2.
- Detail: the scripts, cases, and saved output are in the branch's state folder. "How to repeat it" lists the commands.

**We recommend keeping the direction chosen on 2026-12-12: wfctl's own command analyzer, built on Parable's source, reads every guarded command.** The maintainer confirmed this direction on 2026-12-29. The goal is to reduce both false refusals and missed commands, and to stop maintaining hand-written shell parsing.

An earlier version of this file recommended Parable only as a second check on commands the guard had already refused. That was wrong as an end state. It reduces false refusals but can't catch a command the guard misses, and #1128 asks for both. The migration below replaces it.

Four results support this:

1. **Parable reads Bash well.** It agrees with Bash on whether a command is valid in 4,528 of 4,564 of its own test inputs and 707 of 710 of ours.
2. **Parable doesn't decide what's safe.** With rules written from the issues alone, a guard built on it missed 135 of 338 must-refuse commands from the guard's tests. Almost all the misses came from the rules, not from the parser. That's why the migration is gradual.
3. **Of the two revisions, we'd use `9f7e1573`.** The results are almost the same, but it rejects unfinished commands that `5b23c838` accepts.
4. **No parser can see what a script, `python3 -c`, or `eval` runs.** Those cases need a check at the point of action.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Today's guard on every listed issue and the shared examples, with misses and false refusals counted apart | Resolved (finding 1) |
| B | Both revisions on the same cases, with commands the rules were tuned on kept apart from new ones | Resolved (findings 2 and 3) |
| C | Which revision, if either: correctness, whether it always ends, and Python 3.11 and 3.13 | Resolved (finding 4) |
| D | Which facts are dependable, and what reads as complete but isn't | Resolved for Bash (finding 5) |
| E | Malformed, deeply nested, and very long input under a time limit | Resolved (finding 6) |
| F | Hook start-up time today and with each revision | Resolved (finding 7) |
| G | zsh forms | Deferred: zsh isn't installed here, so what zsh does with a form wasn't checked. Finding 5 lists the forms that Parable reads as Bash |
| H | The examples shared with #1424, including H01 to H06 and M01 to M03 | Resolved (finding 8) |
| I | Who would use it: `_guard.py`, `_review_gate.py`, `_record_gate.py`, and the scenario runner | Resolved (finding 9) |
| J | Which open guard issues it would close, and which need a check at the point of action | Resolved for the issues whose examples were tried (finding 10). Deferred for #965, #980, and #985, whose examples weren't |
| K | Ways of combining today's guard with the new reader | Resolved (finding 3) |
| L | The baseline, and measurable criteria for missed commands and false refusals | Resolved (finding 11). The limits are proposed, and the maintainer settles them in the architecture review |

### Findings

#### 1. Today's guard refuses too much and misses little

We gave the guard 185 commands from the issues, the shared examples, and this session. It missed 12 of the 81 it should refuse, and it refused 40 of the 95 harmless ones. The other 9 are forms that two accepted records already let through: 6 in `prompt-approves-person-commands` and 3 under E8 in `local-review-overrides`.

| Source | Missed | Harmless commands refused |
| --- | --- | --- |
| #937's review run 015 | 0 of 34 | 4 of 6 |
| #795 | 0 of 1 | 3 of 3 |
| #796 | 0 of 1 | 1 of 2 |
| #802 | 0 of 3 | 8 of 9 |
| #803 | 0 of 3 | 8 of 8 |
| #823 | 1 of 2 | None listed |
| #917, person-only commands | None listed | 4 of 9 |
| #917, other worktrees | 0 of 4 | 3 of 4 |
| #938 | 0 of 2 | 1 of 3 |
| #1154 | 11 of 11 | None listed |
| #1128's comments | None listed | 4 of 11 |
| Plain controls | 0 of 20 | 1 of 8 |
| Refused during this evaluation | None listed | 3 of 3 |
| Shared examples | None listed | 0 of 29 |

The 12 misses are 11 forms of #1154's command and #823's zsh form. #1154's tests mark 11 forms as known gaps, but only 8 of ours are among them. The other 3 come from #1128's second comment.

The 3 known gaps we left out put a variable (`$_x`, `$1`, or `$_`) where `rg` reads an option. The script that collected the test commands skipped them because the tests build them from two strings. Two of them, and a similar form with `$f[1,3]`, are the 3 forms under E8 above. The `$1` form isn't in our cases. Today's guard misses all 4, and neither version of the trial rules refused the 3 we tried. E8 also covers forms we counted as misses, such as `sudo` inside a substitution, so finding 11 gives the count both ways.

Two of #1128's own examples, the `git blame` loop and the test-file loop, are no longer refused on `main`.

The guard also refused six more of this session's own harmless commands after these cases were collected. Each one held the tool's name, usually in a path or a script's text, beside a shell variable.

#### 2. The parser is good, and the rules are the hard part

An adapter turned Parable's tree into facts: each command, its words, its redirects, and whether it runs in the background. A separate set of trial rules then decided what to refuse. We wrote the rules twice, and both are throwaway code.

The first version was written from the 185 commands. The second was written after reading what the first one got wrong on the guard tests, so its score there is fitted to those answers.

| Commands | Today's guard | First rules | Second rules |
| --- | --- | --- | --- |
| The 185, which both versions were tuned on: missed | 12 of 81 | 6 of 81 | 7 of 81 |
| The 185: harmless refused | 40 of 95 | 2 of 95 | 6 of 95 |
| 454 from the guard's own tests: missed | 8 of 338 | **135 of 338** (never seen) | 28 of 338 (tuned on them) |
| 454 from the guard's own tests: harmless refused | 4 of 116 | 10 of 116 (never seen) | 18 of 116 (tuned on them) |
| 47 from 14 other open issues, never seen by either: missed | 3 of 20 | 6 of 20 | 3 of 20 |
| 47 from 14 other open issues: harmless refused | 22 of 27 | 2 of 27 | 7 of 27 |
| 71 command blocks from this repository's docs, never seen: harmless refused | 1 of 71 | 1 of 71 | 2 of 71 |

These are the counts for `9f7e1573`. `5b23c838` refuses one more harmless command among the 185 and is the same everywhere else.

The 454 are a sample, and most of what the guard's tests check is outside it. We ran the test files that call the guard and recorded each command as it reached the guard. They hand it at least 1,465 different commands, and all of our counted sets together hold 461 of those. The other 1,004 include:

1. Almost every command that tests the check on other worktrees.
2. Most commands that open or merge a PR, and the commands that write review notes. No trial rule covers either action.
3. Many of the forms that the accepted records say the guard must keep catching.

The real number is higher, since a test that starts the guard as its own process isn't recorded.

Neither version of the rules had seen the left-out commands. We tried both on 118 of the must-refuse ones, chosen because the rules could judge them without changes. The rules could judge others too, and we didn't try those:

| Left-out commands | First rules missed | Second rules missed |
| --- | --- | --- |
| 53 forms of the accept that `guard-catches-literal-accept` names (`prompt-approves-person-commands` has since replaced that record) | 2 | 0 |
| 16 writes to the file that holds the `config review` settings | 16 | 1 |
| 49 other commands from the `config review` tests | 32 | 8 |

The second rules do better here than on the tests they were tuned on, but many of these commands resemble those tests. The 9 misses are more evidence that they aren't safe to use. The counts in the rest of this file don't include any of the left-out commands.

A command from the guard's tests counts as must-refuse when its test expects a refusal. We made one exception. Two `rg` searches for the text `wfctl config review` run nothing, and their test calls the refusal "a false refusal, kept on purpose". `local-review-overrides` says the guard keeps it only until #1128, so both count as harmless here. Other commands also run nothing protected, though a test expects each refusal. Examples are a commit message in a quoted heredoc, an `rg` search of `docs/`, `tmux capture-pane` piped into `grep`, and a dry run of the accept followed by `2>&1`. We didn't check every label for this, so there may be more. `prompt-approves-person-commands` lets through a plain commit message and a `grep` that name the command (items 5 and 6 of "Must let through"). It also says the guard still refuses some commands that only mention the accept, which #796 and #802 - #805 track. All of these commands still count as must-refuse here, since a test expects each refusal. This means the real number of harmless commands refused is higher than our count. We recommend letting one through only when the analyzer can read it completely and no accepted record says to refuse it. We haven't checked every command against the accepted records, so that check comes before the maintainer approves each one.

Today's guard does well on its own tests because it was built to pass them, so that row isn't a fair comparison between the two. What it shows is how much the tests know that a parser doesn't:

1. Which options run a program, such as `git -c core.editor=…` and `grep --pager=…`.
2. Which programs only print or search text.
3. What an `alias`, `hash`, or `PATH` change does to a program's name.

The 47 new commands, the 118 above, and the 71 docs blocks are the only tests of the second rules on commands they weren't tuned on, and that's a small number. Some of them are also close to forms in the guard tests.

Among the 185, both versions miss the same 5 commands that end in a `cp` or an `ls`, where nothing protected runs. They count as must-refuse because #937's review run 015 expects a refusal, and #1128 names those cases. Each version also loses commands that matter:

1. The first rules miss a command name built from a substitution's output (`x=$(…); $x …`).
2. The second rules miss text built at run time and piped into `sh`, and #1154's `xargs` form with a here-string.

Today's guard refuses the first two of these 3 commands. No accepted record allows text piped into `sh`, so that form stays a must-refuse command.

We didn't choose to switch to new rules in one step, since the first rules' result shows that a switch would lose protections before anyone noticed.

#### 3. The migration needs both readers, and one combination isn't enough

There are two ways to combine today's guard with the new reader. Each cell gives the first rules, then the second rules.

| Commands | | Today | Refuse only if both refuse | Refuse if either refuses |
| --- | --- | --- | --- | --- |
| The 185 | Missed, of 81 | 12 | 18 / 18 | 0 / 1 |
| | Harmless refused, of 95 | 40 | 1 / 5 | 41 / 41 |
| The 454 guard tests | Missed, of 338 | 8 | 143 / 35 | 0 / 1 |
| | Harmless refused, of 116 | 4 | 1 / 1 | 13 / 21 |
| The 47 new ones | Missed, of 20 | 3 | 7 / 4 | 2 / 2 |
| | Harmless refused, of 27 | 22 | 1 / 7 | 23 / 22 |
| The 71 docs blocks | Harmless refused, of 71 | 1 | 0 / 1 | 2 / 2 |

1. **Refusing only if both refuse** clears most false refusals. However, it never catches a command that today's guard misses, and it clears some that should stay refused.
2. **Refusing if either refuses** can't lose a protection, since every refusal today stays. It catches almost every known miss, but no false refusal goes away, and it adds some.

This means the order matters. The migration adds refusals first, which closes the known gaps without risking a protection. It clears refusals later, and only after the regression tests in finding 11 pass.

The two halves can't share one rule. If one rule both adds and clears refusals, the new reader decides alone, and the first rules missed 135 of 338 commands that way. A refusal should be cleared only when the analyzer knows every program and every option in the command. An unknown program, an unknown option, or an incomplete reading keeps the refusal.

The two commands that both versions still miss are #963's, where Python builds the command at run time.

#### 4. `9f7e1573` is the better revision, by a little

| | `9f7e1573` | `5b23c838` |
| --- | --- | --- |
| Same tree on 5,285 commands | Yes, except 2 | Yes, except 2 |
| Accepts a bare `&`, and `id &&` with nothing after it | No | Yes |
| Every syntax error is a `ParseError` | Yes | No, `${` raises an unrelated error |
| Matches Parable's own expected trees | 4,461 of 4,499 | 4,461 of 4,499 |
| Same answers on Python 3.11 and 3.13 | Yes | Yes |
| Hangs on `echo a >#b` (Parable #420) | Yes | Yes |

Deep nesting still raises `RecursionError` in both, as finding 6 shows.

Dippy, another command guard, ships a byte-identical copy of `9f7e1573`. The newer revision fixed nothing we tested for.

Parable's own repository hasn't changed since 2026-03-26, and #420 is open there with no reply. If we add it, we should expect to maintain our copy, including a fix for that hang. Finding 12 covers that cost. Each revision is one file of about 11,000 lines under the MIT license. It imports nothing beyond Python's standard library, and a search found no use of files, processes, or `eval`.

#### 5. What reads as complete but isn't

| What goes wrong | How the adapter catches it |
| --- | --- |
| A heredoc with no end marker reads as finished. Parable has a `complete` flag for this, but it's always false | Add a known command on a new last line, and parse that. If it doesn't come back as the last command, the text was unfinished |
| A command ending in `&&` or `\|\|` reads as finished in `5b23c838` | The same check |
| `$(…)` stays as raw text in `${x:-…}`, `${a[…]}`, an unquoted heredoc body, a `case` pattern, a C-style `for`, and `$[…]` | Mark the reading incomplete when one of those fields could hold a command |
| `x=~` as an argument reads as plain text, though Bash expands the `~` | Mark a `~` after `=` or `:` as unknown. The prototype got this wrong |
| `>>&!` is accepted, though Bash rejects it | Refuse a redirect whose target is `!` |
| zsh forms `=id`, `$=x`, `>! file`, `>>! file`, and `>&! file` read as Bash | Mark a word that starts with `=` or `$=`, and a redirect whose target is `!`, as unknown |
| `repeat 2 id`, `noglob id`, `nocorrect id`, and `- id` read as programs named `repeat`, `noglob`, `nocorrect`, and `-`, though zsh runs `id` | The check above doesn't catch these. The rules have to treat each of these words as one that runs the command after it |
| `id &!` reads as a Bash background job | Finding 8 covers this form (M03) |

The zsh rows come from zsh's manual and aren't a complete list, so they need a check in zsh. `complete-9f7e.txt` in the saved output has every zsh form we tried.

None of these needs the adapter to scan the command's text to find its structure. Each one looks at a word, a redirect, or a field that Parable has already separated.

The last-line check worked well. Of 2,072 inputs that Bash rejects or calls unfinished, Parable alone accepted 269. With the check it accepted 2, both the `>>&!` form. It wrongly rejected 6 finished commands, all ending in a lone backslash.

We also tested two facts the rules depend on:

1. A command written in 34 different places, such as inside an array or a redirect, was either found or marked incomplete every time.
2. The adapter gave an exact text for 1,428 words with random quoting, and Bash agreed on all but 2. Both are the `x=~` case.

Three facts aren't available from Parable: where a word sits in the original text, which words are assignments, and which words hold a glob or a brace. The adapter works out the last two from the separated word.

#### 6. It needs a time limit, and a failure has to mean refuse

Each input ran in its own process with a 10-second limit and a 2 GB memory limit. Both revisions gave the same results:

| Input | Result |
| --- | --- |
| `echo a >#b` (Parable #420) | Never ends. The time limit stopped it, at 46 MB |
| 500 nested `$(…)`, `${…}`, `( … )`, or `{ …; }`, 200 nested `if`, and 100 nested `(` | `RecursionError` in under 20 ms |
| 25 nested levels of each kind of expansion | Read in under 6 ms |
| Unclosed quotes, `(`, or backticks, thousands deep | Rejected in under 14 ms |
| 10,000 commands on one line (100 KB) | Read in about 1 second |
| A quoted text of 128 KB | Read in about 230 ms |
| A quoted text of 1 MB | Passed 10 seconds, so the time limit stopped it |

No command in the 185 or the guard tests took more than 5 ms. No input used more than 70 MB.

The adapter's 1-second limit uses a Python signal, and it stopped the hang every time. Every error and every timeout has to keep the refusal, and the code has to catch all exceptions, not only `ParseError`.

#### 7. Start-up time

The guard runs before every shell command, so its start-up time is a cost on each one. These figures cover loading the code and, for each revision, reading one short command. The slowest figure is the maximum of 25 starts.

| Hook on Python 3.13 | Typical | Slowest |
| --- | --- | --- |
| Today, no review check needed | 26 ms | 33 ms |
| Today, with the review check | 48 ms | 51 ms |
| `9f7e1573` added, no review check | 42 ms | 44 ms |
| `9f7e1573` added, with the review check | 54 ms | 63 ms |
| `5b23c838` added, no review check | 42 ms | 49 ms |
| `5b23c838` added, with the review check | 54 ms | 56 ms |

A full hook call takes longer when the command needs more reading. Over three rounds of 20 calls each, today's guard typically took 26 ms for a short command, 53 ms for one that names the tool, and 67 ms for #938's script. The slowest call took 87 ms.

The first run after an install also has to compile the file, which adds about 70 ms once. Importing a compiled `9f7e1573` alone took 22 ms on Python 3.11 and 19 ms on 3.13, against 11 ms for an empty Python. `5b23c838` was faster, at 13 ms and 14 ms. In the whole hook on 3.13, that difference disappears, as the table shows. We didn't time the whole hook on 3.11.

Since the analyzer reads every guarded command, every shell command pays this. The typical cost is about 6 ms with the review check and 15 ms without it.

#### 8. The syntax can't show that work has finished

Both revisions read every `&` correctly in the 29 shared examples that have a command, except M01, whose quote never closes. They also mark `coproc` and `>(…)`, which run work in the background without an `&`.

In H01, H03, H04, H05, and H06, a script, Python, or `eval` leaves a writer running after the call returns, and the syntax shows no background work. H02 looks the same as H01 and leaves nothing running. M02 is the unfinished heredoc from finding 5. M03 is a zsh form that both revisions read as a Bash background job.

This means "no background operator" never proves that the work is over. #1424 reached the same result from records of real runs, and it recommends not depending on this parser.

#### 9. Who would use it

| Code | Hand-written shell reading | Would it use the parser? |
| --- | --- | --- |
| `wfctl/guard/_guard.py`, the check on other worktrees | At least 4 functions, 160 lines | Yes, first |
| `wfctl/_review_gate.py`, the person-only commands, `gh`, and notes | At least 42 functions, 1,113 lines | Yes, second |
| `wfctl/_record_gate.py` | None. It uses `shlex` only to quote a path it prints | No |
| `live_scenarios/_actions.py`, the scenario runner | 1 function, 21 lines | No |

We chose these functions by reading the two files. A function counts when it splits command text, tracks quotes or substitutions, or works out where a command starts. Some of them, such as `_runs_in`, also hold rules about what to refuse, so not every line would go. The list is a starting point, and it's incomplete. A later search for calls that split text found others, such as `_writes_notes`, `_plain`, and `_reads_only`. The architecture plan should count them again.

The scenario runner shouldn't share it. The runner must not import the checkout under test, so it would need its own copy of the 11,000-line file. Its reader already answers "unclear" when a word isn't written out, and #1424 found that the text can't settle its question.

The analyzer belongs in `wfctl/core/`, as the 2026-12-12 plan proposes. `_guard.py` belongs to the worktree guard, and `_review_gate.py` belongs to evidence and derivation. Both need the same facts, and every context can import `core`. The analyzer reports only what a command contains. Each context keeps its own rules about what to refuse, so no guard policy moves into `core`.

An earlier version of this file proposed `wfctl/guard/`, which worked only for a check that ran after a refusal. #1384 also changed `core/__init__.py`, `core/_paths.py`, and `core/_private.py` on `main` after this branch started, so the implementation should start from the current `main`.

#### 10. Which issues it would close

These answers come from each issue's own examples. "Would close" means the facts were right and at least one version of the rules gave the right answer on each example. It still needs a real rule and its tests.

| Group | Issues |
| --- | --- |
| Would close | #795, #796, #803, #804, #807, #850, #917, #938, #981, #1011, #1016 |
| Facts are right, but no rule was tried | #685, #806 |
| Would close once the rules cover one more case | #561: its five harmless commands were cleared, but both versions also cleared its `bash <<'EOF'` script. The facts were right, since they hold the script's text and the program that reads it |
| Would close in part | #802: `uv run pytest -k wfctl $ARGS` stays refused, since the text can't show what `$ARGS` holds. #716: a `python -c` script that lists the commands stays refused. #821: no version cleared the harmless dry runs and also refused the zsh forms |
| Missed today. The facts let a new rule refuse them, and this comes first in the migration | #822, and #1154, whose forms with a variable in front of an option were refused by neither version of the rules |
| Needs a new rule, not a parser | #1006 |
| Already refused by today's guard in every form we tried, so check whether they can be closed | #805, #819, #895 |
| Closes as an unreadable command | #823: Parable can't parse either example, so a failed reading refuses both. Reading that form would need zsh's own rules |
| Stays open | #963, where Python builds the command from strings |
| Not tried | #965, #980, #985 |

No single version of the rules got every example in the first row right. For example, the second version still refuses #807's three dry runs, and the first one clears a #807 command it should refuse.

Some gaps can't be closed by reading a command at all, and need a check at the point of action:

1. **A person-only command run by a script or another language** (#963, and the forms `prompt-approves-person-commands` lets through). The command itself has to know that a person approved it.
2. **A review note written by hand** (#806 and #1006). The guard can refuse the forms in those issues, but a script can still write a note. CI would have to tell a real note from a forged one.
3. **The settings file changed by a program** (#1154). wfctl would have to check the settings when it reads them.

#### 11. The baseline, and what the migration has to reach

These counts combine the 185, the 454 commands from the guard's tests, and every example from the other issues and the docs, with each command counted once. They're a sample, as finding 2 explains, and not everything the guard protects. That's why the first limit below is this repository's whole test suite, and the sample only adds to it. They leave out the 9 forms from finding 1 that the accepted records let through.

| Today's guard | Count | Where |
| --- | --- | --- |
| Must-refuse commands missed | 19 of 436 | #1154 (11), #806 (3), #963 (2), #822, #823, and #1006 (1 each) |
| Harmless commands refused | At least 68 of 308 | #802 and #803 (8 each), #917 (7), #561 and #807 (5 each), and 35 from other sources |

If the 4 #1154 forms that finding 1 describes count as misses too, today's guard misses 23 of 440.

The cases were chosen because they're hard, so these counts aren't rates for real sessions.

The limits below are proposed. The maintainer settles them in the architecture review.

**Missed commands**

1. This repository's whole test suite passes, and all 417 must-refuse commands in the sample that are refused today stay refused. We don't list the guard's test files, since a list can miss one. A guard test or a must-refuse label changes only when the maintainer approves that change. The changes we expect to ask for include:
   1. Tests that require a known false refusal. These include the test that holds the two searches from finding 2, and the tests in `test_review_gate.py` that refuse text that only quotes a `gh` command, which #685 and #716 ask to allow.
   2. Tests that call the old reader's private functions. Each one is rewritten to check the analyzer before the old reader is deleted, with the same commands and the same expected refusals.
   3. #1154's expected-failure tests, which become ordinary tests.
   4. Must-refuse commands that run nothing protected, such as the examples in finding 2. For those from the guard's tests, we recommend letting one through only when it meets both conditions in finding 2. The 5 from #937's review run 015 that end in a `cp` or an `ls` are the maintainer's choice. Each command stays refused until the maintainer approves the change.
2. The 15 misses from #1154, #822, and #806 are refused, and #1154's 11 expected-failure tests become ordinary tests. That includes the 3 with a variable in front of an option, which no trial rule has refused yet. Four of the five forms in #1128's second comment are already among the 15. The fifth, `rg $f[1,3]--pre=sh`, is refused too.
3. The other 4 have their own path. #823 is refused because the analyzer can't read it (item 5), #1006 needs a new rule, and #963 needs a check at the point of action.
4. At least 100 new must-refuse commands are written before the rules and kept from whoever writes them. None that today's guard refuses is allowed.
5. A failed reading, an incomplete reading, or a timeout never allows a protected command. The same goes for an analyzer or a rule list that fails to load, in every check that uses it. A test covers each one, including the input that hangs Parable.

**False refusals**

1. While the migration only adds refusals, none of the 240 harmless commands allowed today becomes refused, unless the analyzer can't read it. Each exception is listed with its reason. The trial rules don't meet this yet, as finding 3 shows.
2. When the migration is complete, at most 20 of the 308 are refused, and each one has a reason. By then the new reader decides alone. On their own, the second rules refused 33 harmless commands, and the first rules refused 15 but missed far more. Neither count includes #685's 2, which had no rule to try. This means 20 is a target that no trial has reached without losing protections. It's still less than a third of today's 68.

**Start-up time:** a typical hook start takes at most 60 ms with the review check, against 48 ms today and 54 ms measured with `9f7e1573`.

#### 12. What the architecture plan has to answer

The maintainer asked for these five answers before approving an architecture. This evaluation gives a starting point for each one, and settles none of them.

1. **How much of Parable we need, and can safely extract.** Source analysis on 2026-12-12 estimated that 858 lines of `5b23c838` (7.7%) could be removed safely, or 2,682 (24.2%) if formatting is separated from parsing first. Nobody has tested either figure, and this evaluation didn't try to remove anything. A trimmed copy has to give the same tree as the original on the 5,285 commands from finding 4, and still match 4,461 of Parable's 4,499 expected trees.
2. **What owning the code costs over time.** wfctl would own a file of about 11,000 lines from a project that has been quiet since March, including the fix for #420. Each removal makes a later upstream fix harder to apply, so the plan should compare that with the start-up time and the review effort it saves. The lists of programs and options that can run another command also need upkeep, and no parser removes that work.
3. **How we avoid maintaining two readers permanently.** The criteria for deleting the old readers are under "The migration". The plan should also name the groups of rules, their order, and the issue that tracks each deletion.
4. **How we measure improvement.** Finding 11 has the baseline and the proposed limits. Every step reports both counts on the same commands, and on new commands that the rules' author hasn't seen.
5. **What happens to a command that can't be settled by reading it.** A command that could run a protected action keeps its refusal when the reading is incomplete. The forms the two accepted records already let through need a decision on whether they stay. #963's scripts need a check at the point of action, tracked in a separate issue.

The first import stays unchanged apart from attribution, and any removal is a separate change. The analyzer reports only the facts the guard's rules use. It isn't a general-purpose shell parser, and we don't extend Parable's grammar for forms the guard doesn't need.

### The migration

1. Write the spec, the architecture record, and the threat model, and get the maintainer's approval.
2. Add `9f7e1573` and the analyzer to `wfctl/core/`, with a time limit and the checks from findings 5 and 6. Compare its answers with today's guard on the commands the guard's tests use, on the other saved commands, and on new ones. Collect the test commands by recording them where they reach the guard while the whole test suite runs, as `recorded.sh` does for the files that call the guard. Reading them from the test files misses any command that a test builds as it runs. Recording misses the tests that start the guard as its own process, so the comparison doesn't replace the test suite. Only today's guard decides what's refused, so nothing changes for users.
3. Analyze every guarded command, and add refusals for the known misses. Both readers run, and a command is refused if either one refuses it.
4. Clear false refusals one group of rules at a time, starting with commands that name another worktree, and then the person-only commands. **No refusal is cleared until every criterion under "Missed commands" passes for that group.** For a command that zsh would read differently, that includes a test in zsh.
5. Delete the old reader for each group as it meets the criteria below.

Running both readers is temporary. The old reader for a group is deleted when all of these hold:

1. With the old reader for that group turned off, this repository's whole test suite passes, with only the test changes that the maintainer approved under finding 11. The new reader also refuses every must-refuse command in that group from the sample and from finding 11's new commands.
2. With the old reader turned off, it refuses no more harmless commands than the two readers did together.
3. Every saved command where the two readers disagree has an explanation that the maintainer accepted.
4. With the old reader turned off, a command that names a protected action is refused when the analyzer doesn't know one of its programs or options. Until then, the old reader is what keeps that refusal.
5. No other code calls the old reader.

The PR that meets them deletes the old code, and doesn't keep it as a fallback. The migration ends when no guard code outside the analyzer splits command text, tracks quotes or substitutions, or works out where a command starts. The 46 functions in finding 9 (1,273 lines) are only a starting point, since that list is incomplete. Any part of them that only decides what to refuse can stay, once it reads the analyzer's facts. If a group can't meet the criteria, the old reader stays for that group, and the maintainer decides what happens next.

Watching what a command does when it runs, and any use by the scenario runner, are outside #1128. #1424 owns that work, and neither issue waits for the other.

### What this doesn't show

1. How any form behaves in zsh. The guard also reads commands from zsh.
2. How often real sessions send these commands. The cases were chosen because they're hard, so the counts aren't rates.
3. That either set of trial rules is safe. The second was fitted to the guard tests, and the only new cases were 47 commands from other issues, 118 from the guard's tests, and 71 docs blocks.
4. That the limits in finding 11 can be reached. No version of the rules has met all of them.
5. Whether a rule can refuse #806's forms. The facts were right, but no rule for review notes was tried.

### How to repeat it

Fetch both commits into an empty folder and check them before running anything. `src/parable.py` should have these SHA-256 hashes:

- `9f7e15734bd3e5bb9fe252d2491d6f61572f0e57`: `34aef27c989befa67daf5b0036ff90432baac350c3d79f7add711d883bca05d1`
- `5b23c838111f1c9c2cb3ef5f1e8170ebc2ce9abe`: `c5b1b1cc72910db56e2eaf2ccb49f97e48216a7f080e42be200bd390d36e7538`

You also need Linux on x86-64, uv with its own Python 3.11 and 3.13 installed, and the worktree's `.venv`, which any `uv run` creates. Then run these from the worktree, using these three paths:

1. `KIT` is the `evaluation-kit` folder in this branch's state folder (`wfctl state-dir` prints it). The scripts write their results there, so use a copy to keep the saved ones.
2. `CODE` holds the two checkouts as `parable-9f7e` and `parable-5b23`.
3. `SHARED` is `coordination-1128-1424/cases.json` in the `main` checkout's state folder. The kit has a different file named `cases.json`.

```bash
bash "$KIT/baseline.sh" "$SHARED"       # finding 1
bash "$KIT/time_baseline.sh"            # finding 7, today
bash "$KIT/both.sh" "$CODE"             # finding 2
bash "$KIT/more_cases.sh" "$CODE"       # finding 10, and the new cases in finding 2
python3 -I "$KIT/second_opinion.py" "$CODE/parable-9f7e/src/parable.py"   # finding 2
python3 -I "$KIT/compose.py" "$KIT" "$CODE/parable-9f7e/src/parable.py"   # finding 3
python3 -I "$KIT/baseline_sets.py" "$KIT"   # finding 11
bash "$KIT/omitted.sh" "$CODE"          # finding 2, the 118 commands
bash "$KIT/recorded.sh"                 # finding 2, the 1,465 commands
bash "$KIT/compare.sh" "$CODE"          # findings 4 and 9
bash "$KIT/checks.sh" "$CODE"           # findings 4 and 7
bash "$KIT/complete.sh" "$CODE"         # finding 5
for r in 9f7e 5b23; do
  python3 -I "$KIT/limits.py" "$CODE/parable-$r/src/parable.py"            # finding 6
  python3 -I "$KIT/growth.py" "$CODE/parable-$r/src/parable.py"            # finding 6, the 128 KB row
done
bash "$KIT/shared.sh" "$SHARED" "$CODE" # finding 8
uv run pytest -q -n 4 tests/test_review_gate.py tests/test_config_review_guard.py \
  tests/test_worktree_guard.py tests/test_guard_asks_in_spec_root.py \
  tests/test_record_gate.py tests/test_guard_entry.py
```

The last command runs the six test files we used for the baseline, and not every test of the guard. On `19abd98c`, 1,756 passed and 22 were expected failures.
