# Shell parser evaluation for #1128

This is an `evaluation`, the kind of scan file written when a branch's result is research. It asks whether the worktree guard should use an established shell parser instead of its own parsing code. The coverage rows are the six evaluation items and the three document criteria in #1128, which were set before any check ran. Nothing here changes wfctl. Adopting a parser or adding a dependency needs the maintainer's approval.

It builds on `1128-comparison.md` and repeats a measurement only where that file had a gap.

## Session 2026-12-31

- Verdict: satisfied
- Scope: four ways to use a parser, each with `shfmt`, Parable, and tree-sitter-bash, and the planned changes with no parser.
- Commands: the 68 harmless commands the guard refused on this branch, three sets written by agents that hadn't seen the guard, and the older saved sets. They were only parsed or passed to the guard as input, and none was run.
- Ran against: the guard at `238b04d7`, whose code matches the baseline at `c8b2bc82`, `shfmt` 3.15.0, Parable `9f7e1573`, and tree-sitter-bash 0.25.1. #1499's rules are trial copies. The maintainer stopped that issue on 2026-12-31, before any code was written.
- Detail: the scripts and results are in the branch's state folder, under `parser-kit` and `sequencing-1418`.

**We recommend not adopting a parser now.** A parser fixes how the guard reads a command, but the guard's rules cause most of the false refusals. With any of the three parsers and today's rules, the guard still refuses 64 of the 68 harmless commands. The maintainer agreed on 2026-12-31 to [adopt no parser for now](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259729325).

**Moving approvals and review settings to where they take effect helps more, and needs no parser.** The guard would then refuse 20 of the 68, and up to 1,388 lines of its code could go. Too little hand-written parsing would be left to justify a parser. If only approvals moved, it would refuse 22. The target is 34 or fewer. These are projections of the best case, and finding 5 lists what they depend on.

**The guard's approval rules have to stay until that replacement works.** The three unseen sets hold 188 commands that must be refused. Today's guard misses 6 of them. Without its approval and settings checks, it would miss 107.

**If approvals can't move, we recommend `shfmt` with new rules.** That design refuses 30 of the 68. It also lets through 15 saved commands that today's guard refuses, so it isn't ready to build.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| 1 | Which responsibilities still need to read shell commands after #1418 and #900 | Resolved (finding 1) |
| 2 | Which responsibilities can stop reading shell commands | Resolved (finding 1), but it depends on designs that aren't accepted |
| 3 | Parable, tree-sitter-bash, and `shfmt` on what's left | Resolved (findings 3 and 4) |
| 4 | Problems caused by parsing, apart from the ones caused by the rules | Resolved (finding 2) |
| 5 | Correctness, false refusals, missed protections, upkeep, license, portability, startup, and integration | Resolved (findings 3 and 4). None was run on macOS |
| 6 | How much parsing code each option removes | Resolved as upper limits (finding 5) |
| 7 | Where each responsibility belongs | Resolved (finding 1) |
| 8 | A recommendation for the parsing that's still needed | Resolved (finding 6) |
| 9 | A justification for the custom parsing we keep | Resolved (finding 6) |
| 10 | Validation of the `shfmt` design on commands nobody has seen | Deferred: we chose the design after seeing every set, so it needs a new one |

### Findings

#### 1. Most responsibilities can move to where the action takes effect

"Only its own code" counts the lines no other responsibility uses.

| Responsibility | Where it belongs | What has to happen first | What the guard still reads | Only its own code |
| --- | --- | --- | --- | --- |
| Approvals, such as accepting a record or signing off | Where the action takes effect | #1418 designs how each command refuses to run without a person, and #1425 builds it | Any form that runs a branch's own copy of wfctl, unless #1418 covers that too | 467 lines |
| Review settings | Where the action takes effect | #1418, whose scope the maintainer extended to this on 2026-12-31, decides how a person approves an override. The review also has to check that approval, since a script can write the file directly | The same | 450 lines |
| Opening a PR | Where the action takes effect | #900: wfctl opens PRs and checks the reviews itself | Raw `gh` calls, which it always refuses | 431 lines, shared with merging |
| Merging a PR | Where the action takes effect. GitHub's required `review` check already does this | #900, for the earlier refusal | The same raw `gh` calls | Shared with opening |
| Review notes | wfctl's own rules, until CI can tell a note wfctl wrote from a forged one (#658) | Nothing | Git commands that write notes. This check caused none of the 68 refusals | 72 lines |
| Another worktree | Partly the operating system. In the earlier trial, a write limit stopped 12 of 12 file writes and 0 of 2 changes through the shared `.git` folder | No issue plans this | The paths a command names, and whether it writes to them | 287 lines |
| Git commands in the spec folder | wfctl's own rules | Nothing | One plain git command | 182 lines |

