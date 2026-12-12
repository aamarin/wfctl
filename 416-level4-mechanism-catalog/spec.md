# Feature Specification: One pattern-selection skill for every language

**Feature Branch**: `416-level4-mechanism-catalog`
**Created**: 2026-12-06
**Status**: Draft
**Input**: User description: "From design.md: one language-neutral pattern-selection skill replaces python-pattern-selection, with references for Python, TypeScript and C++17+ (the last two marked unvalidated); design-levels §4 names one route in every language."

## Clarifications

### Session 2026-12-06

- Q: When does a reference's unvalidated note come off? → A: When a consuming
  repository uses the reference on a real level-4 decision, a later change
  removes the note and names that decision in its PR. Until then the note
  stays, and nothing removes it on a schedule. Basis: the record's Consequences
  and design.md's Key Assumptions, which name a consuming repository's use as
  the validating event; #121 says cards are written from use.
- Q: Does the skill's description name the languages it has references for? →
  A: No. It says the skill applies in any language and leaves the languages to
  the route table. Basis: the record's Owns truth, which says a description
  can't select a language, and FR-002, which puts the selector in the route
  table; naming three languages would read as excluding Go or Rust, which still
  get the core.

## User Scenarios & Testing _(mandatory)_

The user here is an agent implementing a change at level 4 of `design-levels`,
after the boundary is settled and before the code is written. The second user is
the maintainer of a repository that installs wfctl's skills.

### User Story 1 - A TypeScript implementer gets mechanism guidance (Priority: P1)

An agent writing TypeScript reaches level 4. Today it reads `clean-code` and
then meets only the two checks that run after the code exists. After this
change, `design-levels` §4 sends it to `pattern-selection`. The skill's route
table sends a TypeScript file to the TypeScript reference, and the agent reads
that reference beside the neutral core before choosing a mechanism.

**Why this priority**: This is the gap #416 names. A consuming repository hit it
on a TypeScript screen, and it's why the change exists.

**Independent Test**: Install the skills, follow §4 for a TypeScript file, and
check that the route reaches `pattern-selection` and its TypeScript reference,
and that the reference says at the top it hasn't been used by a consuming
repository yet.

**Acceptance Scenarios**:

1. **Given** an installed tree, **When** an agent reads `design-levels` §4 for a
   TypeScript change, **Then** §4 names `pattern-selection` as the mechanism
   route.
2. **Given** the agent opens `pattern-selection`, **When** it reads the route
   table, **Then** a row sends TypeScript to `references/typescript.md`.
3. **Given** the agent opens `references/typescript.md`, **When** it reads the
   start of the file, **Then** the file says it's unvalidated before any advice.

---

### User Story 2 - A departure gets written down in any language (Priority: P1)

An agent in any language departs from one of the constraints, such as adding a
Repository wrapper over an ORM session. The skill tells it where the departure
goes: the commit message for a one-off, or a note under
`<arch-root>/implementation/` when the next reader of the code will ask why.
The route is the same in every language, because the core states it once.

**Why this priority**: The issue's comment shows that without this route, no
implementation note can be written outside Python, and an empty folder looks
the same as a change that needed none.

**Independent Test**: Read the core and each reference, and check that the core
states the departure route and its Verification line, and that no reference
states a second one.

**Acceptance Scenarios**:

1. **Given** a C++ change that departs from a constraint, **When** the agent
   reads `pattern-selection`, **Then** it finds the same departure route a
   Python change finds.
2. **Given** any reference, **When** it's read in full, **Then** it adds no gate,
   no verdict, and no departure section of its own.

---

### User Story 3 - Python keeps what it had (Priority: P2)

An agent writing Python reaches level 4. It reads `pattern-selection` and then
`references/python.md`. Every constraint, red flag, and source the Python skill
carried is still there, in the core or in the Python reference.

**Why this priority**: Python is the language this repository exercises every
day, and the rename shouldn't lose any of its guidance.

**Independent Test**: Compare the old skill's constraints, red flags, sources,
and Verification items with the union of the new core and the Python
reference.

**Acceptance Scenarios**:

1. **Given** the old `python-pattern-selection`, **When** each constraint and red
   flag is looked up in the new skill, **Then** each one is in the core or in
   `references/python.md`.
2. **Given** a Python change that creates a package, **When** the agent reads
   §4, **Then** `python-package-layout` is still named beside `pattern-selection`.

---

### User Story 4 - A consuming repository moves to the new name (Priority: P2)

A repository installed the old skill. Its maintainer runs `install-skills
--prune`. The old skill and its Claude mirror are removed, `pattern-selection`
is installed in its place, and the release note names the new command.

**Why this priority**: The rename changes a name existing users rely on, and a
leftover copy would match every Python change alongside the new skill.

**Independent Test**: In a scratch repository with the old skill installed, run
the new `install-skills --prune` and list both skill folders.

**Acceptance Scenarios**:

