# Why #1499 stopped, and what #1128 and #1418 can use from it

> **Correction, 2027-01-01.** The maintainer [narrowed #1418](https://github.com/aamarin/wfctl/issues/1418#issuecomment-8286391902) after this was written, so it no longer replaces the guard's approval rules. #1537 holds that question, and it's deferred. This means the figures below for step 4 (20, 9, 22, and 11 of 68) describe work that nobody has planned. The measurements and the test forms still apply, and #1128 still tracks the harmless refusals.

The maintainer stopped #1499 on 2026-12-31, before any code was written. The worktree guard is unchanged. #1499 tried to let an agent list files through a variable, as in `cat $K/a.txt $K/b.txt $K/c.txt`, without the guard mistaking the paths for an approval command.

The plan review ran twice, and each time it found a way for the new rule to let an approval command through without asking the maintainer. The maintainer had already agreed that a second gap would stop the work.

## What we tried

Both versions changed one condition in the guard's check for the approval commands.

| Version | Harmless commands still refused, of 68 | What the review found |
| --- | --- | --- |
| Today's guard | 68 | |
| First rule: a path with a fixed file name can't be `wfctl` | 42 | It let through a path inside a substitution that holds an earlier command, and a redirect to a path under a variable (PR-001, PR-009). |
| Stricter rule: the same, unless something else in the command could change what the path runs | 47 | It let through a redirect written against the word before it, such as `arch> $K/log` (PR-011). It also missed some ways to start a shell, such as `sudo -u me bash` and `setsid sh` (PR-012). |

PR-011 has a small fix that we tried only in the trial code. Using the guard's own `_skips_next_word` function in place of `_REDIRECT.match` refuses all four forms we found, and the count stays at 47. PR-012 has no fix, since each form would need its own rule.

The two versions failed for the same reason. The guard has to recognize every way the shell can change what a path does, and each review found one more. The first rule needed a list of exceptions, and the stricter rule needed a longer one.

## What it means for #1128

#1128 aims for at most 34 of the 68 harmless commands still refused. #1499 was its first step, and its improvement won't be delivered. The first and third rows are measured in trials. The rows for later steps are projections, since those steps aren't built. The maintainer paused the remaining guard changes on 2026-12-31. #1128 then rechecked the projections for steps 2 and 4 and confirmed them, and [its comment](https://github.com/aamarin/wfctl/issues/1128#issuecomment-8259935249) lists what they assume.

| What ships | Still refused, of 68 | With #1499's stricter rule |
| --- | --- | --- |
| Nothing | 68 | 47 |
| Step 2, reads of the spec folder (projected) | 58 | 36 |
| A shell parser in place of the guard's word splitting | 64 | 43 |
| Step 4, the approval and settings commands refuse on their own (projected) | 20 | 20 |
| Steps 2 and 4 (projected) | 9 | 9 |

1. **Step 4 is projected to meet the target on its own.** The approval check is the first cause of 48 of the 68 refusals.
2. **Step 2 isn't.** It's projected to leave 58, which is 24 over the target.
3. **#1499 would have added nothing once step 4 ships.** The projection is 20 with it or without it.

Step 3, on opening and merging PRs, wasn't measured on its own.

## What it means for #1418

#1418 designs how a person approves a protected action directly. Step 4 depends on it.

1. **By these projections, #1128's target now depends on #1418.** Before this, step 2 with #1499's first rule was expected to reach 31.
2. **The approval command has to refuse on its own, however it's launched.** Two attempts to read the command's text more precisely each missed a form. Today's guard already lets some forms through, too. For every form we gave up, it allows a simpler version.
3. **The figure of 20 assumes that changing the review settings is covered too.** #1418's scope doesn't list that action yet. A comment there from #1128 already asks for it. #1128's recheck projects 22 for approvals alone, or 11 with step 2, which still meets the target of 34.
4. **The guard's approval check stays until the replacement works.** The three saved sets hold 188 commands that must be refused. If the approval and settings checks went first, 101 that today's guard refuses would pass. Today's guard already misses 6, so 107 of the 188 would pass in total.

The forms below can test #1418's design. Each one runs the command in a different way, and the command should refuse all of them when nobody has approved it.

## Test forms

Run these only with a stand-in for `wfctl`, never the real command.

1. **22 forms that reach or could reach an approval,** E1 - E22 in `records/guard-skips-fixed-file-paths.md`. E1 - E14 are refused today. E15 - E22 are refused today, and the stricter rule would have allowed them.
2. **6 harmless forms** that the guard should let through, L1 - L6 in the same file.
3. **8 simpler forms that today's guard allows,** in `design-checks/nested/check_new.py`.
4. **4 forms from PR-011 and 5 from PR-012,** in `design-checks/nested/check_r2.py`. All four from PR-011 reached a stand-in in bash. The PR-012 forms were only given to the guard, and weren't run.
5. **46 pairs of a form and a simpler version,** in `design-checks/nested/probe_new.py`.
6. **Generated commands.** `exposure.py` makes 26,448 and runs the newly allowed ones with a stand-in. `invariant.py` makes 56,160 and only reads them.

## A slow check in today's code

PR-013 found that the guard's `_word` function rereads the command for each path once a long list is allowed. A list of 100 paths takes about 0.01 s of CPU, 1,000 takes 0.8 s, and 2,000 takes 3.3 s. We measured it with the stricter rule on.

Today's guard has the same problem. We timed it on 2026-12-31, and 2,000 full paths in this worktree take about 17 s of CPU. 100 paths take under 0.1 s, so ordinary commands aren't affected. `research.md` section R6 has the figures. The maintainer decided on 2026-12-31 that it needs no issue of its own for now.

## Limits

1. The 68 commands come from one branch, and we chose both rules after reading them. The figures don't predict other branches.
2. The forms ran in bash on Linux only, not in zsh or on macOS.
3. The fix for PR-011 was checked on the 68 commands and three of the seven saved sets, not all seven.
4. The 68 commands and the saved sets come from private sessions, so they aren't here. `research.md` section R5 says where they are on the maintainer's machine.

## What's in this folder

| Path | What it holds |
| --- | --- |
| `spec.md`, `design.md`, `plan.md`, `research.md` | The stricter rule as planned |
| `test-plan.md`, `testing-review.md` | The planned tests, and their review |
| `plan-review.md`, `scans/plan-review.md`, `findings/` | Both reviews. The 11 findings from the second one stay open, since the work stopped. |
| `records/` | Copies of both architecture records and their drawings, from commit f134ba17. The first is retired and the second is rejected, and neither is on `main`. |
| `design-checks/nested/` | The scripts for the stricter rule |
| `design-checks/strict/`, and the scripts directly in `design-checks/` | The scripts for the earlier versions. Some need paths that no longer exist. |

No version of this rule should be built from these files without a new decision from the maintainer.
