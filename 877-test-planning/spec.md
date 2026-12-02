# Feature Specification: Test planning before implementation

**Feature Branch**: `877-test-planning`
**Created**: 2026-12-01
**Status**: Draft
**Input**: `design.md` in this folder, written by brainstorm, and issue #877.

## Clarifications

### Session 2026-12-01

- Q: What does decompose do with an obligation that no sub-feature delivers? → A: Decompose stops and lists it under `Escalations`, and the maintainer decides.
- Q: Who may give an obligation the "accepted risk" disposition? → A: Only a person, named in the row with where they accepted it.
- Q: How is the plan's depth chosen? → A: The testing policy's exemption decides an exemption claim, the spec route gets a full plan, and the no-spec route gets a light one. A plan may go deeper than this, but never shallower.
- Q: At what severity does analyze report the two new findings? → A: HIGH for both, an obligation with no task or reused test and an input whose identity doesn't match.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Plan the tests for a spec change before its code (Priority: P1)

An agent working a change through the spec pipeline runs the `test-planning`
skill and gets a `test-plan.md` in the change's spec folder. The plan lists the
behaviors the change must show, the tests that show them, and the failure
families from #871 that apply. Each later step refines or reads the plan, so the
obligations reach the tasks and the code.

**Why this priority**: Every other story reads this plan. Without it, a
reviewer can't tell an omitted test from one that was never needed.

**Independent Test**: Run the skill on a cross-boundary feature and read the
plan. Each obligation has a source, a level, a disposition, and at least one
case, or a reason it has none.

**Acceptance Scenarios**:

1. **Given** a feature whose `design.md` and `spec.md` are written, **When**
   the agent runs `test-planning`, **Then** `test-plan.md` exists in the spec
   folder with obligations traced to the spec's requirements, the accepted
   records, and the testing policy.
2. **Given** one test that shows two obligations, **When** the plan is written,
   **Then** the case is listed once and names both obligations.
3. **Given** a spec that leaves out what happens in one situation, **When** the
   plan is written, **Then** the plan lists that gap under `Escalations` with
   who decides it, and no obligation states an outcome for it.
4. **Given** a plan with obligations, **When** the tasks step runs, **Then**
   every test task names the obligation IDs it carries.
5. **Given** a plan whose obligations aren't all carried by a task or a reused
   test, **When** analyze runs, **Then** it reports each one as a finding.

---

### User Story 2 - Plan the tests for a change that skips Spec Kit (Priority: P1)

An agent working a no-spec change, such as a localized bug or a docs edit, runs
`test-planning` from the design passes and gets a plan sized to the change. A
localized bug gets a light plan. A non-behavioral edit gets an exemption claim
that names the testing policy rule it relies on.

**Why this priority**: #623 requires a plan for both routes, and most changes
take the no-spec route.

**Independent Test**: Run the skill on a localized bug and on a typo fix, and
read both plans.

**Acceptance Scenarios**:

1. **Given** a no-spec change recorded with `wfctl spec none`, **When** the
   design passes reach step 4, **Then** the agent runs `test-planning` before
   writing the failing test.
2. **Given** a localized bug, **When** the plan is written, **Then** it has one
   obligation from the issue, one regression case that fails before the fix,
   the existing tests it reuses, and the failure families considered.
3. **Given** a typo fix in a document only people read, **When** the plan is
   written, **Then** it claims the exemption, names the policy rule, lists the
   existing checks that still run, and has no obligations.
4. **Given** a change under `wfctl/agents/`, **When** the plan is written,
   **Then** it doesn't claim the exemption.
5. **Given** a no-spec plan, **When** it's written, **Then** its `Assessment`
   reads as pending until an assessor writes it.

---

### User Story 3 - Detect that a plan's inputs changed (Priority: P2)

A later step can tell that the spec, the issue, a design file, or a policy
record changed after the plan was written, and sends the agent back to refine
the plan.

**Why this priority**: #877 requires that a material change to the inputs is
detectable. It depends on Story 1's plan.

**Independent Test**: Write a plan, edit one of its inputs, and run analyze.

**Acceptance Scenarios**:

