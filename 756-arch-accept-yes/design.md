# Accept several records with one approval

Contexts: architecture-records

## Problem Statement

The user accepts one or more architecture records with a single approval, and the approval shows exactly which records it covers. They don't type a sentence to say they agreed, since running or approving the command already shows that.

Currently, `wfctl arch accept` takes one record. In the user's own terminal it also requires `--agreed "<citation>"`, a sentence saying where they agreed. Most citations say only that they agreed in a chat. When Claude Code asks first, the citation is already optional (#833).

## Recommended Direction

`wfctl arch accept` takes one or more record names. In the user's own terminal, `--yes` replaces `--agreed`. After Claude Code's prompt, `--yes` is optional, since the approval is the confirmation.

wfctl checks every named record before it accepts any. If one fails, none are accepted. A run ends with the count, so a missing count means it didn't finish.

### What each state prints

The final wording is settled in the spec. Each block below is what the user sees in that state.

Every record passes:

```
$ wfctl arch accept record-a record-b --yes
✓ record-a is accepted — confirmed with --yes at a terminal
  Logged: - 2026-12-15  accepted    — confirmed with --yes at a terminal
✓ record-b is accepted — confirmed with --yes at a terminal
  Logged: - 2026-12-15  accepted    — confirmed with --yes at a terminal
2 of 2 accepted
```

One record fails a check. Every failing record prints its problems, not only the first:

```
$ wfctl arch accept record-a record-b --yes
✗ record-b cannot be accepted yet.
    no drawing: add an SVG image or a fenced block under '## Boundary'
Nothing was accepted.
```

A write fails partway through. This is the one case that leaves some records accepted:

```
$ wfctl arch accept record-a record-b record-c --yes
✓ record-a is accepted — confirmed with --yes at a terminal
✗ wfctl couldn't write record-b.
1 of 3 accepted
  Accepted:    record-a
  Outstanding: record-b, record-c
  To accept the rest: wfctl arch accept record-b record-c --yes
```

A name with no `--yes`, in the user's own terminal:

```
$ wfctl arch accept record-a
✗ Add --yes to accept: wfctl arch accept record-a --yes
```

No names, with or without `--yes`. It lists what could be accepted, writes nothing, and exits 1, as it does today:

```
$ wfctl arch accept --yes
✗ Name the record to accept.

  Proposed, and promotable:
    record-a
    record-b

  wfctl arch accept <slug>... --yes
```

Running a finished or partly finished command again:

```
$ wfctl arch accept record-a record-b --yes
✗ record-a is already accepted (2026-12-15). Nothing to do.
Nothing was accepted.
```

### The Log line

The line claims only what wfctl saw:

| How it ran | Log line |
| --- | --- |
| In the user's own terminal, with `--yes` | `accepted — confirmed with --yes at a terminal` |
| After Claude Code's prompt, with or without `--yes` | `accepted — approved at the permission prompt` |

Accepting only adds a line, so every older line keeps its wording, including its citation. Re-accepting an amended record and signing off on a changed drawing use the same two wordings.

### What follows from the behavior

1. "None are accepted if one fails" means the check and the write have to be separate functions.
2. "The output says how to accept the rest" means the command tracks which records it wrote during the run.
3. "One approval shows what it covers" means no form of the command accepts a record it doesn't name.

## Boundaries and Ownership

No boundary moves. `prompt-approves-person-commands.md` already says the user's approval at the prompt is the agreement, and this branch amends it with the new flag and the rule that an approval covers only the records the command names. Its threat model is unchanged.

1. The user decides whether a record is accepted. wfctl can't, since everything it can read shows that a decision was built, not that a person agreed to it.
2. wfctl decides whether a record passes the checks, and whether a run finished. The agent shouldn't report either one, since it would be grading its own work.
3. Each record's `Log` holds whether that record was accepted. The count line only summarizes a run, and nothing reads it back.

## Software design decisions

- docs/architecture/design/756-accept-checks-before-writing.md — the accept checks every named record before writing any

## Checked and assumed

| Checked | Assumed |
| --- | --- |
| `--agreed` is already optional after Claude Code's prompt (`_accept_record`, `wfctl/cli.py`) | A write rarely fails once every check has passed |
| `review sign-off` and `arch approve-imports` take no citation, so neither changes | Claude Code asks for the form with several names, as it does for one name. A run in a default-mode session shows it |
| The `ask` rule is `Bash(wfctl arch accept:*)`, and the guard matches the same opening words, so both cover several names | |
| Each record is replaced in one step (`write_atomic`) | |
| No code reads a citation back, except the agent's own marker | |
| 13 older proposed records on `main` would pass the checks (7f7694e, 2026-12-15) | |

## Key Assumptions to Validate

- [ ] Claude Code asks before `wfctl arch accept a b --yes` runs, and shows both names. Test it in a default-mode session with the tool reinstalled from this branch, since the guard refuses `uv run wfctl` for this command.
- [ ] A failed write leaves the record as it was. Test it with a write that raises on the second record.

## MVP Scope

In:

1. Several names on `wfctl arch accept`, `--dry-run`, and `wfctl arch check-accept`.
2. `--yes` in place of `--agreed`, which stops working at once, since wfctl has one user.
3. The count, and the list of what's left after a failed write.
4. Every place that prints the old form: the command's help, `wfctl doctor`'s line for a changed drawing, `docs/reference.md`, and the `testing-strategy` skill and its template.

## Not Doing (and Why)

- Accepting every listed record when none is named. The prompt would show no names, and today it would also accept 13 records the user is keeping for a later review.
- A `-l` or `--list` flag. It usually means "print a list", and the command with no names already does that.
- Undoing earlier accepts when a later write fails. The undo could fail too, and a record's `Log` only grows.
- Changing `wfctl arch agent-accept` or the worktree guard. The guard still reads `--agreed` when it looks for `--dry-run`, which only makes it stricter.
- Detecting a half-written `design.md`, `tasks.md`, or `delivery.md`. #1244 covers that.
- Editing `a-human-accepts-a-decision.md`, which is still proposed and says a citation is required. Editing it would hold this PR until the user accepts it, and they're keeping it for their later review.

## Open Questions

None.