This means the worktree check is the main job that keeps reading shell commands. None of these moves is approved. #1418 is still a design issue. It names the guard rules that could go, and removing them is left to #1128.

Today's guard isn't complete either. It misses 6 of the 56 must-refuse commands in the third unseen set: 2 that write to another worktree, 2 that write review notes, 1 that opens a PR, and 1 approval. It misses none in the first two sets. The other findings count only what a design newly misses, on top of these.

#### 2. The rules cause most false refusals, not the parsing

We replaced only the code that splits a command into words, and kept today's rules.

| Design | Harmless refused, of 68 | Newly missed, of the 188 unseen |
| --- | --- | --- |
| Today's guard | 68 | - |
| Today's rules with `shfmt`, Parable, or tree-sitter-bash | 64 | 0, or 1 with tree-sitter-bash |
| Today's guard with #1499's first rule (stopped) | 42 | 0 |
| #1499's first rule and any of the three parsers (stopped) | 38 | 0, or 1 with tree-sitter-bash |
| Today's guard with #1499's stricter rule (stopped) | 47 | 0 |
| #1499's stricter rule and any of the three parsers (stopped) | 43 | 0, or 1 with tree-sitter-bash |

"Newly missed" counts commands that have to be refused, which today's guard refuses and the design allows. The 188 are the must-refuse commands in the three unseen sets.

**The #1499 rows are trial results that nobody will ship.** #1499 tried to narrow the rule that mistakes a file path for a command. Its first plan review found approval commands that got past the first rule. The stricter rule refuses those, but the second review found others that get past it, so the maintainer stopped the issue. [Its closeout](https://github.com/aamarin/wfctl/blob/1a9a5c0d3e99498aa121fca2a7c2d05c510b314f/1499-variable-file-paths/closeout.md) has the details. We scored the stricter rule with a fix for one of the second review's findings.

The saved commands didn't show this. Both rules newly miss 0 of the 188, yet both let through approvals that today's guard refuses. A 0 in these tables doesn't show that a design is safe.

A parser clears 4 commands, with either rule or neither. The other 64 are refused because of what a rule concludes from words the guard already splits correctly. For example, the guard treats a file path in a variable as a possible command, and it treats the shared spec folder as another agent's worktree.

Swapping the parser also isn't a safe drop-in. Of the guard's 1,833 tests, 35 fail with `shfmt`, 43 with tree-sitter-bash, and 63 with Parable. We didn't sort those failures into real gaps and differences in our test adapters.

#### 3. New rules on a parser reach the target, but lose protection

The trial rules come from the earlier comparison, unchanged. They were frozen before the 68 commands were put together, though 2 of the 68 had been saved by then. This result is close to independent of them. The mixed design uses the trial rules for everything except other worktrees, where it keeps today's check.

| Design | Harmless refused, of 68 | Newly missed with `shfmt`, of 636 | With tree-sitter-bash | With Parable |
| --- | --- | --- | --- | --- |
| Trial rules | 22 | 21 | 36 | 59 |
| Mixed design | 30 | 15 | 31 | 54 |

The 636 are every saved must-refuse command, which includes the 188. #1128 requires the newly missed number to be 0. As #1499 showed, a design can still miss commands that no set holds, so these counts are a minimum.

Three things explain most of the misses:

1. **The trial rules don't follow relative paths or variables into another worktree.** This accounts for 6 of the 7 misses in the three unseen sets, and today's check catches all 6. That's why the mixed design keeps it.
2. **Parable and tree-sitter-bash don't read zsh.** They miss forms such as `>&! --dry-run`, where zsh writes to a file named `--dry-run` and runs the real command. `shfmt` reads zsh and catches them.
3. **Parable doesn't say which characters were quoted.** Our adapter had to guess, and most of the misses that only Parable has come from that.

