# Research: Accepting a revision marks the old record superseded

Every question below was answered by reading the code.

## R-001: Can the existing `supersede` function do the write?

Decision: Yes. The accept calls `supersede(old, date, f"by {new}")`.

Rationale: `supersede` calls `_set_status`, which changes the last `status`
line in the frontmatter, appends one `Log` line, and writes the file
atomically. It already handles a fenced `## Log` heading and a quoted status,
and it returns the line it wrote.

Alternatives considered: a new writer for this case. We didn't choose it
because a second copy of the format would drift from `_set_status`.

## R-002: Which failures can be found before the first write?

Decision: The accept checks four things before writing: a self-reference, a
missing record, an empty status, and an accepted record with no `## Log`
section.

Rationale: `_set_status` raises on a missing status line, a missing `## Log`
section, and a note with a line break. `parse_record` reads a missing,
unknown, or unreadable status as `""`, so the empty-status check covers the
first. `_log_bounds` finds the second. The note is `by <slug>`, and a slug
comes from a file name, so it holds no line break.

A file system error during the write, such as a permission error, can't be
found in advance. The spec handles that as an edge case: the command prints
the line to add by hand and exits 1.

## R-003: Where does the check run?

Decision: In `arch_accept_cmd`, through a new `predecessor_outcome(record,
records)` in `_records.py`.

Rationale: The CLI already loads every record. Putting the check inside
`accept` would need the record list and a new signature, and PR #907 edits the
same function.

## R-004: Does marking `old` clear a pending re-accept?

Decision: Yes, with no extra code.

Rationale: `needs_reaccept` reads only the last `Log` line. Once `supersede`
appends a `superseded` line, it returns false, and `old` drops out of the
records waiting to be accepted again.

## R-005: What does a redraw sign-off do with `supersedes`?

Decision: Nothing. The CLI skips the older record on the redraw path.

Rationale: A redraw signs off a changed drawing on a record already in force.
The older record was marked when the record was first accepted. If that accept
ran before this change ships, the fallback in `records-hold-testing-policy.md`
covers it.
