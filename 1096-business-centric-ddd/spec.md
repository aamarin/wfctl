# Feature Specification: Finish the domain-modeling skill comparison

**Feature Branch**: `1096-business-centric-ddd`
**Created**: 2026-12-15
**Status**: Draft
**Input**: `design.md` in this folder, and the first work package of #1096

This change adds the guidance `model-the-domain` is missing, and brings its routing record up to date. It changes skill text, one template, one architecture record, and tests. It changes no wfctl command, pipeline step, or gate.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Model a domain event (Priority: P1)

An agent modeling a capability finds that something happened which another part of the system has to react to. The skill tells the agent whether to name an event, and what to write down about it.

**Why this priority**: Events are the largest gap. The skill has one table row about them today.

**Independent Test**: Run a Tactical round on the installed skill with one case that needs an event and one that doesn't.

**Acceptance Scenarios**:

1. **Given** a rule where confirming a booking makes billing act later, **When** the agent runs the Tactical depth, **Then** the model names a past-tense event, the facts it carries, and what the consumer does when it arrives late, twice, or out of order.
2. **Given** that the consumer is in another context, **When** the agent names the event, **Then** it appears on the Context Map as a contract between the two contexts.
3. **Given** a change that nothing else reacts to, **When** the agent runs the same depth, **Then** no event is added.

### User Story 2 - Pick a sketch, or none (Priority: P2)

An agent has a question about the model and needs to know which sketch answers it, or that a sentence is enough.

**Why this priority**: The sketches exist already. Only the choice between them is missing.

**Independent Test**: Read the table with a question about transaction boundaries, and one about a single term's meaning.

**Acceptance Scenarios**:

1. **Given** a question about what must stay consistent together, **When** the agent reads the table, **Then** it picks the Aggregate sketch.
2. **Given** a question that one sentence or a table answers, **When** the agent reads the table, **Then** it draws nothing.

### User Story 3 - Keep an accepted page current (Priority: P2)

A change alters what a modeled term means. The agent knows to update the domain page in the same PR, which lines wfctl reads, and which edits need a person.

**Why this priority**: An outdated page sends the next agent to the wrong boundary, and a broken header line silently turns off context selection.

**Independent Test**: Follow the text on a page whose term changes, and on a change that alters no term.

**Acceptance Scenarios**:

1. **Given** a change that alters a modeled term, **When** the agent finishes it, **Then** the same PR updates the page's affected entries and its `Last checked against the code` line.
2. **Given** a change that adds, renames, or removes a context, **When** the agent edits the page, **Then** it asks the person to accept the change, and records the answer on an `Amended` line.
3. **Given** a change that alters no modeled term, **When** the agent finishes it, **Then** the page isn't edited.

### User Story 4 - See what was left out, and why (Priority: P3)

A maintainer checks whether a chapter or a part of the original draft was covered, dropped on purpose, or is still open.

**Why this priority**: Most of this exists. It needs to match the new text.

**Independent Test**: Look up Domain Events, Highlighted Core, and the draft's eight gates.

**Acceptance Scenarios**:

1. **Given** the source map, **When** the maintainer looks up Domain Events, **Then** it names the section that carries them.
2. **Given** the routing record, **When** the maintainer reads its Consequences, **Then** each part given up from the draft is listed with its owner, and no claim contradicts the code.

### Edge Cases

- If a repository has no domain page, the maintenance text asks for nothing.
- If a page's `State` is `reflects accepted records`, wfctl ignores its names. The text says so, since the template offers that value.
- If two worktrees edit the same page, this change gives no method. A later work package of #1096 covers it.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `references/process.md` §4 MUST say when a fact earns a domain event, and that a fact nothing reacts to doesn't.
- **FR-002**: It MUST say what an event records: a past-tense name, the identity it's about, when it happened, and the facts a consumer needs.
- **FR-003**: It MUST ask what the consumer does with a late, repeated, or out-of-order event, and what happens if the event is lost after the change is saved.
- **FR-004**: It MUST say that an event crossing a context is a contract on the Context Map, and that naming an event doesn't require a message broker or Event Sourcing.
- **FR-005**: `references/visual-language.md` MUST map each question to one of its existing sketches, and include a row for drawing nothing.
- **FR-006**: `references/evidence.md` MUST list the header lines wfctl reads, and say that it reads names only from a page whose `State` is exactly `accepted`.
- **FR-007**: `references/evidence.md` MUST say when an accepted page is updated, what is updated, and which edits need a person's acceptance. It MUST say that a change altering no modeled term leaves the page alone.
- **FR-008**: The template MUST offer an optional `Amended` line, and a page that uses it MUST still give wfctl the same names.
- **FR-009**: `references/source-map.md` MUST name where Domain Events are carried, and mark Highlighted Core, Cohesive Mechanisms, and Segregated Core as still open, since the distillation package of #1096 covers them.
- **FR-010**: The record `level-2-routes-by-what-is-contested` MUST keep its decision, name the context it governs, and make no claim the code contradicts.
- **FR-011**: The change MUST add no reference file, pipeline step, gate, or required output.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Each of the five topics in #1096's first work package has one named home. Departures have two that don't overlap: `source-map.md` for the books, and the routing record for the draft. Any other file that mentions a topic points to its home.
- **SC-002**: In the walkthrough, the case that needs no event produces no event and no sketch.
- **SC-003**: The skill's installed text grows by 100 lines or fewer, and `SKILL.md` by 5 or fewer.
- **SC-004**: `wfctl arch check-accept level-2-routes-by-what-is-contested` passes.

## Validation Strategy _(mandatory)_

1. New tests pin each required passage by section, and one runs a filled template with an `Amended` line through the code that reads context names. Each one fails before its text is written.
2. `uv run wfctl install-skills` and `uv run wfctl doctor`, then the walkthrough on the installed skill.
3. `uv run wfctl verify` once before the PR.

## Clarifications

### Session 2026-12-15

- Q: Where does the finished comparison live? → A: In `source-map.md` for the books and in the routing record for the draft. Basis: `source-map.md` already says it's for a maintainer checking whether a chapter was covered, and a third copy would drift.
- Q: Does the change remove `reflects accepted records` from the template's `State` line? → A: No. The text states what it does. Basis: a page can be current without its context names being accepted, and removing a value could affect pages in other repositories.
- Q: Can departures have two homes? → A: Yes, split by source, as SC-001 says. Basis: plan review PR-017, and the last line of `source-map.md` already points to the record.
- Q: Does wfctl check that a page is current? → A: No. Basis: #743, #470, and #1158 already cover checks on this page.