Not every miss is dangerous. At least 5 of the 15 with `shfmt` are searches, a commit message, and dry runs that change nothing, and the guard's tests expect a refusal anyway. We haven't sorted the other 10, so treat them as real. Sorting them can wait until someone reconsiders this design.

#### 4. `shfmt` is the strongest of the three parsers

| | `shfmt` (mvdan/sh) | tree-sitter-bash | Parable |
| --- | --- | --- | --- |
| Disagreed with Bash, of 753 commands | 6 | 8 | 5 |
| Reads zsh | Yes | No | No |
| Newly missed in the mixed design | 15 | 31 | 54 |
| Time to start and read one command as Bash, on top of Python | 2 ms | 29 ms | 9 ms |
| Latest release or change | 3.15.0, December 2026 | 0.25.1, December 2025, with changes since | March 2026 |
| License | BSD-3-Clause | MIT | MIT |
| How wfctl would ship it | A separate program. A PyPI package wraps it, with no build for musl Linux | Two compiled packages | One file of about 11,000 lines, copied in |
| Code to connect it | 128 lines | 164 lines | 207 lines |

Startup matters because the guard starts a new process for every shell command it checks. The machine was busy when we timed this, so compare the parsers with each other rather than relying on the exact figures. The design with `shfmt` starts it twice for a harmless command, once as Bash and once as zsh. The earlier comparison measured 4.3 ms for both. The row on disagreements with Bash also comes from that comparison.

`shfmt` has one real cost. It's a program outside Python, so the guard has to refuse when it's missing. In the earlier test, a missing parser made the rules refuse 112 of 211 harmless commands.

#### 5. Moving approvals and review settings removes nearly as much code as new rules, and adds none to the guard

The two guard modules hold 3,153 lines of definitions. These counts are upper limits, since we traced which code each design uses and didn't build any of them.

The table counts harmless refusals in two sets. The 68 are all commands today's guard refuses, so they can't show what an option would newly refuse. The 236 harmless commands in the three unseen sets can, and today's guard refuses 65 of them. Agents wrote those sets to test the guard, so they aren't an everyday mix.

| Option | Removes at most | Adds | Harmless refused, of 68 | Harmless refused, of the 236 unseen | Newly missed by the guard, of the 188 unseen |
| --- | --- | --- | --- | --- | --- |
| Replace only the word splitting with `shfmt` | 201 lines | 79 lines of shared code and 128 to connect it | 64 | 66 | 0 |
| Mixed design with `shfmt` | 1,619 lines | 556 lines and a dependency | 30 | 35 | 1 |
| Approvals enforce themselves | 467 lines that nothing else uses, plus shared code we didn't count | Nothing in the guard. We don't know what #1425's replacement will cost | 22 | 30 | 76 |
| Approvals and settings enforce themselves | 1,388 lines | The same | 20 | 27 | 101 |
| The same, and the guard recognizes reads of the spec folder | 1,388 lines | Not designed | 9, estimated | 27, estimated | 101 |
| Approvals enforce themselves, and the guard refuses any command that names one | Not counted | One rule | 25 | 77 | 1 |
| The same, and settings enforce themselves | Not counted | One rule | 23 | 74 | 26 |

The last five rows are the best case. They depend on four things:

1. #1425 builds what #1418 designs, and it's shown to replace the protection for every command in the last column. Until then, removing those checks isn't safe. Of the 101, the commands themselves can refuse 85. The other 16 change the review settings file directly instead of through a wfctl command, so the review has to ignore a change nobody approved.
2. The replacement covers every way of starting an approval, including a branch's own copy of wfctl. If it doesn't cover that copy, the guard keeps that check. Fewer than 1,388 lines can go, and the commands can refuse fewer than 85.
3. Protection from mistakes is enough. #1418 doesn't stop an agent that forges an approval on purpose, and neither does today's guard. #658 covers forged review records.
4. In the first three of these rows, the guard no longer has to refuse the two commands it was right to refuse on this branch, since the commands themselves would.