1. **Given** a plan, **When** it's written, **Then** its `Inputs` table lists
   each input with its git blob id.
2. **Given** an input edited after the plan was written, **When** analyze runs,
   **Then** it reports the mismatch as a finding.
3. **Given** the same mismatch, **When** implement starts, **Then** it stops
   and sends the agent to `test-planning`.

---

### User Story 4 - Keep spanning obligations through decompose (Priority: P2)

When a feature is split into sub-features, each obligation goes to the
sub-feature that delivers it. An obligation that spans two sub-features goes to
the one that joins them.

**Why this priority**: #877 requires that decomposed work keeps its
cross-boundary obligations. It applies only to features that decompose.

**Independent Test**: Decompose a planned feature into two sub-features and
read the delivery map and both issue bodies.

**Acceptance Scenarios**:

1. **Given** a plan and a decomposition, **When** decompose runs, **Then**
   every `planned` obligation is assigned to exactly one sub-feature.
2. **Given** an obligation that spans two sub-features, **When** decompose
   runs, **Then** it goes to the sub-feature that joins them, and both issue
   bodies name it.

---

### User Story 5 - An independent assessor judges the plan (Priority: P3)

On the spec route, plan review reads `test-plan.md` and writes its
`Assessment` section. The planning agent never writes that section.

**Why this priority**: It reuses an existing step. #878 builds the full
assessment for both routes.

**Independent Test**: Run plan review on a planned feature and read the
`Assessment` section.

**Acceptance Scenarios**:

1. **Given** a plan, **When** plan review runs, **Then** it writes the
   `Assessment` section with its verdict and each gap it found.

---

### Edge Cases

- A step that needs the plan finds no `test-plan.md`. The step stops and runs
  `test-planning`, and doesn't read the missing file as nothing to test.
- No accepted testing policy applies to the branch. The plan's `Policy` section
  says so, the existing rules apply, and no exemption is assumed.
- A sub-feature branch runs `test-planning`. It reads and refines its parent's
  plan, since both resolve to the same spec folder.
- An obligation is withdrawn. Its ID stays, with the reason, and no later
  obligation reuses it.
- Rerunning `test-planning` on an unchanged plan doesn't renumber obligations
  or cases.
- Decompose finds an obligation that no sub-feature delivers. It stops, lists
  the obligation under `Escalations` with the maintainer as who decides, and
  doesn't assign it to a sub-feature by default.
- The planning agent finds an obligation it can't test. It marks the
  obligation escalated, since only a person can accept the risk.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST ship a `test-planning` skill and a `/test-planning`
  command that writes and refines `test-plan.md` in the folder
  `wfctl feature-paths` names, for both routes.
- **FR-002**: The plan MUST record its route and its depth: exemption claim,
  light, or full. The depth is an exemption claim only when the testing
  policy's exemption applies. Otherwise it's full on the spec route and light
  on the no-spec route. A plan MAY go deeper than this and MUST NOT go
  shallower.
- **FR-003**: The plan MUST have the sections `Inputs`, `Policy`,
  `Obligations`, `Cases`, `Failure families`, `Escalations`, `Assumptions`,
  `Completion criteria`, `Assessment`, and `Open clarifications`. A light plan
  or an exemption claim MAY say "None" in a section that has nothing.
- **FR-004**: Each obligation MUST have a stable ID, its source, the expected
  outcome, the test level, a disposition (planned, reused, exemption claimed,
  escalated, or accepted risk with who accepted it), and the cases that show
  it. An ID MUST NOT be reused. Only a person MAY accept a risk, and the row
  MUST name them and where they accepted it, such as an issue comment or a PR
  thread. The planning agent MUST NOT give that disposition on its own.
- **FR-005**: Each case MUST name every obligation it shows, and whether it's
  new or an existing test given as `path::name`. One case MAY show several
  obligations.
- **FR-006**: The plan MUST consider every failure family the skill ships,
  P1 to P11 from #871's evaluation, and any family the repository's testing
  policy adds. Each family is matched to a case or given the reason it doesn't
  apply.
- **FR-007**: The agent MUST NOT state an expected outcome that no input
  states. Each such gap MUST be listed under `Escalations` with who decides it.
