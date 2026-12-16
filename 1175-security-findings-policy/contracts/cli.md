# Contract: commands and output

## `wfctl review start <group>`

The `reports:` line names the run's private folder, and the folder exists when the line prints. `run.json` stays in the state dir, so a new line above it gives that file's path:

```text
run: <state dir>/reviews/security/runs/003/run.json
reports: <private folder>/reviews/security/runs/003/
```

The rest of the output is unchanged. If the private folder is inside the state repository, the command writes no run, and exits 1:

```text
✗ the private folder for review reports is inside the state repository: <path>
  Unset WFCTL_STATE_DIR, or remove the link that puts it there.
```

## `wfctl review hold --title <title>`

Reads the finding's details from standard input and saves them under `held-findings/`, named with the next number and 6 random hex digits.

```text
✓ held finding 001-3fa9c2: <path>
```

It exits 1 and saves nothing if the title or the details are empty, or if the private folder is inside the state repository. The file holds the title, the time, and the details. A second call never replaces the first file.

## `wfctl store state`

The store prints its usual line first, then the lines below that apply. The worktree removal hook prints the same lines and lets the removal go ahead.

| When | Line | Exit code |
| --- | --- | --- |
| Reports were sent | `✓ pushed <n> review reports to <upstream> (<sha>)` | 0 |
| Sync is on and there's more than one push address | `⚠ review reports stayed on this machine: the state repository pushes to <n> addresses, and wfctl sends reports to only one` | 1 |
| The store can't tell whether a report push arrived | `⚠ couldn't tell whether the review reports were sent: <reason>` | 1 |
| Sync is on and GitHub doesn't confirm the push address, or the report push fails | `⚠ review reports stayed on this machine: <reason>` | 1 |
| The setting is invalid, or the trunk can't be read, and there are reports | `ℹ review reports stayed on this machine: <reason>` | 0 |
| `WFCTL_STATE_DIR` is set, sync is on, and there are reports | `⚠ review reports stayed on this machine: WFCTL_STATE_DIR is set, so wfctl can't tell which project they belong to` | 1 |
| Sync isn't allowed and the state repository tracks this project's reports | `ℹ <n> review reports from <project> are still in the state repository. The setting doesn't take them back` | Unchanged |

### Files that stayed

Every line that says private reports stayed is followed by a line with the number of files and one path:

```text
⚠ review reports stayed on this machine: <reason>
  <n> files, such as <path>
```

When the reason is who wrote the reports, it's one of these two, and the exit code is 1:

1. `another checkout, <path>, also wrote to <branch>'s private folder`
2. `nothing says which checkout wrote to <branch>'s private folder`

Files in a folder inside the branch's own reviews, such as a copy a reviewer left, get this line, and the exit code doesn't change:

```text
ℹ review reports stayed on this machine: they're in a folder inside a branch's reviews, and wfctl can't tell whose they are
  <n> files, such as <path>
```

Files the store leaves out of its commit to the state repository are listed by folder, whatever the setting, and the exit code doesn't change:

```text
ℹ <n> files stayed on this machine, because the folder can hold review findings:
  <folder>: <n> files
```

The store prints no step that would release a file it kept (FR-024). The earlier line that told the user how to edit the list of checkouts is gone, since following it could send another checkout's reports.

### Reports already in the history

If a push would send reports that are already in the history, this replaces the usual line, and the exit code is 1:

```text
⚠ nothing was pushed, because unpushed commits hold review reports
  <project>: <n> reports, such as <path>
  wfctl doesn't rewrite commits, so what to do with them is up to you
  Pushing them yourself would send the reports too
```

There is one project line for each project. `plan.md` gives the first line's wording when only some addresses lack the commits, and when the store can't tell. If the push addresses change while the store runs, the line is `⚠ nothing was pushed: the state repository's push addresses changed while the store was running`, and the exit code is 1. If the setting or GitHub's answer changes after the store built the report commit, the line is `⚠ nothing was pushed: <reason>`, with the same exit code.

No line holds a remote's address or git's own error. A line names the address one of these ways:

1. `origin`, the remote's name, for the address the store fetches from
2. `origin's push address`, if the only push address is a different one
3. `push address <i> of <n> for origin`, if there are several, in the order `git remote get-url --push --all origin` prints them
4. `the remote`, and `the upstream branch` for the upstream, if the branch's upstream gives an address, or the remote's name could be read as one

`<reason>` is a cause from the list in `wfctl/session/_git_errors.py`, with what to check next, such as `origin: the remote refused the login, so check the login git uses for it`. If the store can't tell the cause, the reason is `wfctl can't tell why`, and for a call that reaches no remote it also names the git command that failed. A last line then says `wfctl doesn't show git's error, since it can hold a password. To look for the cause, run \`<command>\` in <state repository> from your own terminal`. The command is for the call that failed:

1. `git commit` only if `git commit` is what failed, since the reports are unstaged by then.
2. `git add -A --dry-run` after a failed `git add`, and `git rebase` after a stopped rebase.
3. `git fetch --dry-run` if the store couldn't reach the fetch address, and `git push --dry-run` if it couldn't reach a push address.
4. After any other call, such as `git commit-tree`, the line says `no single command shows this one`, and names `git status` and `git fsck`, which find the usual causes.

If git can't read the trunk's `wfctl.json`, the reason names the git command that failed or took too long, and says to run that same command in the project, with the ref it read. If a partial clone lacks the file, the reason is `this clone hasn't downloaded the trunk's wfctl.json, and wfctl doesn't download it here, so run \`git show <ref>:wfctl.json\` in the project from your own terminal`. It's never a plain `git push`, which would send the reports the store holds back.

If a name in the command could be read as a login, such as a trunk called `release@2`, the line says wfctl leaves the command out, rather than printing one for another branch.

If the state repository is a partial clone, nothing is committed or pushed, the exit code is 1, and the line is `⚠ couldn't commit in the state dir: the state repository is a partial clone, and git would download a file it lacks from an address wfctl hasn't checked. Run \`git fetch --refetch --no-filter\` in it, then remove each setting that \`git config --get-regexp 'promisor|partialclone'\` lists`.

## `wfctl.json`

```json
{ "sync_security_findings": true }
```

`wfctl check config` reports `sync_security_findings must be true or false` for any other value. It accepts a missing key.

## Commands whose output doesn't change

`wfctl review check`, `wfctl review findings`, `wfctl relay`, and `wfctl measure` look in the private folder first and then in the state dir.
