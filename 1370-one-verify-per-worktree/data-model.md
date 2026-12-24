# Data model: the worktree lock

## Lock file

`<git folder>/wfctl-verify.lock`, where the git folder is what `git rev-parse --absolute-git-dir` prints. wfctl creates it on the first verify and never deletes it. Whether the file exists means nothing. Only the lock on it counts.

## Details

A JSON object, written after the lock is taken and cleared when the run ends normally.

| Field | Type | Meaning |
| --- | --- | --- |
| `kind` | `"full"` or `"light"` | Which list is running |
| `sha` | string | The commit the run started on, or empty if there is none |
| `started` | string | Start time in UTC, as `2026-12-23T14:02:11Z` |
| `record` | string | Full path of the record this run writes if it finishes |
| `pid` | integer | wfctl's process ID |
| `pid_started` | string or null | That process's start time from `leader_started`, or null if it can't be read |
| `pid_namespace` | string or null | The Linux process namespace `pid` belongs to, or null on a system without them |

On Linux, a process that was killed but never reaped counts as ended, although it keeps its ID and start time.

Every field is checked before it's printed, except `pid_namespace`, which is only compared. A missing or wrongly typed field that's checked gives the message without details. Text from the file is escaped before it reaches the terminal.

## States

| Lock | Holder's process | Result |
| --- | --- | --- |
| Free | any | The verify runs, whatever details are left in the file |
| Held | running, or wfctl can't tell: `pid_started` is null, the namespaces differ, or the process exists but its start time can't be read | Refused: already running |
| Held | gone, and still held on the second try | Refused: stopped, tests still running |
| Held, then free on the second try | gone, or its details are empty | The verify runs |
| Held | details missing, damaged, or unreadable | Refused, without details |
| Can't be used | unknown | Warning, and the verify runs |
