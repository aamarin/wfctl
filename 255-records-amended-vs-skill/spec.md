# Feature Specification: An amended record needs a new accept

**Feature Branch**: `255-records-amended-vs-skill`
**Created**: 2026-12-06
**Status**: Draft
**Input**: User description: "#255: an amended record needs a new accept. Build from design.md in the spec folder."

## Clarifications

### Session 2026-12-06

- Q: Eleven accepted records on `main` already end their `Log` with an `amended` line. Does a branch that touches one of them, such as by appending an `implemented` line, get listed as waiting for an accept? → A: No. Only an `amended` line the branch adds counts. A trunk record whose last line is already `amended` is listed only if the branch adds another `amended` line with no `accepted` line after it.
- Q: A branch sets an accepted trunk record back to `proposed` and edits its text. Which checks apply? → A: Both. The record is listed as proposed, and the text edit with no `amended` line is a fix problem, the same as for a record that stays accepted.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An amendment waits for the user's accept (Priority: P1)

An agent changes an accepted record on a branch, for example to clarify what
the decision covers after a review finding. The agent appends an `amended` line
to the record's `Log`, saying what changed and why. The PR doesn't open until
the user accepts the record again, so the user agrees to every change to a
decision that binds the repository.

**Why this priority**: Currently, an amendment nobody accepted can merge, which
is the gap the issue was filed for.

**Independent Test**: On a branch that amends an accepted record and adds no
accept, run the guard's PR check and the pre-open step, and confirm both list
the record as waiting for a person. Then add an `accepted` line and confirm both
pass.

**Acceptance Scenarios**:

1. **Given** an accepted record on the trunk, **When** a branch edits its
   Decision and appends an `amended` line and nothing after it, **Then** the
   guard refuses to open the PR and lists the record as `amended, not accepted
   since`.
2. **Given** the same branch, **When** an `amended` line is followed by a `Log`
   line other than `accepted`, **Then** the guard still lists the record.
3. **Given** the same branch, **When** an `accepted` line follows the last
   `amended` line, **Then** the guard and the pre-open step report nothing for
   the record.
4. **Given** a refusal for an amended record, **When** the user reads it,
   **Then** its last line asks a person to accept each amended record, and to
   accept or reject each proposed one, before the PR opens.

---

### User Story 2 - An unlogged edit is refused with the fix (Priority: P1)

An agent edits an accepted record's text and doesn't append an `amended` line,
for example by following the 35 records amended before this check. The guard
refuses the PR and prints the line to append, so the agent can fix it before
asking the user.

**Why this priority**: Without it, an edit with no `Log` line merges silently,
and the user can catch it only by reading the record's diff.

**Independent Test**: On a branch that edits an accepted record's Decision with
no new `Log` line, run the guard's PR check and confirm it refuses with a fix
that names the record and shows the `amended` line to append.

**Acceptance Scenarios**:

1. **Given** an accepted record on the trunk, **When** a branch edits its text
   with no new `Log` line, **Then** the guard refuses with a fix naming the
   record and the `amended` line to append.
2. **Given** the same edit, **When** the branch appends a `Log` line that isn't
   `amended`, such as `implemented`, **Then** the guard refuses the same way.
3. **Given** an accepted record, **When** a branch changes a frontmatter field
   other than `status`, such as `governs`, **Then** the guard refuses the same
   way.
4. **Given** an accepted record, **When** a branch changes or deletes a `Log`
   line the trunk had, **Then** the guard refuses with a fix saying to restore
   the trunk's `Log` lines.
5. **Given** an accepted record, **When** a branch edits its text and also marks
   it superseded or retired, **Then** the guard refuses with a fix saying a
   superseded record keeps its text.

---

### User Story 3 - The skill says when to amend and when to supersede (Priority: P2)

An author changing an accepted record reads the `architecture-decisions` skill
and learns which path applies. An amendment keeps the decision: it clarifies
the scope, adds a consequence or a limit, or corrects wording or a fact. It
appends an `amended` line and waits for the user's accept. A changed decision
is a new record that supersedes the old one.

**Why this priority**: The check enforces the path, and the skill is where an
author learns it. Without it, the guard's refusal is the first place an author
finds the rule.

**Independent Test**: Install the skills, read the installed
`architecture-decisions` skill, and confirm it describes both paths and no
longer says an accepted record is never edited.

**Acceptance Scenarios**:

