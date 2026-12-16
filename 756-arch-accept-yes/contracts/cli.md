# Contract: the accept commands

```
wfctl arch accept [RECORD]... [--yes] [--dry-run]
wfctl arch check-accept [RECORD]...
wfctl arch agent-accept [RECORD]            # unchanged
```

## `wfctl arch accept`

| Run | Prints | Exit | Files changed |
| --- | --- | --- | --- |
| Every record passes and is written | each record's `✓` and `Logged` lines, then `N of N accepted` | 0 | each named record, and any it supersedes |
| Any record fails a check | each failing record's problems, then `Nothing was accepted.` | 1 | none |
| No names, with or without `--yes` | the records that could be accepted, then `wfctl arch accept <slug>... --yes` | 1 | none |
| Names without `--yes`, in the user's own terminal | `✗ Add --yes to accept:` and the full command | 1 | none |
| No terminal and no host that asks | the refusal it prints today | 1 | none |
| `--agreed` | the option parser's unknown option error | 2 | none |
| A write fails | the failure, then the summary below | 1 | the records written before it |

The summary after a failed write:

```
1 of 3 accepted
  Accepted:    record-a
  Outstanding: record-b, record-c
  To accept the rest: wfctl arch accept record-b record-c --yes
```

If either list is empty, its line reads `none`. With nothing outstanding, the last line is left out.

A record that was accepted while its older record couldn't be marked superseded counts as accepted, and the exit code is still 1.

The failure above the summary is one of these:

```
✗ wfctl couldn't write record-b.
    No space left on device
✗ record-b changed after wfctl checked it, so it wasn't accepted.
✗ record-b cannot be accepted yet.
    supersedes 'record-x', which has no ## Log section to record it in
```

The line under the first one gives the system's reason, or the check the write refused on.

A name that matches no record and isn't close to one prints `✗ No record '<name>'.` The list of records that could be accepted prints once, after every record's problems.

A blank name, such as one from an unset shell variable, counts as a name that matches no record. If any other name is given with it, the run prints `✗ No record ''.` and accepts nothing. If every name is blank, the run acts as if no names were given, as it does today.

A record named after the one that supersedes it:

```
✗ record-a would already be superseded by record-b, which you named first.
  Name record-a before it, or leave it out.
Nothing was accepted.
```

This applies only when `record-a` is accepted and waiting on an amendment or a changed drawing. A proposed `record-a` named second is accepted, as it is today when you run the two commands in that order.

## `wfctl arch check-accept` and `--dry-run`

Both take any number of names and print the same output. Each passing record gets its `would be accepted` line, and each failing one gets its problems. Neither `Nothing was accepted.` nor a count prints, since these never accept anything. The exit code is 1 if any record fails, and 0 otherwise. Neither needs `--yes`, a terminal, or a host that asks, and neither changes a file.

## Text that shows the old form

| Where | New form |
| --- | --- |
| `doctor`'s line for a changed drawing | `then run wfctl arch accept --yes -- <slug>` |
| The closing lines of the `testing-strategy` skill, and its template | `wfctl arch accept <slug> --yes` |
| `docs/reference.md`, the accept section | the command as above, both `Log` wordings, and the resume output |

The section of `docs/reference.md` about what the guard refuses keeps its `--agreed` examples only if the guard still reads that flag. It does, so those sentences say it's a flag the accept no longer takes.
