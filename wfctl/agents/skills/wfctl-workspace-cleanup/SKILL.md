---
name: wfctl-workspace-cleanup
description: Remove the worktrees whose work is merged, after saving each one's measurement and spec folder. Use when asked to clean up worktrees, tidy the workspace after PRs merged, or remove finished worktrees.
compatibility: 'Requires wfctl and workmux to be installed'
---

# Workspace cleanup

The `wfctl cleanup` command decides which worktrees can go, and this skill
only runs it, asks the user once, and reports. Don't choose worktrees yourself,
and don't retry or work around a step that failed. The command names the
command to run for each failure, and the choice of running it is the user's.

## 1. List the worktrees

Run this from any checkout of the repository:

```bash
wfctl cleanup
```

It fetches the trunk and prints one line per worktree, either `remove` or
`keep` with its reason, then a summary. It changes nothing. Show the user the
whole output as printed.

If it exits 1, report the `✗` line it printed and stop.

## 2. Stop when nothing can go

If the summary reads "Nothing to remove", report that and stop. Don't ask the
user anything.

## 3. Ask once

Otherwise, ask the user one question: whether to remove the worktrees marked
`remove`. Name them. Wait for the answer, and stop if it's no.

Before you ask, read `.agents/skills/start-session/references/asking-the-user.md` (or `../start-session/references/asking-the-user.md` relative to this file, if `.agents/skills` isn't present) and follow it.

## 4. Remove them

Run the command the summary printed, as printed, with the handles it names:

```bash
wfctl cleanup --remove <handle> ...
```

For each handle, it checks the worktree again, measures the branch, saves the
measurement on this machine, backs up the spec folder, checks the worktree once
more, removes it with `workmux remove -k`, and deletes the branch. If saving the
measurement or backing up fails, or `workmux remove` does, the worktree stays and
its line says why. If only deleting the
branch fails, or the branch moved, the worktree is already gone and the branch
stays. After the last removal it pushes each state folder a removal used.

If the user has set a private repository, the command also sends the measurement
there. A `⚠` line saying it's "saved on this machine but not sent" doesn't keep
the worktree. The line names `wfctl store measurements`, which sends it later,
and running that is the user's choice.

When a measurement can't be saved, the lines under the `✗` give the command to
try again, the ones that save the worktree's other files, and the one that
removes the worktree anyway. Show them and run none of them, since the last one
deletes the worktree and its branch.

A worktree also stays when its spec folder has no remote backup, such as a plain
folder, a folder inside the main checkout, or a spec store with no upstream. Its
lines say which.

A spec folder inside the worktree keeps it, and the line gives the commands to
remove it by hand. A removal still running at the time limit prints the state
command to run once it ends.

If it stops before removing anything because the installed wfctl isn't
current, or isn't the one on `PATH`, it prints what to do. Show it to the user
and don't run it.

## 5. Report

Report what the command printed, word for word: every `✗` and `⚠` line, the
measured line for each worktree, the state push line, and the "Removed N of M"
line. Exit 1 means at least one
worktree or branch is still there, or the state push didn't go through. Then
stop.
