# Feature Specification: Accepting a revision marks the old record superseded

**Feature Branch**: `891-accept-marks-superseded`
**Created**: 2026-12-01
**Status**: Draft
**Input**: User description: "#891: accepting a revision marks the record it supersedes superseded"

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The accept marks the older record (Priority: P1)

A revision of an accepted decision is a new record whose `supersedes` field
names the older one. When the maintainer accepts the revision, `wfctl arch
accept` also marks the older record superseded, so only the revision is in
force afterwards.

**Why this priority**: This is the whole of #891. Today both records stay
`accepted` until an agent edits the older one by hand.

**Independent Test**: In a temp arch root holding an accepted record `old` and a
proposed record `new` with `supersedes: old`, accept `new`. Then `old` says
`status: superseded`, its `## Log` ends with the superseded line, and no other
line in `old` changed.

**Acceptance Scenarios**:

1. **Given** `new` names `old` in `supersedes` and `old` is `accepted`, **When**
   the maintainer accepts `new`, **Then** `new` is `accepted`, `old`'s status
   line reads `status: superseded`, `old`'s `## Log` gains exactly one line
   `- <YYYY-MM-DD>  superseded  — by new`, and the command prints, after its
   usual two lines:

   ```
   ✓ old is superseded by new
     Logged: - <YYYY-MM-DD>  superseded  — by new
   ```

2. **Given** a record with no `supersedes` field, **When** the maintainer
   accepts it, **Then** the output and every file are the same as before this
   change.
3. **Given** `new` is an accepted record whose last `Log` line is `amended`,
   and it names an accepted `old`, **When** the maintainer accepts `new` again,
   **Then** `old` is marked superseded the same way as in scenario 1.
4. **Given** `new` is an accepted record whose drawing changed, **When** the
   maintainer signs off the redrawn drawing, **Then** no other record changes.
5. **Given** `old` is `accepted` and its last `Log` line is `amended`, so it's
   waiting to be accepted again, **When** the maintainer accepts `new`,
   **Then** `old` is marked superseded the same way as in scenario 1.

---

### User Story 2 - The accept refuses before writing when the older record can't be marked (Priority: P1)

An accept that changes the revision and then fails on the older record leaves
the two records disagreeing. wfctl checks the older record first, and refuses
the accept with nothing written when it can see the second write would fail.

**Why this priority**: A half-done accept leaves the problem #891 fixes, plus a
second one to clean up.

**Independent Test**: For each case below, run the accept against a temp arch
root and check that it exits 1 and that both files are byte-identical to
before.

**Acceptance Scenarios**:

1. **Given** `new` names `ghost` in `supersedes` and no record `ghost` exists,
   **When** the maintainer accepts `new`, **Then** it exits 1, writes nothing,
   and prints `supersedes 'ghost', which is not a record here` as a line under
   `✗ new cannot be accepted yet.`
2. **Given** `new` names itself in `supersedes`, **When** the maintainer accepts
   `new`, **Then** it exits 1, writes nothing, and prints `supersedes itself`
   under the same header.
3. **Given** `new` names an accepted `old` that has no `## Log` section,
   **When** the maintainer accepts `new`, **Then** it exits 1, writes nothing,
   and prints `supersedes 'old', which has no ## Log section to record it in`
   under the same header.
4. **Given** `new` names an `old` whose status wfctl can't read, because its
   frontmatter has no `status` line, its status isn't one wfctl knows, or the
   file can't be read, **When** the maintainer accepts `new`, **Then** it exits
   1, writes nothing, and prints `supersedes 'old', which has no status wfctl
   can read` under the same header.

---

### User Story 3 - The accept leaves an older record alone when it isn't accepted (Priority: P2)

When the older record isn't `accepted`, there is no decision in force to
replace, so the accept goes ahead and leaves the older record unchanged. wfctl
prints one line saying why.

