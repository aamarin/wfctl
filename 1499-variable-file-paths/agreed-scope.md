The guard refuses commands that list three files through a variable

## Goal

An agent can list, read, or run files through a variable, such as `cat $K/a.txt $K/b.txt $K/c.txt`, and the worktree guard doesn't mistake the paths for a person-only command. Every command the guard has to refuse is still refused.

This is step 1 of #1128, which aims to halve the harmless commands the guard refuses.

## Context

The worktree guard refuses some harmless commands as if each one ran the person-only commands, such as `wfctl arch accept`. It happens when a command does two things:

1. It has three or more words in a row that hold a variable.
2. It mentions `wfctl` anywhere, which any path into wfctl's own state folder does.

The guard treats a word with a variable as one that could become `wfctl`, `arch`, or `accept` when the shell runs it. As a result, three file paths in a row look like the full command. However, when `K` holds a folder, `$K/a.txt` can only name a file called `a.txt`.

| Command | Today |
| --- | --- |
| `K=~/.local/state/wfctl/notes; cat $K/a.txt $K/b.txt $K/c.txt` | Refused |
| `K=~/.local/state/wfctl/notes; python3 $K/score.py $K/in.json $K/out.json` | Refused |
| `K=~/.local/state/wfctl/notes; cat $K/a.txt $K/b.txt` | Allowed |
| `K=~/notes; cat $K/a.txt $K/b.txt $K/c.txt` | Allowed |

This means an agent has to split or rewrite an ordinary read, and the refusal names commands it never ran. In the sessions on #1128's branch, the guard refused 70 of 1,193 shell calls. By our reading, 68 of the 70 were harmless, and narrowing this rule cleared 26 of the 68 in a trial.

## Visualization

No drawing: the table above shows which commands are refused, and the fix changes one condition.

## Scope

In scope:

1. Narrow the existing rule, so a path that starts with a variable and ends in a fixed file name doesn't count as the word that runs wfctl, unless the file name contains `wfctl`.
2. Measure the result on the 68 harmless refusals, and report how far #1128 still is from its target.

Out of scope:

1. New shell parsing heuristics or a broader shell parser. If the fix needs either one, the work stops, and the maintainer sees the alternatives first.
2. Bare variables in a row, such as `echo $HOME $PWD $USER arch`, which #807 describes.
3. The guard's other false refusals. #1128 lists the later steps they belong to.
4. How reviews are run and checked, including #1488.

Dependencies: none. #1128 stays open after this issue closes.

## Decisions and constraints

The maintainer approved narrowing this rule on 2026-12-30, up to an open PR. Merging needs a separate approval.

`docs/architecture/prompt-approves-person-commands.md` is the accepted record for this check. Everything under its "Must keep catching" heading stays refused. The change writes its threat model before any code, as `docs/architecture/security-change-needs-threat-model.md` requires. The threat model names what the narrower rule no longer refuses, including a variable that packs several words, and the maintainer decides whether to accept it.

Verified: the refusal needs both conditions in Context. We put commands of each kind through the guard at c8b2bc82, 2026-12-30.
Verified: a trial of this rule cleared 26 of the 68 harmless refusals. It let through none of the commands in our saved must-refuse sets that today's guard catches, and all the guard's tests passed, 2026-12-30.
Verified: the trial changed nothing on the three test sets a separate agent wrote for the earlier comparison, since none of them lists files this way, 2026-12-30.
Verified: the trial also allows some commands that today's guard refuses, when one variable packs several words of a person-only command. Today's guard already allows shorter commands of that kind, and the record's "Accepts" section lists names built from a variable, 2026-12-30.
Assumed: agents in other worktrees list files this way too. Not checked; a measurement that finds no such refusals would show it's wrong.

1. **Layouts.** The rule reads only the command's text, so it gives the same answer in the `main` checkout and in another worktree, and in attended and unattended sessions.
2. **Inputs.** The agent writes the command and can set any variable in it, so the rule can't rely on a variable's value.
3. **Failure.** A command the guard can't split into words is handled as it is today.
4. **The class.** The fix covers `$K/file` and `${K}/file`, quoted or not. A path whose last part holds a variable, a glob, or a substitution still counts as one that could run wfctl.

## Acceptance criteria

- [ ] The refused commands in the Context table are allowed, along with their quoted and `${K}` forms. Verified by tests committed before the fix.
- [ ] Every command under "Must keep catching" in `prompt-approves-person-commands.md` is still refused, and so are `W=wfctl; $W $A $C`, `K=/opt/wfctl/bin; $K/wfctl $A $C`, and every saved must-refuse command that today's guard catches. Verified by the guard tests and a before-and-after run on the saved sets.
- [ ] The guard's other checks give the same answers as before. Verified by the existing guard tests, with no expectation loosened, and a full `wfctl verify`.
- [ ] The PR reports how many of the same 68 harmless commands are refused before and after, and the gap left to #1128's target of 34 or fewer. Verified by reading the PR.
- [ ] The PR adds no shell parsing heuristic beyond the narrowed condition. Verified by the code review group and the maintainer.
- [ ] Should: the PR reports results from other worktrees if they're available, and says which figures are measured and which are estimated.

## References

- #1128: the overall goal, its target, and the later steps.
- #807: the same rule refusing bare variables in a row.
- #937: an earlier fix to this check. Part of it let real commands through and was reverted, which is why this issue changes only one condition.
- `docs/architecture/scans/1128-comparison.md`: the comparison of ways to build the guard.
