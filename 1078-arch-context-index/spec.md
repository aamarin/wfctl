# Feature Specification: Session start prints an index of the records

**Feature Branch**: `1078-arch-context-index`
**Created**: 2026-12-13
**Status**: Draft
**Input**: `design.md` in this folder, from issue #1078

## Clarifications

### Session 2026-12-13

- Q: What do the two lead lines say? → A: The text in `design.md`'s level-1 walkthrough. The first reads "Every record that binds every change prints in full:". The second reads "Every other record that applies prints as an index entry. Before work in a context, run `wfctl arch context` and read the decision of each entry naming that context:". Basis: `design.md` level 1, unattended run.
- Q: In what order do the entries print within each group? → A: In the order the default form prints them, which is the order the records load. Basis: FR-002 and SC-002 compare the two forms, and the default form's order is the one an agent already reads; unattended run.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A session starts with less architecture context and every record still named (Priority: P1)

When a session starts, the agent runs `wfctl arch context --index`. It reads
the full decision of each record that binds every change, and one index entry
for every other record that applies to the branch. The entry gives the slug, the
contexts the record governs, and its title, so the agent can see which records
apply to the work it's about to do.

**Why this priority**: This is the saving the issue asks for. The session start
repeats 8 - 17 times per worktree, and today it prints about 7,100 tokens on a
branch with no `design.md`.

**Independent Test**: Run `wfctl arch context --index` in a repository with
records of each kind, and compare the slugs it prints with the slugs `wfctl
arch context` prints.

**Acceptance Scenarios**:

1. **Given** an accepted record with no `governs` field, **When** the agent runs
   `wfctl arch context --index`, **Then** the record's decision prints in full.
2. **Given** an accepted record whose `governs` field names only contexts on the
   domain page, and the record applies to the branch, **When** the agent runs
   `--index`, **Then** the record prints one entry with its slug, its contexts,
   and its title, and its decision doesn't print.
3. **Given** an accepted record whose `governs` field names something that isn't
   on the domain page, **When** the agent runs `--index`, **Then** the record's
   decision prints in full.
4. **Given** any branch state, **When** the agent runs `--index` and the default
   form, **Then** both print the same set of slugs, and the same header, footer,
   and `Views` block.

---

### User Story 2 - The steps that apply records still read their decisions (Priority: P1)

When a pipeline step that applies records starts, such as design, test
planning, or code review, the agent runs `wfctl arch context` and reads every
applicable decision in full, as it does today.

**Why this priority**: Without it, the index would leave the agent with titles
at the moment a decision shapes the work.

**Independent Test**: Run `wfctl arch context` before and after the change on
the same branch and compare the output.

**Acceptance Scenarios**:

1. **Given** any branch, **When** the agent runs `wfctl arch context` without
   `--index`, **Then** the output is the same as before this change.

---

### User Story 3 - The start-session skill uses the index and explains it (Priority: P2)

The `start-session` skill's step 2 runs `wfctl arch context --index` and tells
the agent what the two forms mean. A full entry binds every change. An index
entry binds the work in its contexts, and the agent reads its decision with
`wfctl arch context` before that work.

**Why this priority**: The option saves nothing until the session start uses it.

**Independent Test**: Install the skills and read step 2 of the installed
`start-session` skill.

**Acceptance Scenarios**:

1. **Given** the installed skills, **When** an agent follows `start-session`
   step 2, **Then** it runs `wfctl arch context --index`.

---

### Edge Cases

- If the domain page has no name list, wfctl can't check whether a `governs`
  field names a real context, so `--index` prints every record in full, the
  same as the default form.
- If the branch's `Contexts` line names something off the domain page, every
  record applies, as today, and each record is still split by its own
  `governs` field.
- If no record binds every change, the lead line for full entries doesn't
  print. If every record binds every change, neither lead line prints, and the
  output equals the default form's.
- If a record has no `# ` heading, its index entry prints the slug and the
  contexts with no title.
- If there are no accepted records, `--index` prints today's `no accepted
  decisions` text.
- `--index` combines with `--all`, which selects every accepted record.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `wfctl arch context` MUST accept an `--index` option.
- **FR-002**: With `--index`, wfctl MUST select the records it prints with the
  same function the default form uses, so both forms print the same set of
  slugs for the same branch and options.
- **FR-003**: With `--index`, a record that binds every change MUST print its
  decision exactly as the default form prints it. A record binds every change
  when it has no `governs` field, or when its `governs` field names something
  that isn't on the domain page.
- **FR-004**: With `--index`, every other record MUST print one entry: its slug
  followed by its `governs` contexts in parentheses, and its title on the next
  line, indented. The title is the record's first `# ` heading. Within each
  group, entries print in the order the default form prints them.
- **FR-005**: The test for "binds every change" MUST be the same predicate
  `select` uses to keep a record on every branch, so the two can't disagree.
- **FR-006**: With `--index`, the full entries MUST print first under one lead
  line, and the index entries after them under a second lead line. The second
  lead line MUST tell the agent to run `wfctl arch context` and read an entry's
  decision before work in its contexts. The two lead lines are the ones under
  Clarifications. A lead line MUST NOT print over an empty group. If the index
  group is empty, neither lead line prints, so the output equals the default
  form's.
- **FR-007**: With `--index`, the header, the footer lines, and the `Views`
  block MUST be the ones the default form prints.
- **FR-008**: If the domain page has no name list, `--index` MUST print the same
  output as the default form.
- **FR-009**: Without `--index`, `wfctl arch context` MUST print exactly what it
  prints today.
- **FR-010**: The `start-session` skill's step 2 MUST run `wfctl arch context
  --index`, and explain the two forms and when to read the full decisions.
- **FR-011**: `docs/reference.md` MUST describe `--index`.

## Key Entities _(include if feature involves data)_

- **Full entry**: a record that binds every change, printed with its decision.
- **Index entry**: any other applicable record, printed as its slug, contexts,
  and title.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: On this repository's `main`, the session start's record output
  for a branch with no `design.md` drops from about 28,500 characters to about
  14,000 or fewer.
- **SC-002**: For every branch state tested, the `--index` slug set equals the
  default form's slug set, so no record is left out.
- **SC-003**: Fresh agents given two historical tasks with the `--index` output
  name the records the task needs as often as agents given the default output.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- New integration tests in `tests/test_remaining_commands.py` for each
  acceptance scenario of User Story 1 and each edge case, and the existing
  `test_arch_context_*` tests unchanged for User Story 2.
- A unit test in `tests/test_contexts.py` showing the new predicate agrees with
  `select`.
- A test in `tests/test_start_session_commands.py` for User Story 3, then
  `uv run wfctl install-skills` and a read of the installed step.
- Before and after output measured on this branch, and a comparison with fresh
  agents, recorded in `test-plan.md`'s `Implementation` section.

## Assumptions

- Pre-specify design context loaded from `specs/1078-arch-context-index/design.md`.
- Every record's title is its first `# ` heading outside a fence, as on `main`
  today.
- The session report's `Records` line, end-session, and the review skills are
  out of scope, since #434, #354, and #1167 own them.