**Why this priority**: These cases are rare and harmless, but a silent skip
would leave the maintainer guessing.

**Independent Test**: For each status, accept `new` against a temp arch root
and check that `new` is accepted, `old` is byte-identical, and the line below
prints.

**Acceptance Scenarios**:

1. **Given** `old` is `proposed`, `rejected`, or `retired`, **When** the
   maintainer accepts `new`, **Then** `new` is accepted, `old` is unchanged,
   and the command prints `ℹ old is <status>, so it stays as it is.`
2. **Given** `old` is `superseded` and its last superseded `Log` line names
   `new`, **When** the maintainer accepts `new`, **Then** `old` is unchanged
   and the command prints `ℹ old is already superseded by new.`
3. **Given** `old` is `superseded` and its last superseded `Log` line names
   another record `other`, **When** the maintainer accepts `new`, **Then**
   `old` is unchanged and the command prints `ℹ old is already superseded by
   other, so it stays as it is.`
4. **Given** `old` is `superseded` and no `Log` line names its successor,
   **When** the maintainer accepts `new`, **Then** `old` is unchanged and the
   command prints `ℹ old is already superseded, so it stays as it is.`

---

### User Story 4 - A dry run names the record it would mark (Priority: P2)

`wfctl arch check-accept` and `wfctl arch accept --dry-run` say what a real
accept would do, so they name the older record too.

**Why this priority**: The agent checks a record with `check-accept` before
asking the maintainer to accept it, and the maintainer should know the accept
changes a second file.

**Independent Test**: Run `check-accept new` against a temp arch root and check
the output and that no file changed.

**Acceptance Scenarios**:

1. **Given** `new` names an accepted `old`, **When** the agent runs
   `wfctl arch check-accept new`, **Then** it prints
   `✓ new would be accepted — dry run, nothing written.` followed by
   `  old would be marked superseded.`, and writes nothing.
2. **Given** `new` names an `old` that story 3 leaves alone, **When** the agent
   runs `check-accept new`, **Then** it prints the same `ℹ` line story 3
   prints, after the `✓` line.
3. **Given** any refusal from story 2, **When** the agent runs
   `check-accept new`, **Then** it prints the same refusal and exits 1.

---

### User Story 5 - The skills stop marking the older record by hand (Priority: P3)

The `testing-strategy` skill's section 7, "Mark a superseded policy", and the
lines in that skill that send the reader to it, are removed. The
`architecture-decisions` skill's checklist line asking the author to mark the
older record is removed.

**Why this priority**: Once the accept does it, a skill doing it too is a
second writer of the same change.

**Independent Test**: Grep the two skills for the removed instructions, and run
`uv run wfctl install-skills` and read the edited sections.

**Acceptance Scenarios**:

1. **Given** the shipped `testing-strategy` skill, **When** a reader looks for
   an instruction to mark a policy superseded, **Then** there is none, and the
   skill says the accept does it.
2. **Given** the shipped `architecture-decisions` skill, **When** a reader goes
   through its Verification checklist, **Then** no item asks them to change
   another record's status.

---

### Edge Cases

- The accept of the revision succeeds and the write to the older record then
  fails, for example on a permission error. The command prints
  `✗ old could not be marked superseded: <reason>`, then the line to add by
  hand, `  Add this line to its ## Log and set its status to superseded:` and
  `  - <YYYY-MM-DD>  superseded  — by new`, and exits 1.
- The older record's `## Log` sits inside a fenced code block, or its
  frontmatter quotes the status. The existing `supersede` function handles both
  already, and this change reuses it.
- Two revisions name the same older record. The first accept marks it. The
  second sees it already superseded by the first and leaves it alone, per
  story 3 scenario 3. `wfctl arch check` already reports a record with two
  successors.

## Clarifications

### Session 2026-12-01

