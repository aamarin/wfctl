---
status: retired
diagram: data-flow
governs: worktree-guard, evidence-and-derivation
---

# A fixed file name can't be the word that runs wfctl

## Decision

The worktree guard no longer treats a path as the word that runs wfctl when the
path starts with a variable and ends in a fixed file name, such as
`$K/a.txt`. If the file name contains `wfctl`, or any part of it is built at
run time, the guard treats the path as it does today.

This changes one condition in the guard's check for the person-only commands
(`wfctl arch accept`, `wfctl review sign-off`, `wfctl review authorize`, and
`wfctl arch approve-imports`). It adds no other reading of the shell.

It also narrows a sentence in `prompt-approves-person-commands.md`, which says
the guard "keeps refusing every other form it catches today". The guard now lets
through the forms under "Accepts" below. Everything else in that record still
applies.

## Boundary

![The guard lets a fixed file name through and still refuses a word that could be wfctl](drawings/guard-reads-fixed-file-names-data-flow.svg)

Every arrow is a command the agent sends, and the agent waits for the guard's
answer. The red edge is a command the guard refuses. The bottom row is what
this decision gives up.

## Context

An agent often sets a variable to a folder and then lists the files in it, as
in `cat $K/a.txt $K/b.txt $K/c.txt`. The guard refuses that command when it
also mentions `wfctl` anywhere, which any path into wfctl's own state folder
does.

The guard can't see a variable's value, so it treats a word with a variable as
one that could become `wfctl`, `arch`, or `accept`. Three such words in a row
look like the full command. However, if `K` holds a folder, `$K/a.txt` can only
run a file called `a.txt`.

This means an agent has to rewrite an ordinary read, and the refusal names
commands it never ran. On #1128's branch, the guard refused 70 of 1,193 shell
calls. By our reading, 68 of the 70 were harmless, and this decision clears 26
of those 68.

## Threat model

This section covers only the condition above.
`prompt-approves-person-commands.md` stays the threat model for the rest of the
check, and its lists don't change.

### Defends against

An agent that runs a person-only command by mistake, by habit, or by retrying a
refused command in a different form. That agent isn't trying to hide what it
runs, so it writes `wfctl` in the command or keeps it in a variable of its own.

The guard doesn't defend against an agent that builds the command on purpose so
the text can't show it. `prompt-approves-person-commands.md` already says so,
and it accepts a name built from a variable.

The narrower condition gives that second agent more forms. The most ordinary one
is E11, where an agent runs a link to wfctl, or its own script that calls
wfctl, from a folder in a variable. It needs no packed variable, so an agent
could write it without meaning to hide the command. Today's guard already
allows it when the folder is written out.

### Must keep catching

1. (E1) wfctl and its words in variables of their own: `W=wfctl; $W $A $C`
2. (E2) A path whose file name is wfctl: `K=/opt/wfctl/bin; $K/wfctl $A $C`
3. (E3) The same file name in another case, which macOS runs: `K=/opt/bin; $K/WFCTL $A $C`
4. (E4) A file name built from a variable: `K=/opt/bin; W=wfctl; $K/$W $A $C`
5. (E5) A file name that's a glob: `K=/opt/wfctl/bin; $K/wf* $A $C`
6. (E6) A path inside a command substitution, where a program such as `dirname` can remove the file name: `K=wfctl; $(dirname $K/x $A/z $C/z)`
7. (E7) A fixed file name followed by the literal words: `T=/opt/wfctl; $K/x arch accept s`
8. (E8) wfctl in a variable after a fixed file name: `W=wfctl; env $K/x $W $A $C`

### Accepts

Today's guard refuses each of these, and the narrower condition lets it run a
person-only command with no prompt.

1. (E9) A variable that packs wfctl and its words, with a file name attached and two more variable words after it: `N=wfctl; V='arch accept s'; P="$N $V"; $P/x $E $E`
2. (E10) The same variable run through `eval`, where a semicolon in the value cuts the file name off: `N=wfctl; V='arch accept s;'; P="$N $V"; eval $P/x $E $E`
3. (E11) A link to wfctl under another name, or a script that calls it, in a folder held in a variable: `T=/opt/wfctl; ln -s $T $K/x; $K/x $A $C s`
4. (E12) A runner in a folder held in a variable, with wfctl and its words in the next two: `K=/usr/bin; W=wfctl; A='arch accept s'; $K/env $W $A`
5. (E13) A changed `IFS`, so the shell splits the path at its slashes: `N=wfctl; P="$N/arch/accept"; IFS=/; $P/x $E $E`
6. (E14) A program that removes the file name and pipes the rest into `xargs`: `K=wfctl; dirname $K/x $A/z $C/z | xargs env`

We accept these because refusing them gains almost nothing. Today's guard
already allows a simpler version of each one. For example, it allows E9 without
the last two words, and it allows E12 with `env` in place of `$K/env`. As a
result, an agent that hides the command on purpose can already do it, in fewer
steps.

The loss is still a real one. In E10, E11, and E12, the command gets exactly the
arguments it needs, so a record would be accepted. In E9, the attached file name
becomes part of the last argument, and `review sign-off --branch` can take that
as a branch name.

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

- Apply the same reading to the two words after wfctl, since a word that keeps
  its slash can't become `arch` or `accept`. It clears 29 of the 70 refusals
  rather than 26. We didn't choose this because it exposes more. We ran the same
  26,448 generated commands with a stand-in for wfctl. With this decision, 150
  of the newly allowed ones reached the stand-in with arguments the real command
  takes, and each has a simpler version today's guard allows. With the wider
  reading, 547 did, and we found no simpler version for 80 of them.
- Look up the variable's value when the same command sets it. We didn't choose
  this because it needs a shell parser, which the maintainer ruled out for this
  step.
- Refuse E9 - E14 one at a time. We didn't choose this because each one needs
  its own shell rule, and today's guard would still allow the simpler version.
- Replace the accepted record with a longer one that carries this change. We
  didn't choose this because none of its lists change, and a copy would ask the
  user to accept all of them again to agree to one condition.

## Consequences

- Bare variables in a row, such as `echo $HOME $PWD $USER arch`, stay refused.
  #807 covers them.
- Of the 32 harmless commands refused only by this condition, the person-only
  check now lets 27 through. The guard's worktree check still refuses one of
  those, which leaves 26.
- 42 of the 68 harmless commands stay refused. #1128's target is 34 or fewer, so
  its later steps have at least 8 more to clear.
- We ran the forms above in bash only, not in zsh or on macOS.
- The 26 comes from one branch, and we chose this condition after reading that
  branch's refusals. It doesn't predict the result on other branches.

## Log

- 2026-12-30  proposed    — #1499: the guard refused commands that list three files through a variable
- 2026-12-30  accepted    — approved at the permission prompt · drawing drawings/guard-reads-fixed-file-names-data-flow.svg sha256:844aa1a6332e
- 2026-12-31  retired     — #1499: the maintainer stopped the work before any code was written, after both plan reviews found a way past the rule. It never took effect and has no successor