1. **Given** a repository with `python-pattern-selection` installed and
   mirrored, **When** `install-skills --prune --agent claude` runs from this
   branch, **Then** no `python-pattern-selection` folder or command remains,
   and `pattern-selection` is installed and mirrored.

---

### Edge Cases

- If the language has no reference, such as Go or Rust, the route table's last
  row sends the agent to the core alone, and the core still applies.
- If the code is C++ older than C++17, the C++ reference says which of its
  notes need C++17, and the core still applies.
- If a repository has several languages, the agent picks the reference by the
  file it's editing, so a Vue component and a shell script in the same change
  each get their own row.
- If a file mixes languages, such as a Vue single-file component with
  TypeScript inside it, the agent reads the reference for the language the
  mechanism is written in.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST ship one skill, `pattern-selection`, in place of
  `python-pattern-selection`, with its command wrapper renamed to match.
- **FR-002**: The skill MUST open with a route table keyed on the language of
  the file being edited, with one row per reference and a last row for a
  language with no reference.
- **FR-003**: The skill's core MUST hold the Overview, When to Use, Authority,
  Writing down a departure, the constraints phrased for any language, the red
  flags that apply in any language, Common rationalizations, and Verification.
- **FR-004**: The skill MUST ship three references: Python, TypeScript, and
  C++17 and later. Each holds only what its language changes about the core:
  which constraints its features make cheaper or costlier, its own red flags,
  and its sources.
- **FR-005**: The TypeScript and C++ references MUST say, before any advice,
  that no consuming repository has used them on a real decision yet, and what
  would count as that use. The note comes off only in a later change that
  names such a decision.
- **FR-006**: No reference MAY add a gate, a verdict, or a departure route of
  its own.
- **FR-007**: Every constraint, red flag, source, and Verification item the
  Python skill carried MUST be in the new core or the Python reference.
- **FR-008**: `design-levels` §4, its level-4 gate row, and its "Where the levels
  land" bullet MUST name `pattern-selection` as the mechanism route in every
  language, and the sentence saying no other language has one MUST go.
- **FR-009**: `design-passes`, `python-package-layout`, and
  `model-the-domain`'s source map MUST name `pattern-selection` where they named
  the old skill.
- **FR-010**: `pattern-selection` MUST be mirrored to the Claude layer, and the
  old name MUST be in neither the mirror set nor any shipped file.
- **FR-011**: This repository's `.gitignore` MUST ignore the bob layer's copy of
  the new skill, and drop both old entries. Bob installs no commands, so no
  command entry is added.
- **FR-012**: The skill MUST create no verdict vocabulary, run no design loop,
  and route to neither record skill, and its description MUST stay inside
  `architecture-design`'s "local pattern selection" exclusion. The description
  says the skill applies in any language and names no language.
- **FR-013**: The branch MUST commit `changes/416.change.md`, naming the new
  command for users of the old one.

## Key Entities _(include if feature involves data)_

- **Neutral core**: `pattern-selection/SKILL.md`. The method, the constraints,
  and the departure route that apply in every language.
- **Language reference**: one file under `pattern-selection/references/` per
  language. It holds what that language changes about the core and nothing
  that replaces it.
- **Route table**: the table at the top of the core that maps a file's language
  to its reference.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An agent following §4 for a Python, TypeScript, or C++ file
  reaches that language's reference in two reads: §4, then the route table.
- **SC-002**: Zero files under `wfctl/agents/` name `python-pattern-selection`.
- **SC-003**: All 13 constraints and all 14 red flags of the old skill appear in
  the core or the Python reference.
- **SC-004**: Within the skill, the departure route is stated in exactly one
  file, the core. Other skills that mention it point at the core.
- **SC-005**: After `install-skills --prune` in a repository that had the old
  skill, zero `python-pattern-selection` paths remain under `.agents/` or
  `.claude/`.

## Validation Strategy _(mandatory)_

1. `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
2. New tests in `tests/test_skill_cross_references.py` that read §4's route,
   the route table's links, the unvalidated note, the single departure route,
   the refactor pass's route, and the description, each committed failing
   before the change that makes it pass.
3. The mirror pin in `tests/test_install_skills.py`, changed to the new name.
4. A walkthrough of `install-skills --prune` in a scratch repository that had
   the old skill.
5. A walkthrough of the installed skill on a Python mechanism choice, checking
   each path and command it names.
6. `git check-ignore` on the new bob paths.
7. One full `wfctl verify` before the PR.

## Assumptions

- Pre-specify design context loaded from `design.md` in the spec folder.
- The user chose the shape and the three languages on 2026-12-06. The level-2
  record that carries the shape supersedes an accepted one, so the user
  accepts it before the PR opens.
- No copy of the C++ or TypeScript sources is on hand, so those references
  state language facts and cite no page or guideline number.
- `python-package-layout` stays Python-only and out of scope.
