# Contract: the guard's refusal and the pre-open result

The worktree guard prints these lines when it refuses `gh pr create` or
`gh pr merge`. The pre-open step records the same problems in `pre-open.json`.
Other agents and `wfctl check-body` read both, so their shape is a published
contract.

## Pre-open check names

`CHECKS` in `wfctl/evidence/_pre_open.py` runs, in order:

1. `record-contradiction` (unchanged)
2. `record-unlogged-edit` (new, `fix`)
3. `record-unaccepted` (unchanged name, now also lists an awaiting amendment)
4. `import-rules` (unchanged)
5. `import-approval` (unchanged)

Each problem's `subject` is the record's slug, as for the two existing record
checks.

## Refusal blocks

In this order: every contradiction, then every unlogged-edit problem, then the
unaccepted list. `<branch>`, `<path>`, and `<slug>` are filled in, and `<date>`
is today's date.

`unlogged`:

```
✗ <branch> edits <path>, an accepted record, with no amended line.
  Append a line saying what changed and why, then ask the user to accept it again:
  - <date>  amended     — <what changed and why>
  If the decision itself changed, write a new record that supersedes it instead.
```

`log-rewritten`:

```
✗ <branch> changes or deletes a Log line <path> had on the trunk.
  Restore the Log lines from the trunk, and append new lines after them.
```

`edited-superseded`:

```
✗ <branch> edits <path> and also marks it superseded.
  A superseded record keeps the text it had. Undo the edits outside its status field and Log.
```

The word `superseded` is the head's status, so a retired record reads
`marks it retired`.

The unaccepted list, with an awaiting amendment and a proposed record:

```
✗ <branch> touches records nobody has accepted:
  <slug> (amended, not accepted since)
  <slug> (proposed)
  Under auto-approve, first run wfctl arch agent-accept <slug> on each record this branch adds.
  Ask a person to accept each amended record, and to accept or reject each proposed one, before the PR opens.
```

The last line replaces "Ask a person to accept or reject each one still
proposed before the PR opens." on every refusal, with or without an amended
record in the list.

A record appears on the list once. A record whose status at the head isn't
ruled on keeps its status line, such as `(proposed)`, even when the branch also
adds an `amended` line to it.

This contract is the source for each line's exact shape. Where `design.md`'s
level 1 examples differ, such as printing a slug where this file prints
`<path>`, this file governs.
