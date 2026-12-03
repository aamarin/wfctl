# Contract: `wfctl arch accept` output for a revision

Tests assert on the lines below. `new` is the record being accepted, and `old`
is the record its `supersedes` field names. Existing lines appear only where
the new ones sit beside them.

## Mark (old is accepted)

Real run, exit 0:

```
✓ new is accepted — on #321
  Logged: - 2026-12-01  accepted    — on #321
✓ old is superseded by new
  Logged: - 2026-12-01  superseded  — by new
```

Dry run and `check-accept`, exit 0, nothing written:

```
✓ new would be accepted — dry run, nothing written.
  old would be marked superseded.
```

The first line or two of each block is today's output, including the
`new: amendment accepted` wording for a re-accept. The new lines follow it.

## Leave (old isn't accepted)

Real run, exit 0, `old` unchanged. One of these lines prints after the usual
two, depending on the case:

```
ℹ old is proposed, so it stays as it is.
ℹ old is already superseded by new.
ℹ old is already superseded by other, so it stays as it is.
ℹ old is already superseded, so it stays as it is.
```

The dry run prints the same line after its `✓` line.

## Refuse

Real run and dry run, exit 1, nothing written:

```
✗ new cannot be accepted yet.
    <the revision's own blockers, if any>
    supersedes 'ghost', which is not a record here
```

The supersedes line is one of these, and it prints after the revision's own
blockers:

- `supersedes itself`
- `supersedes 'old', which is not a record here`
- `supersedes 'old', which has no status wfctl can read`
- `supersedes 'old', which has no ## Log section to record it in`

## Failed write after the accept

Exit 1, `new` accepted, `old` unchanged:

```
✓ new is accepted — on #321
  Logged: - 2026-12-01  accepted    — on #321
✗ old could not be marked superseded: <reason>
  Add this line to its ## Log and set its status to superseded:
  - 2026-12-01  superseded  — by new
```

## No supersedes, and redraw

A record with no `supersedes` field, and any redraw sign-off, print exactly
what they print today and change no other file.
