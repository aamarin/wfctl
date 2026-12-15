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

If a push would send reports that are already in the history, this replaces the usual line, and the exit code is 1:

```text
⚠ nothing was pushed, because unpushed commits hold review reports
  <project>: <n> reports, such as <path>
  wfctl doesn't rewrite commits, so what to do with them is up to you
```

There is one project line for each project. `plan.md` gives the first line's wording when only some addresses lack the commits, and when the store can't tell. If the push addresses change while the store runs, the line is `⚠ nothing was pushed: the state repository's push addresses changed while the store was running`, and the exit code is 1. If the setting or GitHub's answer changes after the store built the report commit, the line is `⚠ nothing was pushed: <reason>`, with the same exit code.

An address in any line has its username and token removed.

## `wfctl.json`

```json
{ "sync_security_findings": true }
```

`wfctl check config` reports `sync_security_findings must be true or false` for any other value. It accepts a missing key.

## Commands whose output doesn't change

`wfctl review check`, `wfctl review findings`, `wfctl relay`, and `wfctl measure` look in the private folder first and then in the state dir.
