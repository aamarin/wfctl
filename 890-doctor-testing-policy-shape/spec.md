# Feature Specification: doctor and accept report a testing policy that isn't shaped like one

**Feature Branch**: `890-doctor-testing-policy-shape`
**Created**: 2026-12-04
**Status**: Draft
**Input**: Issue #890, and `design.md` in this folder.

## Clarifications

### Session 2026-12-04

- Q: Is `## Open decisions` part of a policy's shape? → A: No. Basis: section 10 of the `testing-strategy` skill and issue #890 both name only `## Rules`, `## Exemptions`, `## Adds`, and `## Relaxes`. The template asks for `## Open decisions`, but a record without one is still a policy, not a misnamed record.
- Q: Does `wfctl arch accept` refuse an accepted policy that isn't shaped like one when it's accepted again or its drawing is signed off again? → A: Yes. Basis: the person agrees to the whole record again on those paths, and `accept_blockers` already runs its threat-code checks on them for that reason (FR-008).

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Doctor reports a malformed policy (Priority: P1)

A maintainer, or an agent starting a session, runs `wfctl doctor`. If a
`testing-policy*` record in the arch root isn't shaped like a policy, doctor
names the record and each problem with it, and says how to fix it.

**Why this priority**: Doctor runs at the start of every session, so it's where
a record written by hand or by another agent gets checked. Currently, only the
`testing-strategy` skill checks the shape, and only when someone runs it.

**Independent Test**: Write a malformed `testing-policy-x.md`, run `wfctl doctor`,
and read its output and exit code.

**Acceptance Scenarios**:

1. **Given** an accepted `testing-policy-x` with an `owner` key in its
   frontmatter, **When** doctor runs, **Then** it prints an error naming the
   record and `owner`, and exits 1.
2. **Given** a proposed `testing-policy` with no `## Exemptions` section,
   **When** doctor runs, **Then** it prints a warning naming the record and the
   missing section, and exits 0 if nothing else is wrong.
3. **Given** a well-shaped repo-wide policy and a well-shaped area policy,
   **When** doctor runs, **Then** it prints nothing about either.

### User Story 2 - Accept refuses a malformed policy (Priority: P1)

A maintainer runs `wfctl arch accept` on a proposed `testing-policy*` record that
isn't shaped like a policy. The command refuses, names each problem, and writes
nothing. `wfctl arch check-accept` gives the same refusal, and the list of
records ready to accept leaves the record out.

**Why this priority**: Once a record is accepted it can't be edited, so a
malformed policy that gets through accept stays in force until a second record
supersedes it.

**Independent Test**: Write a malformed proposed policy, run `wfctl arch
check-accept` on it, and check that the file is unchanged.

**Acceptance Scenarios**:

1. **Given** a proposed area policy that carries `## Rules`, **When** the
   maintainer runs `wfctl arch accept` on it, **Then** the command exits 1,
   names the `## Rules` problem, and leaves the file unchanged.
2. **Given** the same record, **When** `wfctl arch accept` runs with no record
   named, **Then** the listing of records ready to accept leaves it out.

### Edge Cases

- A record whose name doesn't start with `testing-policy` is never checked for a
  policy's shape.
- A `superseded`, `rejected`, or `retired` policy record, or one whose status
  wfctl doesn't recognise, is never checked.
- A `governs` line with an empty value still makes the record an area policy.
- A heading inside a fenced code block isn't a section.
- A record with several problems gets one line for each.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: A policy record is a record whose name starts with
  `testing-policy` and whose status is `proposed` or `accepted`. Only policy
  records are checked for a policy's shape.
- **FR-002**: A policy record has a problem for each frontmatter key other than
  `status`, `diagram`, `governs`, and `supersedes`, and the problem names the key.
- **FR-003**: A policy record with no `governs` line in its frontmatter is a
  repo-wide policy. It has a problem for a missing `## Rules` section, and
  another for a missing `## Exemptions` section.
- **FR-004**: A policy record with a `governs` line is an area policy, whatever
  the line's value. It has a problem for a missing `## Adds`, a missing
  `## Relaxes`, a `## Rules` it carries, and an `## Exemptions` it carries.
- **FR-005**: A section is a `## ` heading outside a fenced code block, matched
  without regard to case, as the record's other sections already are.
- **FR-006**: `wfctl doctor` reports each problem on a proposed policy as a
  warning, and on an accepted one as an error, so doctor exits 1 while an
  accepted policy is malformed.
- **FR-007**: Each doctor line names the record, the problem, and the fix. The
  fix for a proposed record is to give it a policy's shape or rename it so its
  name doesn't start with `testing-policy`. The fix for an accepted record is a
  record that supersedes it, since an accepted record isn't edited or renamed
  (`records-hold-testing-policy`, and sections 6 and 12 of the skill).
- **FR-008**: `wfctl arch accept` and `wfctl arch check-accept` refuse a policy
  record with any problem, print every problem, and write nothing. This holds
  for a re-accept or a redraw of an accepted policy too.
- **FR-009**: The listing that `wfctl arch accept` prints when no record is
  named leaves out a policy record with a problem.
- **FR-010**: wfctl's verdict matches the `testing-strategy` skill's section 10
  on every record: the skill's two template skeletons and wfctl's own committed
  policies have no problems.
- **FR-011**: `wfctl arch check` doesn't change.
- **FR-012**: The brainstorm step's design gate holds a branch that adds a
  proposed policy record with a problem, and names the first problem as the
  reason, the same as it does for any record `wfctl arch accept` would refuse.
- **FR-013**: The test suite reads a policy's shape through wfctl's check, not
  through a copy of the rule, and checks that section 10 of the skill names
  exactly the keys and sections wfctl checks.

## Key Entities _(include if feature involves data)_

- **Policy record**: a record in the arch root whose name starts with
  `testing-policy`. It's repo-wide when it has no `governs` line, and an area
  policy when it has one.
- **Shape problem**: one way a policy record differs from a policy's shape, with
  the fix that goes with the record's status.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Each of the four rules in issue #890 has a record that breaks it,
  and doctor reports that record.
- **SC-002**: A malformed proposed policy can't be accepted with `wfctl arch
  accept`.
- **SC-003**: Doctor reports nothing on this repository's own records, so the
  check adds no noise to a healthy repo.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- Unit tests on the shape check for each rule, each status, the fenced heading,
  and the empty `governs` line.
- CLI tests on `wfctl doctor`, `wfctl arch accept --dry-run`, `wfctl arch
  check-accept`, and the accept listing.
- A test holding the skill's template skeletons and wfctl's committed policies
  against wfctl's check.
- `uv run wfctl doctor` on this repository exits 0.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- #959 changes how a heading inside an HTML comment is read. This check reads
  sections through the same walk, so it picks up that change with no edit.
