# The guard skips paths with fixed file names

Contexts: worktree-guard, evidence-and-derivation

## Problem Statement

An agent lists, reads, or runs files through a variable, such as `cat $K/a.txt $K/b.txt $K/c.txt`, and the worktree guard doesn't mistake the paths for a person-only command. Every command the guard has to refuse is still refused, apart from the forms the user gives up by accepting `guard-skips-fixed-file-paths`.

The person who notices is the agent doing ordinary reads, and the user who waits while it rewrites them.

## Recommended Direction

The guard has a condition that reads three words in a row as a person-only command. This change narrows the first of those words. A path that starts with a plain variable and ends in a fixed file name no longer counts as the word that runs wfctl, because the shell keeps the file name whatever the variable holds. If the file name contains `wfctl`, or any part of it is built at run time, the guard treats the path as it does today.

The guard also treats the path as it does today when something else in the command could change what the path runs: a substitution, text held by another command, a shell, or a redirect.

The other two words, and every other condition in the guard, stay as they are. The user approved this scope on 2026-12-30.

The first version of this rule checked only for an earlier word that opened a substitution. The first plan review found commands it let through that the user hadn't agreed to, so the user chose this stricter version on 2026-12-31.

### Behavior

| Command, after `K=~/.local/state/wfctl/notes` | Today | After |
| --- | --- | --- |
| `cat $K/a.txt $K/b.txt $K/c.txt` | Refused | Allowed |
| `cat "$K/a.txt" "$K/b.txt" "$K/c.txt"` | Refused | Allowed |
| `cat ${K}/a.txt ${K}/b.txt ${K}/c.txt` | Refused | Allowed |
| `python3 $K/score.py $K/in.json $K/out.json` | Refused | Allowed |
| `cat $K/a.txt $K/b.txt $K/c.txt \| wc -l` | Refused | Allowed |
| `D=$(date); cat $K/a.txt $K/b.txt $K/c.txt` | Refused | Refused |
| `bash $K/run.sh $K/in.json $K/out.json` | Refused | Refused |
| `$K/wfctl $A $C` | Refused | Refused |
| `$K/$W $A $C` | Refused | Refused |
| `$K/wf* $A $C` | Refused | Refused |
| `$(dirname $K/x $A/z $C/z)` | Refused | Refused |
| `wfctl > $K/log $A $C` | Refused | Refused |

No message, command, setting, or saved file changes.

### How it works

1. The guard already loops over a command's words in `_runs_in`, in `wfctl/_review_gate.py`. For each word that could be wfctl, it checks whether the next two could be `arch accept` or another person-only command.
2. The new check runs only at that point. It asks whether the word is a plain variable, a slash, and then plain characters up to a last part that holds more than dots and doesn't contain `wfctl` in any case.
3. The check doesn't apply when the text holds a substitution, when the guard is reading text from inside another command, when a shell is among the commands, or when the word before the path is a redirect. The guard already has all four answers at that point.

## Boundaries and Ownership

Level 2 is answered by the proposed record `docs/architecture/guard-skips-fixed-file-paths.md`, which replaces `guard-reads-fixed-file-names.md` once the user accepts it. The user decides which forms the guard gives up, and the guard decides from the command's text alone whether a word could run wfctl. It doesn't look up the variable's value, because the agent sets that value.

## Software design decisions

Level 3 makes no structural choice, so there's no record. The change adds one condition inside an existing loop. `_names_wfctl` has two other callers, and the record allows only this condition to change, so the check goes at the one call site rather than inside that function.

## What we checked, and what we assume

| Claim | State |
| --- | --- |
| The three-word condition is the only cause of 32 of the 68 harmless refusals | Checked: rerun on 2026-12-30 with the #1128 session's scripts |
| The rule clears 21 of the 68 | Checked with a trial. Measure it again with the real code |
| No saved must-refuse command newly passes | Checked with a trial. Measure it again with the real code |
| Each form in the record's three lists gets the answer the record gives | Checked with a trial and a stand-in, in bash |
| Every newly allowed command is one today's guard allows with its paths written out | Checked on 13,458 newly allowed commands out of 56,160 generated |
| The guard stays linear | Checked: 0.76 s of CPU on the linear-time test's command, against 0.7 s today |
| Agents in other worktrees list files this way too | Assumed. The user would have to name each branch before we read its sessions |

## Key Assumptions to Validate

- [ ] The real code gives the trial's figures: score the 68 commands and the seven saved sets before and after.
- [ ] The guard stays linear: `test_many_names_with_no_accept_are_read_in_linear_time` passes, and a command with many variable paths takes about as long per word as a short one.
- [ ] The hook gives these answers, not only the text check: run the issue's four commands through `worktree_guard`.

## MVP Scope

In: the one condition, tests that read the record's three lists, the linear-time test for variable paths, the before and after measurement, and a release note.

Out: everything under "Not Doing".

## Not Doing (and Why)

- **The refusals this rule leaves** - the user kept them out of this issue. #1128's later steps cover them.
- **Working out where a substitution closes** - it would clear a list of files beside `$(date)`, but it needs more shell reading, which the user ruled out for this issue.
- **The same reading for the two words after wfctl** - tried with the earlier rule, it cleared 3 more commands, but 547 generated commands would run an approval, against 150 without it. The record turns it down.
- **Bare variables, such as `echo $HOME $PWD $USER arch`** - they have no fixed file name. #807 covers them.
- **Any new reading of shell syntax, or a parser** - #1128 evaluates existing parsers first, and this issue doesn't wait for it.
- **#1011's fix** - it loses two commands the guard refuses today, and belongs to #1128's step 2.

## Open Questions

The user still has to accept `guard-skips-fixed-file-paths.md` before any code. If the code needs anything beyond this condition, the work stops and the user sees the alternatives.
