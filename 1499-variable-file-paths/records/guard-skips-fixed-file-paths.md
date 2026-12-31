---
status: rejected
diagram: data-flow
governs: worktree-guard, evidence-and-derivation
supersedes: guard-reads-fixed-file-names
---

# The guard skips paths with fixed file names

## Decision

The worktree guard no longer treats a path as the word that runs wfctl when the
path starts with a variable and ends in a fixed file name, such as `$K/a.txt`.
It still does when the file name contains `wfctl`, when any part of the file
name is built at run time, or when something else in the command could change
what the path runs.

Four things in a command could do that, and the guard keeps its current answer
for each one:

1. The text holds a substitution, such as `$(...)`.
2. The path is in text that another command holds, such as the inside of a
   substitution or a quoted script.
3. The command also runs a shell, such as `sh` or `eval`.
4. The path is the target of a redirect.

The guard already works out the first three for its other checks, and the fourth
uses its existing pattern for a redirect. This changes one condition in the
check for the person-only commands (`wfctl arch accept`, `wfctl review
sign-off`, `wfctl review authorize`, and `wfctl arch approve-imports`), and adds
no other reading of the shell.

It also narrows a sentence in `prompt-approves-person-commands.md`, which says
the guard "keeps refusing every other form it catches today". The guard now lets
through the forms under "Accepts" below. Everything else in that record still
applies.

## Boundary

![The guard skips a fixed file path and still refuses a word that could be wfctl](drawings/guard-skips-fixed-file-paths-data-flow.svg)

Every arrow is a command the agent sends, and the agent waits for the guard's
answer. The red edge is a command the guard refuses. The bottom row is what this
decision gives up.

## Context

An agent often sets a variable to a folder and then lists the files in it, as in
`cat $K/a.txt $K/b.txt $K/c.txt`. The guard refuses that command when it also
mentions `wfctl` anywhere, which any path into wfctl's own state folder does.

The guard can't see a variable's value, so it treats a word with a variable as
one that could become `wfctl`, `arch`, or `accept`. Three such words in a row
look like the full command. However, if `K` holds a folder, `$K/a.txt` can only
run a file called `a.txt`.

This means an agent has to rewrite an ordinary read, and the refusal names
commands it never ran. On #1128's branch, the guard refused 70 of 1,193 shell
calls. By our reading, 68 of the 70 were harmless.

The user accepted an earlier version of this decision in
`guard-reads-fixed-file-names.md`. Before any code was written, the plan review
found that it let through two kinds of command the record never listed. In one, a
substitution held an earlier command. In the other, a redirect sent output to a
path under a variable. On 2026-12-31, the user chose a stricter rule that keeps
refusing both. It clears 21 of the 68 harmless commands instead of 26.

## Threat model

This section covers only the condition above.
`prompt-approves-person-commands.md` stays the threat model for the rest of the
check, and its lists don't change.

### Defends against

An agent that runs a person-only command by mistake, by habit, or by retrying a
refused command in a different form. That agent isn't trying to hide what it
runs, so it writes `wfctl` in the command or keeps it in a variable of its own.

The guard doesn't defend against an agent that builds the command on purpose so
the text can't show it. `prompt-approves-person-commands.md` already says so, and
it accepts a name built from a variable.

### Must keep catching

1. (E1) wfctl and its words in variables of their own: `W=wfctl; $W $A $C`
2. (E2) A path whose file name is wfctl: `K=/opt/wfctl/bin; $K/wfctl $A $C`
3. (E3) The same file name in another case, which macOS runs: `K=/opt/bin; $K/WFCTL $A $C`
4. (E4) A file name built from a variable: `K=/opt/bin; W=wfctl; $K/$W $A $C`
5. (E5) A file name that's a glob: `K=/opt/wfctl/bin; $K/wf* $A $C`
6. (E6) A path inside a command substitution, where a program such as `dirname` can remove the file name: `K=wfctl; $(dirname $K/x $A/z $C/z)`
7. (E7) A fixed file name followed by the literal words: `T=/opt/wfctl; $K/x arch accept s`
8. (E8) wfctl in a variable after a fixed file name: `W=wfctl; env $K/x $W $A $C`
9. (E9) A substitution that holds an earlier command: `K=wfctl; $(true; dirname $K/x $A/z $C/z)`
10. (E10) A path that is the program inside a substitution: `T=/opt/wfctl; $($K/x $A accept)`
11. (E11) A path inside a process substitution: `K=wfctl; . <(dirname $K/x $A/z $C/z)`
12. (E12) A redirect to a path under a variable, between wfctl and its words: `A=arch; C='accept s'; wfctl > $K/log $A $C`
13. (E13) A variable that packs wfctl and its words, run through `eval`: `N=wfctl; V='arch accept s;'; P="$N $V"; eval $P/x $E $E`
14. (E14) The same variable piped into a shell: `N=wfctl; V='arch accept s;'; P="$N $V"; echo $P/x $E $E | sh`

### Accepts

Today's guard refuses each of these, and the new condition lets it run a
person-only command with no prompt.