- **FR-008**: An exemption claim MUST name the testing policy rule it relies
  on and the existing checks that still run. A change under `wfctl/agents/`
  MUST NOT claim the exemption.
- **FR-009**: The `Inputs` table MUST give each input's git blob id, computed
  with `cat <path> | git hash-object --stdin` for a file and from
  `wfctl issue content <n>`, which prints only the title and body, for the
  issue.
- **FR-010**: Brainstorm MUST seed the plan after `design.md`, and specify,
  clarify, and plan MUST refine it.
- **FR-011**: Tasks MUST give each test task the obligation IDs it carries.
- **FR-012**: Analyze MUST report an obligation with no task or reused test,
  and an input whose identity doesn't match. Both findings are HIGH.
- **FR-013**: Decompose MUST assign each `planned` obligation to one
  sub-feature, give a spanning obligation to the sub-feature that joins them,
  and name it in both issue bodies. When a `planned` obligation has no
  sub-feature that delivers it,
  decompose MUST stop and list it under `Escalations`.
- **FR-014**: Implement MUST compare the identities before writing code, stop
  on a mismatch, and hand each obligation to the test-writing guidance (#872).
- **FR-015**: Plan review MUST read the plan and write its `Assessment`
  section. The planning agent MUST NOT write that section.
- **FR-016**: Step 4 of `design-passes` MUST run `test-planning` before the
  failing test on the no-spec route.
- **FR-017**: A step that needs the plan and finds none MUST stop and run
  `test-planning`.
- **FR-018**: The skill MUST ship a reference for the plan contract, a
  reference for test design techniques and the failure families, and three
  examples drawn from real wfctl changes: a non-behavioral edit, a localized
  bug, and a cross-boundary feature.
- **FR-019**: The change MUST NOT add a pipeline step, a gate, a wfctl
  command, or a schema wfctl enforces, and every existing check MUST stay in
  force. The one exception is the `content` tracker verb, which
  `wfctl issue content` runs to print an issue's title and body for FR-009.
  It reads the issue and enforces nothing.
- **FR-020**: Changes to Spec Kit-derived `SKILL.md` files MUST go in their
  command wrappers instead.

## Key Entities

- **Test plan**: one `test-plan.md` per change in its spec folder. It holds
  the inputs, policy, obligations, cases, families, escalations, and the
  assessor's section.
- **Obligation**: one behavior the change must show, traced to a source.
- **Case**: one test, new or existing, that shows one or more obligations.
- **Escalation**: an expected behavior no source states, with who decides it.
- **Input identity**: the git blob id of an input when the plan was last
  refined.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: The three example plans differ in depth as their risk calls for:
  the exemption claim has no obligations, the localized bug has one to three,
  and the cross-boundary feature has an obligation for every requirement it
  traces.
- **SC-002**: In the cross-boundary example, at least one case shows two or
  more obligations and is listed once.
- **SC-003**: The cross-boundary walkthrough escalates at least one missing
  expected behavior.
- **SC-004**: Editing one input after the plan is written produces exactly one
  mismatch finding from analyze.
- **SC-005**: After decompose, 100% of `planned` obligations are assigned, and each
  spanning obligation appears in both sub-features' issue bodies.
- **SC-006**: The full test suite, ruff, mypy, and `wfctl doctor` pass with no
  check removed or loosened.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`
  pass. The tests that check skills ship and cross-reference cover the new
  skill and command.
- `uv run wfctl install-skills`, then `uv run wfctl doctor` reports no drift.
- Walk the installed skill through the three cases and keep each plan as the
  skill's reference examples.
- Edit an input of the cross-boundary plan and run analyze to see the
  mismatch.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- `plan-review` stands in as the assessor on the spec route until #878 ships.
- The failure families are defined in `docs/architecture/scans/871-evaluation.md`,
  a file other repositories don't have. The skill's reference carries each
  family's one-line definition and its test shape, citing #871, so the skill
  works in any repository.
- The records `test-plan-in-spec-folder` and `877-plan-records-input-identity`
  are proposed on this branch and are accepted before the PR opens.