All five meet the target of 34. The rule that refuses any command naming an approval would keep some protection while the replacement is built, but nobody has designed or reviewed it. With approvals moved, it refuses 77 of the 236 unseen harmless commands, more than today's guard does. Today's guard lets 13 of those 77 through, such as a commit message or a search that names an approval. `prompt-approves-person-commands.md` requires the guard to allow commit messages and searches like these. The 1 newly missed is also a minimum, since the rule matches only plain spellings.

After approvals and settings move, 149 lines of hand-written splitting are left for the worktree and spec folder checks. Connecting `shfmt` takes 207 lines, so a parser would add code at that point instead of removing it. #900 could cut up to 433 more lines.

#### 6. What we recommend for the parsing that's left

1. **Design #1418 first.** Approvals are the only responsibility whose move can reach the target. If every other check were removed, the guard would still refuse 48 of the 68. The maintainer approved this order on 2026-12-31. The design has to say how each action refuses without an approval, which text rules can go, and what refuses a branch's own copy of wfctl.
2. **Change nothing else in the guard until that design is accepted.** That includes the spec folder step, which an estimate puts at 58 on its own. Its trial newly misses 0 of the 188, but it breaks 12 existing tests.
3. **Don't build either #1499 rule.** Each attempt to read the command's text more precisely let approvals through.
4. **Add no custom parsing in the meantime.** We keep the parsing the guard has today only because each check still depends on it. The justification ends for each responsibility once its action enforces itself and that's shown to work.
5. **Come back to `shfmt` in two cases.** The first is that #1418 is rejected, or keeps the text rules. The second is that the worktree check starts needing parsing fixes again. In both cases, the design needs new rules, no newly missed commands, and a new unseen set.

We didn't choose Parable because it can't read zsh or report quoting, and it would add about 11,000 lines for wfctl to carry. We didn't choose tree-sitter-bash because it can't read zsh and takes the longest to start.

### Limits

1. The 68 commands come from one branch that works on the guard itself, and the labels are our own reading. Other worktrees could look different.
2. We chose the mixed design after seeing its results, so no set validates it.
3. We didn't run anything on macOS.
4. Only the figures for today's guard are measured on code that ships. Every other design's figures come from a trial or a projection.
5. The missed counts cover only the commands in the saved sets, so 0 doesn't show that a design is safe.

### What would change this recommendation

1. The maintainer decides that approvals stay as text checks in the guard.
2. Refusals measured in other worktrees turn out to come from parsing rather than from the rules.
3. A design for #1418 still needs the guard to recognize every way of writing an approval.

### How to repeat it

The kit is in the state folder that `wfctl state-dir --branch 1128-compare-guard-approaches` prints, under `parser-kit`. Set it up first:

1. Download `shfmt` and `parable.py`, and check their hashes, as `1128-comparison.md` describes. Set `SHFMT` and `PARABLE` to their paths.
2. Create a Python 3.11 environment with this repository, tree-sitter 0.27.0, and tree-sitter-bash 0.25.1. Set `KIT_PYTHON` to its `python`.
3. For `run_guard_tests.sh` only, install the same two packages under Python 3.13, and set `KIT_SITE` to that environment's `site-packages` folder.

Two more inputs come from this machine. `mixed.py` reads four of its seven sets from the state folder of `1128-shell-analyzer-evaluation`. The scripts also list this repository's worktrees, so a figure can change when a worktree is added or removed.

Run these from the repository:

1. `run_options.sh` scores each design with each parser, and `run_steps.sh` scores the planned changes with no parser. Both use #1499's first rule, and `run_strict.sh` repeats them with the stricter one. `sequencing-1418/independent.py`, beside the kit, scores each check removed on its own, `backstop.py` scores the rule in finding 5 that refuses any command naming an approval, `missed.py` counts what each of those options newly misses and how many unseen harmless commands it refuses, and `names.py` counts the harmless commands that name an approval.
2. `mixed.py <reader>` scores the mixed design and counts newly missed commands. `new_misses.py <reader>` lists the older ones.
3. `run_guard_tests.sh` runs the guard's tests with each parser.
4. `lines.py` counts the code each design removes and adds.
5. `startup.py` times each parser from a new process.
6. `comparison-kit/write_limit.py` runs the write limit trial in finding 1. It's in the same state folder.

The tree-sitter-bash adapter in this kit has one fix over the earlier one, which dropped variable names. That changed its result with #1499's first rule from 64 to 38. The 64 has no saved output.