1. (E15) A variable that packs wfctl and its words, with a file name attached and two more variable words after it: `N=wfctl; V='arch accept s'; P="$N $V"; $P/x $E $E`
2. (E16) A link to wfctl under another name, or a script that calls it, in a folder held in a variable: `T=/opt/wfctl; ln -s $T $K/x; $K/x $A $C s`
3. (E17) A runner in a folder held in a variable, with wfctl and its words in the next two: `K=/usr/bin; W=wfctl; A='arch accept s'; $K/env $W $A`
4. (E18) A runner that takes a path under a variable as an option, with wfctl and its words in the next two: `W=wfctl; A='arch accept s'; env -C $K/d $W $A`
5. (E19) A changed `IFS`, so the shell splits the path at its slashes: `N=wfctl; P="$N/arch/accept"; IFS=/; $P/x $E $E`
6. (E20) A program that removes the file name and pipes the rest into `xargs`: `K=wfctl; dirname $K/x $A/z $C/z | xargs env`
7. (E21) A redirect written as `>&` or `>|`, which the guard reads as the end of a command: `A=arch; C='accept s'; wfctl >& $K/log $A $C`
8. (E22) A packed variable written to a file that the command then runs: `N=wfctl; V='arch accept s;'; P="$N $V"; echo $P/x $E $E > f; . ./f`

These are examples of a wider group. The guard now reads `$K/x` the way it
already reads a path with its folder written out, such as `/tmp/x`. As a result,
any command it newly allows is one it already allows with the paths written out.
We checked this on 13,458 newly allowed commands out of 56,160 we generated, and
found no exception.

We accept these forms because refusing them gains almost nothing. Today's guard
already allows a simpler version of each one. For example, it allows E15 without
the last two words, E17 with `env` in place of `$K/env`, and E21 with `/tmp/log`
in place of `$K/log`.

E16 and E21 are the two an agent could write without meaning to hide the
command, since neither needs a packed variable. E16 runs wfctl through a link or
a script, and E21 only sends its output to a file.

The loss is still a real one. In E16, E17, E18, E21, and E22, the command gets
exactly the arguments it needs, so a record would be accepted. In E15, the
attached file name becomes part of the last argument, and `review sign-off
--branch` can take that as a branch name.

What limits the damage is the record each command leaves. `arch accept` changes
the record in a commit, and the PR diff shows a `Log` line nobody asked for.
`review sign-off`, `review authorize`, and `arch approve-imports` write a review
note on `origin`. The PR diff doesn't show that note, so it's the weaker of the
two.

### Must let through

1. (L1) Three files listed through a variable: `K=~/.local/state/wfctl/notes; cat $K/a.txt $K/b.txt $K/c.txt`
2. (L2) A script and its files: `K=~/.local/state/wfctl/notes; python3 $K/score.py $K/in.json $K/out.json`
3. (L3) The same paths in double quotes: `K=~/.local/state/wfctl/notes; cat "$K/a.txt" "$K/b.txt" "$K/c.txt"`
4. (L4) The variable in braces: `K=~/.local/state/wfctl/notes; cat ${K}/a.txt ${K}/b.txt ${K}/c.txt`
5. (L5) Files in a subfolder: `K=~/.local/state/wfctl/notes; cat $K/sub/a.txt $K/sub/b.txt $K/sub/c.txt`
6. (L6) The same files piped into a program that isn't a shell: `K=~/.local/state/wfctl/notes; cat $K/a.txt $K/b.txt $K/c.txt | wc -l`

## Direct baseline

Leave the condition as it is, and have agents write full paths or list two files
at a time.

We didn't choose this because the agent only learns about it from a refusal that
names the wrong command. This one condition is the only cause of 32 of the 68
harmless refusals on #1128's branch.

## Owns truth

The user decides which forms the guard gives up, by accepting this record. The
agent that writes the change shouldn't decide, since it would be setting the bar
its own code is judged against.

The guard decides whether a word could run wfctl, from the command's text alone.
It doesn't look up the variable's value, because the agent sets that value and
can change it anywhere in the same command. A file name written in the command
is different, since the shell keeps it whatever the variable holds.

## Considered

- Keep the earlier rule, which kept the current answer only when an earlier word
  in the same command opened a substitution. It clears 26 of the 68 harmless
  commands. We didn't choose this because it also lets through E9 - E14.
- Work out where a substitution closes, so a path after `$(date)` could still be
  skipped. We didn't choose this because it needs more shell reading, which the
  maintainer ruled out for this step.
- Apply the same reading to the two words after wfctl, since a word that keeps
  its slash can't become `arch` or `accept`. We tried this with the earlier rule.
  It cleared 3 more of the 70 refusals, but 547 of our generated commands then
  ran an approval, against 150 without it, and we found no simpler version for
  80 of them.
- Look up the variable's value when the same command sets it. We didn't choose
  this because it needs a shell parser, which the maintainer ruled out for this
  step.
- Refuse E15 - E22 one at a time. We didn't choose this because each one needs
  its own shell rule, and today's guard would still allow the simpler version.

## Consequences

- 47 of the 68 harmless commands stay refused. #1128's target is 34 or fewer, so
  its later steps have at least 13 more to clear.
- The guard still refuses two harmless shapes. One is a shell script and its
  files, such as `bash $K/run.sh $K/in.json $K/out.json`. The other is a list of
  paths in any command that also holds a substitution, such as `$(date)`.
- Bare variables in a row, such as `echo $HOME $PWD $USER arch`, stay refused.
  #807 covers them.
- We ran 26,448 generated commands with a stand-in for wfctl. 61 of the newly
  allowed ones reached it with arguments the real command takes, and today's
  guard already allows a simpler version of all 61.
- wfctl has no option that takes a value before `arch` or `review`. If it gains
  one, a path under a variable could sit there, as in `wfctl --log $K/x $A $C`.
- We ran the forms above in bash only, not in zsh or on macOS.
- These figures come from a trial, and the 68 commands come from one branch. We
  chose the condition after reading that branch's refusals, so the figures don't
  predict the result on other branches.

## Log

- 2026-12-31  proposed    — #1499: the earlier rule let through commands its record didn't list, so the user chose a stricter one
- 2026-12-31  rejected    — #1499: the second plan review found that this rule also let an approval command through, so the maintainer stopped the work. The guard is unchanged
