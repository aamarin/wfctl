# Contract: `wfctl arch agent-accept` and the `check-body` finding

## `wfctl arch agent-accept <slug>`

The agent runs this command to accept a record its own branch adds while auto-approve is on. It takes one argument, the record's slug, and no options. It exits 0 when it writes the record and 1 on every refusal. A refusal writes nothing (FR-013).

The checks run in this order, and the first one that fails prints its refusal:

1. No slug, or a slug that matches no record: the same lines `wfctl arch accept` prints, except the listing's last line reads `wfctl arch agent-accept <slug>`.
2. The mode (R-002).
3. The record's status: an accepted record that wasn't amended and whose drawing didn't change gets the same "already accepted" line `wfctl arch accept` prints.
4. The trunk (R-003).
5. The threat model (R-004).
6. Every check `wfctl arch accept` runs before its write: the same lines it prints today.

### Success

```
✓ decision-x is accepted — by the agent under auto-approve, with no person asked
  Logged: 2026-11-30  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/decision-x-data-flow.svg sha256:3f2a…
```

For an amended record, the first line reads `✓ decision-x: amendment accepted — by the agent under auto-approve, with no person asked`. For a redraw, it reads `✓ decision-x: drawing signed off`, as `wfctl arch accept` prints today.

### Refusals

Auto-approve is off, whether a person turned it off or it was never on:

```
✗ wfctl arch agent-accept runs only while auto-approve is on, and it's off.
  Ask the user to accept it with wfctl arch accept decision-x.
```

The review cap turned auto-approve off:

```
✗ wfctl arch agent-accept runs only while auto-approve is on, and wfctl turned it off: <the cap's reason>.
  Ask the user to accept it with wfctl arch accept decision-x.
```

`mode.json` says on, and the newest mode event isn't a grant:

```
✗ wfctl arch agent-accept found auto-approve on with no grant behind it in the event log.
  Ask the user to run wfctl auto-approve on, or to accept it with wfctl arch accept decision-x.
```

The record was in the trunk's tree at the merge base:

```
✗ decision-x was on main before this branch, so the user accepts it.
  The agent accepts only records this branch adds. Ask the user to run wfctl arch accept decision-x.
```

wfctl found no trunk:

```
✗ wfctl couldn't find the trunk branch, so it can't tell whether decision-x is new on this branch.
  Ask the user to accept it with wfctl arch accept decision-x.
```

wfctl found the trunk and couldn't read it:

```
✗ wfctl couldn't read main, so it can't tell whether decision-x is new on this branch.
  Ask the user to accept it with wfctl arch accept decision-x.
```

The record has a threat model:

```
✗ decision-x has a threat model, so the user accepts it.
  Ask the user to run wfctl arch accept decision-x.
```

`main` stands for the trunk's name as `trunk_branch` returns it, which can be `origin/main`.

### What doesn't change

- `wfctl arch accept` and `wfctl arch check-accept` print and exit as they do today.
- No `ask` rule names `wfctl arch agent-accept`, and the worktree guard lets it through in every Claude Code mode.

## `wfctl check-body`, one new finding

For each record this branch adds whose last `accepted` or `redrawn` `Log` line has the agent's wording, and whose slug the body doesn't contain:

```
⚠ decision-x was accepted by the agent on this branch, and the body doesn't name it. List each record the agent accepted, so the reviewer knows nobody approved it in the session.
```

The finding adds to the exit-1 findings `check-body` already prints. It gates nothing.