1. **Given** the installed skills, **When** an author reads the section on
   changing an accepted record, **Then** it names the three kinds of amendment,
   the `amended` line, the user's accept, and a new record for a changed
   decision.
2. **Given** the installed skills, **When** an author reads the threat model
   reference, **Then** it sends a changed threat model, including codes added
   to its lists, to a superseding record, with the security reviewers' bar as
   the reason rather than "an accepted record is immutable".

---

### User Story 4 - Ordinary record changes still pass (Priority: P2)

A branch that accepts a successor, retires a record, appends a `Log` line, or
redraws a drawing sees no new refusal. Neither does a branch that adds its own
record and edits it after the agent accepted it.

**Why this priority**: A check that refuses ordinary work gets worked around,
which leaves no check at all.

**Independent Test**: Run the guard's PR check on a branch for each of these
changes and confirm none is refused.

**Acceptance Scenarios**:

1. **Given** an accepted trunk record, **When** the accept of its successor
   changes its `status` to superseded and appends a `Log` line, **Then** the
   guard passes.
2. **Given** an accepted trunk record, **When** a branch appends a `Log` line
   and changes nothing else, **Then** the guard passes.
3. **Given** a record the branch adds, **When** the agent accepts it and the
   branch edits it in a later commit, **Then** the guard adds no new problem.
4. **Given** an accepted trunk record, **When** a branch changes only its line
   endings or trailing spaces, **Then** the guard passes.
5. **Given** an accepted trunk record, **When** a branch changes only its
   drawing's `redrawn` line, **Then** the guard passes, as it does today.

---

### Edge Cases

- If git fails while reading the record at the merge base, the check refuses,
  like every other error in the record gate.
- If a record doesn't exist at the merge base, it's a record the branch adds,
  and the new checks don't apply to it.
- If a record at the merge base isn't accepted, such as a proposed record, its
  text isn't frozen, and the new checks don't apply. The existing check for
  unaccepted records still lists it while it's proposed.
- A second edit after the user's accept on the same branch isn't caught, since
  the check compares the merge base with the commit the PR opens from. The
  record lists this under Accepts.
- A trunk record renamed, or cherry-picked onto the branch, reads as a record
  the branch adds. The record lists both under Accepts.
- Eleven accepted records on `main` already end their `Log` with `amended`. A
  branch that appends another kind of line to one of them passes, since only
  `amended` lines the branch adds count.
- A branch that sets an accepted trunk record back to `proposed` and edits its
  text gets the fix problem for the unlogged edit, and the record stays on the
  unaccepted list while it's proposed. If the branch also adds an `amended`
  line, the record gets only its `(proposed)` line on that list.
- An accepted record deleted on the branch passes every record check. The
  record lists this under Accepts, and the skill's path for ending a decision
  is to retire the record.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: For each record the branch modifies whose status at the merge
  base is `accepted`, the record gate MUST compare the record's agreed text at
  the merge base with its agreed text at the commit the PR opens from (see Key
  Entities).
- **FR-002**: If that text differs and the branch adds no `amended` line to the
  `Log`, the gate MUST report a fix problem naming the record and showing the
  `amended` line to append.
- **FR-003**: The comparison MUST include every frontmatter field other than
  `status`.
- **FR-004**: The gate MUST report a fix problem when the trunk's `Log` lines
  aren't the first lines of the branch's `Log`, unchanged and in order, or when
  the first line after them is an indented line added to the trunk's last
  entry.
- **FR-005**: The gate MUST report a fix problem when the text differs and the
  record's status at the commit the PR opens from is `superseded` or
  `retired`.
- **FR-006**: If the branch adds an `amended` line to an accepted record's `Log`
  and no `accepted` line follows the last one it adds, the gate MUST list the
  record with the records nobody has accepted, as `<slug> (amended, not
  accepted since)`. An `amended` line the trunk already had doesn't count, so a
  trunk record whose `Log` already ends in `amended` isn't listed unless the
  branch adds another.
- **FR-007**: The list of records nobody has accepted MUST end with a line
  asking a person to accept each amended record, and to accept or reject each
  proposed one, before the PR opens.
- **FR-008**: The comparison MUST treat a change to line endings or trailing
  spaces as no change.
- **FR-009**: The gate MUST leave out a record with no version at the merge
  base, and a record whose status at the merge base isn't `accepted`. The
  record's status at the commit the PR opens from doesn't change this: an
  accepted trunk record set back to `proposed` and edited gets the FR-002 fix
  problem as well as its place on the unaccepted list.
