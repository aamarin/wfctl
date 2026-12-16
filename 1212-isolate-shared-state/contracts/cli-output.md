# Contract: command output

The wording below is what each command prints. `<folder>` stands for the value of
`WFCTL_STATE_DIR`.

## Old state

`wfctl start` and `wfctl doctor` print this when old state is present. `doctor`'s
exit code doesn't change because of it.

```text
ℹ <folder> holds state from an older wfctl that names no branch: mode.json, reviews/
  It grants nothing, and wfctl won't change it. Its review rounds still count.
```

## Review cap

`wfctl review start` exits 1 at the cap as it does today, and adds this before the
line that asks for a sign-off:

```text
  4 of these rounds are from an older wfctl and name no branch: <folder>/rounds/code
```

The path is `<folder>/reviews/code/runs` when that folder holds the larger count.

## Auto-approve

`wfctl auto-approve` and `wfctl status` print one of these when a saved approval
doesn't count:

```text
auto-approve off — it was turned on for an earlier branch with this name
auto-approve off — it was turned on before wfctl recorded which branch it was for
```

Both are followed by `Run wfctl auto-approve on to turn it on for this branch.`

`wfctl auto-approve` prints nothing else about the mode in these cases. It leaves out
`turned off outside wfctl` and `no grant on record`, since neither is true there. The
full output for a reused name is:

```text
auto-approve off — it was turned on for an earlier branch with this name
  Run wfctl auto-approve on to turn it on for this branch.
```

If the review cap turned auto-approve off, its reason prints as it does today, with
no change for a reused name.

`wfctl auto-approve on` exits 1 and leaves the mode off when the ID can't be saved:

```text
✗ Couldn't turn auto-approve on: wfctl can't save this branch's ID in git's settings
  error: could not lock config file .git/config: Permission denied
```

## Sign-off

`wfctl status` prints this when a sign-off's rounds don't count:

```text
The last sign-off covers its commits but opens no more review rounds, since it was for an earlier branch with this name.
```

For a sign-off with no ID, the reason is `since it doesn't record which branch it
was for`.

`wfctl status --json` gives the same facts in `uncounted_approvals`:

```json
"uncounted_approvals": [
  { "approval": "auto-approve", "reason": "earlier-branch" }
]
```

If the ID can't be saved, `wfctl review sign-off` still saves the sign-off, without
an ID. It exits 0, prints the lines it prints today for the commit it covers, and
adds the line below. Those lines must not say that more rounds are open.

```text
⚠ This sign-off covers its commits but opens no more review rounds: <reason>
```

If the sign-off itself can't be saved, the command exits 1 and doesn't say that any
commit is covered.

## Agent's sign-off

`wfctl review agent-sign-off` exits 1 when only old rounds reached the cap:

```text
✗ code reached the cap on rounds from an older wfctl, which name no branch.
  The run stops here. Ask the user to sign off with wfctl review sign-off --head <sha>.
```

## Stop hook

`wfctl hook auto-continue` exits 0 and prints this message when the ID lookup runs
out of time:

```text
Stopped: the auto-continue hook couldn't read this branch's git settings within 2 seconds.
```

## Commands with the same output and a new answer

1. `wfctl state-dir --branch <name>` prints that branch's folder when the variable
   is set. It used to refuse.
2. `wfctl review start` refuses a worktree branch that names no issue when the
   variable is set, with the message it prints by default.
3. `wfctl timings` reads every branch's folder, and adds the old log's events to
   the branches they name. Old events that name no branch stay out of the branch
   counts, and their verify runs still count toward the verify figures. The heading
   that says one folder serves every branch is removed.
4. The PR guard judges `gh pr create` and `gh pr merge` for another branch on that
   branch's own reviews. It used to refuse when the variable was set.
5. `wfctl measure` adds one line when the measurement is uncertain: `Uncertain: it
   holds events or review runs that may belong to another branch.`