- Q: The spec refused an accepted `old` with no `status` line, but wfctl reads a missing, unknown, or unreadable status as no status, so such a record can't also be accepted. What does the accept do when `old`'s status can't be read? → A: It refuses with nothing written and prints `supersedes 'old', which has no status wfctl can read`. Basis: `parse_record` collapses all three cases to an empty status, so one message names what wfctl can tell, and refusing keeps the two records from disagreeing.
- Q: What does the accept do when `old` is accepted but amended, waiting to be accepted again? → A: It marks `old` superseded like any accepted record. Basis: its status is `accepted`, so it's in force, and the revision replaces it whether or not the amendment was agreed. Afterwards its last `Log` line is `superseded`, so it no longer waits to be accepted again.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: When `wfctl arch accept` accepts a record whose `supersedes` field
  names an `accepted` record, it MUST change that record's status to
  `superseded` and append `- <YYYY-MM-DD>  superseded  — by <slug>` to its
  `## Log`, using the same date as the accept's own `Log` line.
- **FR-002**: It MUST change nothing else in the older record.
- **FR-003**: It MUST check the older record before writing either file, and
  refuse with nothing written when the name matches no record, names the
  record itself, names a record whose status wfctl can't read, or names an
  accepted record with no `## Log` section.
- **FR-004**: Each refusal in FR-003 MUST print as one line under the existing
  `✗ <slug> cannot be accepted yet.` header, with the wording in story 2.
- **FR-005**: When the older record is `proposed`, `rejected`, `retired`, or
  `superseded`, the accept MUST go ahead, leave the older record unchanged, and
  print the `ℹ` line in story 3.
- **FR-006**: After marking the older record, the command MUST print
  `✓ <old> is superseded by <new>` and `  Logged: <the line written>`.
- **FR-007**: A dry run and `wfctl arch check-accept` MUST print the line in
  story 4, make every refusal in FR-003, and write nothing.
- **FR-008**: Re-accepting an amended record MUST mark the older record the
  same way. Signing off a redrawn drawing MUST NOT change any other record.
- **FR-009**: When the write to the older record fails after the accept
  succeeded, the command MUST print the error and the `Log` line to add by
  hand, and exit 1.
- **FR-010**: A record with no `supersedes` field MUST produce the same output
  and files as before this change.
- **FR-011**: Who may run the accept, and how it asks, MUST NOT change.
- **FR-012**: The `testing-strategy` skill MUST NOT instruct the agent to mark a
  superseded policy, and the `architecture-decisions` checklist MUST NOT ask
  the author to change another record's status.

## Key Entities _(include if feature involves data)_

- **Revision**: the record being accepted. Its `supersedes` field names one
  older record by slug.
- **Older record**: the record the revision names. Its `status` and `## Log`
  are the only parts the accept changes.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: After accepting a revision of an accepted record, 0 records with
  the same subject are left `accepted`, with no second command run.
- **SC-002**: The older record's diff is exactly 2 lines: the status line
  changed and one `Log` line added.
- **SC-003**: Every refusal in story 2 leaves both files byte-identical.
- **SC-004**: Accepting a record with no `supersedes` field produces output
  identical to the output before this change.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with new tests against a temp arch root for each
  acceptance scenario in stories 1 - 4 and the failed-write edge case.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl install-skills`, then read the edited `testing-strategy` and
  `architecture-decisions` sections.
- `uv run wfctl doctor`.
- A real accept can't run from the agent, since the worktree guard refuses it.
  The maintainer reinstalls wfctl from the branch and accepts a record in
  their own terminal.

## Assumptions

- Pre-specify design context loaded from `design.md` in the branch's spec
  folder, and from `docs/architecture/accept-supersedes-predecessor.md`.
- The accept's date is UTC, as today, and the older record's `Log` line uses
  the same date.
- A record's `supersedes` field names one slug, as `wfctl arch check` already
  requires.
- PR #907 changes who may run the accept. This change keeps to the part of the
  accept that writes files, so the two can merge in either order.