- **FR-010**: A git error while reading a record at the merge base MUST refuse,
  as every other error in the record gate does.
- **FR-011**: The pre-open step MUST record the same problems the guard prints
  for the same branch and commit.
- **FR-012**: The `architecture-decisions` skill MUST say when an accepted
  record can be amended, what the `amended` line says, that the user accepts
  the record again, and that a changed decision is a new record that supersedes
  the old one. It MUST no longer say an accepted record's body is never edited.
- **FR-013**: The skill's threat model reference MUST keep sending a changed
  threat model, including codes added to its lists, to a superseding record,
  and MUST give the security reviewers' bar as the reason in place of "an
  accepted record is immutable" or "edits accepted text".
- **FR-014**: wfctl MUST NOT judge whether an edit is a clarification or a
  changed decision. The author proposes one, and the user decides when they
  accept.
- **FR-015**: `wfctl arch accept` MUST accept an accepted record again when an
  `amended` line in its `Log` has no `accepted` line after it, whatever line
  comes last. The guard's FR-006 check and the accept MUST use one rule, so
  every record the guard lists as `amended, not accepted since` can be accepted.
- **FR-016**: The words of the `Log` lines a branch adds MUST be read the way
  every other `Log` reader reads them, skipping HTML comments and fenced
  blocks, so an `accepted` line inside a comment doesn't count. An indented
  line directly under a dated line belongs to that entry, so a wrapped entry
  isn't an edit. Any other line the branch adds under `## Log` MUST count as an
  edit to the record's agreed text.
- **FR-017**: The `architecture-decisions` skill MUST say that an amendment
  doesn't change a record's `## Threat model` section, and that a changed
  threat model is a new record that supersedes the old one.
- **FR-018**: The `opening-a-change` skill's list of guard refusals MUST say
  what to do for each new refusal and for an amended record on the unaccepted
  list.
- **FR-019**: The `testing-strategy` and `software-design-decisions` skills
  MUST keep a testing policy and a level-3 record on the supersede path, and
  MUST give a reason other than "an accepted record isn't edited". For a
  testing policy, the reason is that it's the bar every change's tests are
  judged against. For a level-3 record, it's that no check holds a PR for the
  user's accept of a change to one.

## Key Entities _(include if feature involves data)_

- **Accepted record**: a level-2 record under the arch root whose `status` is
  `accepted`. Its agreed text is everything except the `status` field and the
  `Log` entries, each a dated line plus any indented lines wrapped under it.
  The agreed text isn't the `decision_text` that
  `wfctl arch context` prints, which is the lead paragraph of `## Decision`
  only.
- **Log line**: one dated line in a record's `## Log`, such as `amended`,
  `accepted`, `superseded`, or `redrawn`. The `Log` only grows.
- **Merge base**: the commit where the branch left the trunk. The check reads
  the trunk's version of a record there.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: All 9 forms in the record's "Must keep catching" list are refused,
  each by its own test.
- **SC-002**: All 7 forms in the record's "Must let through" list pass, each by
  its own test or an existing one.
- **SC-003**: The guard and the pre-open step report the same problems for the
  same branch in every test that runs both.
- **SC-004**: No accepted record under the repository's arch root, including
  the 35 amended before this change, holds a PR that only appends a `Log`
  entry to it, on one line or wrapped.
- **SC-005**: The installed skill and its threat model reference contain no
  sentence saying an accepted record's body is never edited or immutable.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with new tests in `tests/test_amendment_records.py`,
  `tests/test_record_gate.py`, `tests/test_pre_open.py`,
  `tests/test_arch_accept.py`, and `tests/test_amendment_skill.py`, each
  behavior test failing before its code.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl install-skills`, then a walkthrough of the installed
  `architecture-decisions` skill and its threat model reference.
- One full `wfctl verify` before the PR, including the release note check for
  `changes/255.<category>.md`.

## Assumptions

- Pre-specify design context loaded from `specs/255-records-amended-vs-skill/design.md`.
- The user chose to allow amendments on 2026-12-06, over superseding each
  amended record, because git already keeps every earlier version of a record.
- Existing amended records stay as they are. The check reads only what a branch
  changes.
- The `review` job on GitHub doesn't run the record gate, and this change
  doesn't add it there.
