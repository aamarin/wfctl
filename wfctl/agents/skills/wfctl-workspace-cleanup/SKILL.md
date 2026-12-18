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

## 4. Remove them

Run the command the summary printed, as printed, with the handles it names:

```bash
wfctl cleanup --remove <handle> ...
```

For each handle, it checks the worktree again, measures the branch, stores the
spec folder, removes the worktree with `workmux remove -k`, and deletes the
branch. A worktree whose step failed stays, and its line names the failed
command. After the last removal it pushes the state folder once.

If it stops before removing anything because the installed wfctl isn't
current, it prints the reinstall command. Show it to the user and don't run
it.

## 5. Report

Report what the command printed, word for word: every `✗` and `⚠` line, the
state push line, and the "Removed N of M" line. Exit 1 means at least one
worktree or branch is still there, or the state push didn't go through. Then
stop.
