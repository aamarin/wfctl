# Feature Specification: Pre-code testing review

**Feature Branch**: `878-pre-code-testing-review`
**Created**: 2026-12-06
**Status**: Draft
**Input**: `design.md` in this folder, from `/speckit.brainstorm`, and issue #878.

## Clarifications

### Session 2026-12-06

- (Superseded by the next bullet.) Q: On the spec route, which findings does `Assessment` list? → A: Each open `TR` finding and each open `PR` finding that cites `test-plan.md` and carries no `TR` ID, written by the `/plan-review` reviewer after both reviews (FR-008). Basis: `commands/plan-review.md` §5.6 already writes it from plan review findings that cite the test plan; derived unattended.
- Revised after plan review PR-001: the first answer had the `/plan-review` reviewer write `Assessment` with plan review findings in it, which departs from `pre-code-testing-review.md` (the testing reviewer writes it) and `878-assessment-names-planned-part.md` (the `Reviewed` line is last). FR-008 now follows both records: the testing reviewer writes it on both routes from the `TR` findings, and plan review findings about the test plan stay in `plan-review.md`, where revise mode already sends them to `/test-planning`.
- Q: On the no-spec route, what keeps a BLOCKER stop in place after a session restart? → A: The `Assessment` keeps reading `gaps` with the BLOCKER listed, and step 4 doesn't go on while that holds and the planned part still matches (FR-022). Basis: the verdict is already on disk; derived unattended.
- Q: Does the testing review spend its own plan review round? → A: No, one `/plan-review` run is one round (FR-023). Basis: the level-2 record rules out a parallel approval process; derived unattended.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A spec-route test plan gets an independent testing review (Priority: P1)

A maintainer whose change goes through the spec pipeline runs `/plan-review`.
Before the plan review reads `plan.md`, a testing reviewer with a fresh context
reads `test-plan.md` against the spec, the issue, the accepted records, and the
testing policy. It writes `testing-review.md` with one finding per gap, and the
plan review carries each open finding into `plan-review.md` at the same
priority. The maintainer sees testing gaps in the same report, the same BLOCKER
count, and the same revise loop as every other plan finding.

**Why this priority**: The spec route is where cross-boundary features go, and
the plan review is the one point before tasks where a missing case costs a row
instead of a rewrite.

**Independent Test**: Run `/plan-review` on a feature whose test plan omits a
case for a requirement, and see a BLOCKER in `testing-review.md` and the same
finding in `plan-review.md`.

**Acceptance Scenarios**:

1. **Given** a test plan with no obligation for a requirement the spec states,
   **When** `/plan-review` runs, **Then** `testing-review.md` has an open
   BLOCKER finding that names the requirement, and `plan-review.md` carries it
   with the same priority and names its `TR` ID.
2. **Given** a test plan with no open gap, **When** `/plan-review` runs,
   **Then** `testing-review.md` records the identity of every input it read,
   and the testing reviewer writes the plan's `Assessment` as `adequate`, with
   the planned part's identity on its last line.
3. **Given** a test plan that states an expected outcome no source gives,
   **When** the testing reviewer runs, **Then** the finding names the
   obligation and who decides the outcome, and the reviewer doesn't change the
   plan.
4. **Given** open testing findings, **When** the plan review writes its scan
   file, **Then** the scan has a `Testing adequacy` coverage row marked
   `Outstanding`, and the verdict still depends only on open BLOCKER findings.

---

### User Story 2 - A no-spec change gets a proportionate pre-code assessment (Priority: P1)

An agent fixing a bug without a spec runs step 4 of the design passes. After
`/test-planning` writes a light plan, a testing reviewer with a fresh context
assesses it before the failing test is written. For a README edit whose plan
claims the testing policy's exemption, the reviewer checks only the claim. A
BLOCKER finding sends the plan back to `/test-planning` once, and a BLOCKER
still open after the reassessment stops the change before code.

**Why this priority**: No-spec changes have no assessor before code today, so
their plan's first reader is reading code already written against it.

**Independent Test**: Run step 4 on a seeded no-spec plan for a bug fix that
has no regression case, and see a BLOCKER, one reassessment, and a stop.

**Acceptance Scenarios**:

1. **Given** a light plan for a localized bug fix, **When** step 4 runs,
   **Then** `testing-review.md` and the plan's `Assessment` are written before
   the failing test.
2. **Given** an exemption-claim plan for a README edit, **When** the reviewer
   runs, **Then** it checks the claim against the testing policy's conditions
   and the paths the change edits, and reports no other part of the rubric.
3. **Given** a BLOCKER that `/test-planning` fixes in one refinement, **When**
   the reviewer reassesses, **Then** the finding reads `fixed` and the change
   goes on to the failing test.
4. **Given** a BLOCKER still open after one reassessment, **When** step 4
   continues, **Then** the agent stops before code and tells the person which
   finding is open and who decides it.
5. **Given** a no-spec plan, **When** the reviewer runs, **Then** it records
   `exceptions/spec.md` as an input and reports a contradiction between the
   no-spec reason and the plan's obligations, without answering the three spec
   questions.

---

### User Story 3 - A plan refined after its assessment is detected (Priority: P2)

After an assessment, `/test-planning` refines the plan because an input changed.
The next step that reads the plan recomputes the identity of the planned part,
the text above `## Assessment`, and finds that it no longer matches the
`Reviewed` line. On the spec route the step sends the agent to `/plan-review`,
and on the no-spec route step 4 reassesses. Writing `Assessment`,
`Open clarifications`, or `Implementation` doesn't change the identity.

**Why this priority**: Without this, a plan refined after review reads
`adequate` while carrying obligations nobody assessed (#912).

**Independent Test**: Assess a plan, edit an obligation, and recompute the
identity. Then edit only `Implementation` and recompute again.

**Acceptance Scenarios**:

1. **Given** an assessed plan, **When** an obligation row changes, **Then** the
   recomputed planned-part identity differs from the `Reviewed` line.
2. **Given** an assessed plan, **When** only `Implementation` or
   `Open clarifications` changes, **Then** the identity matches.
3. **Given** a plan refined after the review and an unchanged `plan.md`,
   **When** `/plan-review` chooses its mode, **Then** it chooses review, not
   revise.
4. **Given** a stale `Assessment` on the spec route, **When** implement checks
   the plan, **Then** it stops and says to run `/plan-review`.

---

### User Story 4 - A claimed exemption is checked against the policy (Priority: P2)

A plan claims the testing policy's no-behavior exemption. The testing reviewer
compares the claim with the policy's stated conditions and the paths the change
edits. A claim that meets them gets no finding. A claim that doesn't gets a
BLOCKER naming the maintainer as the person who decides, and the reviewer
neither grants nor refuses the exemption.

**Why this priority**: An exemption is the cheapest way for an agent to skip a
test, and the policy gives the decision to the maintainer.

**Independent Test**: Assess the non-behavioral example plan, then the same
plan with a path under `wfctl/agents/` added.

**Acceptance Scenarios**:

1. **Given** an exemption claim for a README and `docs/` edit, **When** the
   reviewer runs, **Then** it reports no finding about the claim.
2. **Given** an exemption claim for a change that edits `wfctl/agents/`,
   **When** the reviewer runs, **Then** it reports a BLOCKER that quotes the
   policy's exclusion and names the maintainer.
3. **Given** a plan whose depth is shallower than its route calls for with no
   exemption claimed, **When** the reviewer runs, **Then** it reports the depth
   as a finding.

---

### User Story 5 - The shared skill is ready for the post-code mode (Priority: P3)

#879 adds the post-code mode to the same `testing-review` skill after this
branch merges. It finds one section both modes use: the inputs and how to
identify them, the finding fields, the dispositions, and the authority limits.
A post-code heading names #879 and holds no rubric yet.

**Why this priority**: #879 runs in parallel and builds on this file, so a
layout it has to restructure costs both branches.

**Independent Test**: Read `SKILL.md` and find the shared section, the pre-code
section, and the post-code heading.

**Acceptance Scenarios**:

1. **Given** the shipped skill, **When** #879 adds its mode, **Then** it adds a
   section under the post-code heading and edits nothing in the pre-code
   section.

---

### Edge Cases

- `test-plan.md` is missing when the reviewer would run. The host runs
  `/test-planning` first, as the contract says, and the reviewer then runs.
- The host can't start a fresh-context reviewer. The reviewer runs in the
  current session, and the report's scope says it wasn't independent of the
  session that wrote the plan.
- A plan has no `## Assessment` heading. The planned part is the text above
  `## Open clarifications` or `## Implementation`, or the whole file when it has
  none of the three.
- An earlier `testing-review.md` exists. The reviewer keeps each earlier
  finding's ID and marks it `fixed` or `open`, and numbers new findings after
  the highest earlier ID.
- A finding cites both `plan.md` and `test-plan.md`. The plan review carries it
  as one finding, and its revise mode fixes the `plan.md` half and sends the
  other half to `/test-planning`, as it does today.
- No testing policy applies. The reviewer says so, and treats any exemption
  claim as one no policy grants.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST ship a `testing-review` skill whose `SKILL.md` has a
  section both modes use, a pre-code section, and a post-code heading that
  names #879 and holds no rubric.
- **FR-002**: The shared section MUST define the inputs the reviewer reads and
  how it identifies each one, the finding fields, the dispositions an
  obligation can have, and what the reviewer may not decide.
- **FR-003**: The reviewer MUST NOT edit the reviewed plan or any of its
  sources, state an expected behavior no source states, grant an exemption, or
  accept risk.
- **FR-004**: The pre-code rubric MUST examine requirement and risk coverage,
  invariants, expected outcomes and their sources, scenario selection and the
  techniques applied, test levels, reuse of existing tests, the failure family
  rows, completion criteria, and exemption claims.
- **FR-005**: The review's depth MUST follow the plan's depth: an exemption
  claim gets a check of the claim alone, a light plan gets the obligations its
  sources state and the five families a light plan considers first, and a full
  plan gets the whole rubric.
- **FR-006**: The reviewer MUST write `testing-review.md` in the spec folder,
  with a `Reviewed inputs` table naming each input and its identity, a review
  scope, and findings with IDs `TR-001` onwards that stay the same across
  reassessments.
- **FR-007**: Each finding MUST carry its ID, a priority of BLOCKER, MAJOR, or
  MINOR, a status of `open` or `fixed`, the obligation, case, family, or plan
  section it is about, the evidence, why it matters, and the smallest useful
  response. A finding about an outcome no source states MUST name who decides
  it.
- **FR-008**: The testing reviewer MUST write the plan's `Assessment` on both
  routes, reading `adequate` or `gaps`, with one bullet per open `TR` finding,
  and ending with the line `Reviewed: test-plan.md (planned part) <id> on
  <timestamp>`. A plan review finding that cites `test-plan.md` stays in
  `plan-review.md` and reaches the plan through revise mode, as it does today.
- **FR-022**: On the no-spec route, step 4 MUST NOT go on to the failing test
  while the plan's `Assessment` reads `gaps` with an open BLOCKER and its
  `Reviewed` line still matches the planned part, so a restarted session meets
  the same stop.
- **FR-023**: A `/plan-review` run that includes the testing review MUST count
  as one round under the existing review cap.
- **FR-009**: The planned part MUST be the text of `test-plan.md` before the
  first line reading `## Assessment`, `## Open clarifications`, or
  `## Implementation`, and its identity MUST be the git blob id of that text.
- **FR-010**: On the spec route, `/plan-review` MUST run the testing reviewer
  before the plan review method, in a fresh context where the host allows one,
  and the plan review MUST carry each open `TR` finding into `plan-review.md`
  at the same priority, naming the `TR` ID.
- **FR-011**: The plan review scan file MUST have a `Testing adequacy` coverage
  row, and its verdict rule MUST stay unchanged.
- **FR-012**: `/plan-review`'s input check MUST compare the planned part's
  identity with the one the last testing review recorded, and a mismatch MUST
  choose review mode.
- **FR-013**: On the spec route, implement MUST stop when the planned part's
  identity doesn't match the `Assessment` and say to run `/plan-review`.
- **FR-014**: On the no-spec route, step 4 of the design passes MUST run the
  testing reviewer after `/test-planning` and before the failing test, in a
  fresh context where the host allows one.
- **FR-015**: On the no-spec route, an open BLOCKER MUST send the plan back to
  `/test-planning` with the findings once, followed by one reassessment, and a
  BLOCKER still open after it MUST stop the change before code with the
  finding and who decides it reported to the person.
- **FR-016**: On the no-spec route, the reviewer MUST record `exceptions/spec.md`
  as an input and report a contradiction between the no-spec reason and the
  plan, and MUST NOT answer the three spec questions.
- **FR-017**: The no-spec pending line MUST read "Pending: the testing review
  hasn't assessed this plan yet." in the plan contract, the design passes, and
  every no-spec example plan.
- **FR-018**: The skill MUST ship example reports for a light plan and an
  exemption claim, drawn from the test-planning skill's no-spec examples.
- **FR-019**: The skill, `/plan-review`, and step 4 of the design passes MUST
  each say that a report's existence isn't a pass and that `adequate` doesn't
  mean the tests pass.
- **FR-020**: Every wrapper that recomputes the planned-part identity MUST
  grant the command it runs, and no grant MUST allow an in-place edit.
- **FR-021**: The plan review method's `SKILL.md`, the review cap, revise mode,
  plan walkthrough, and the existing pipeline readers MUST behave as before, and
  wfctl's Python code MUST NOT change beyond comments and help text.

## Key Entities _(include if feature involves data)_

- **Testing review report** (`testing-review.md`): what the testing reviewer
  found in one test plan, with the inputs it read and their identities.
  Replaced whole on each run, with finding IDs carried forward.
- **Finding** (`TR-NNN`): one gap in the plan, with its priority, status, the
  plan element it is about, its evidence, and its response.
- **Planned part**: the text of `test-plan.md` that the planning agent wrote,
  above the first of the three later sections. Its blob id is what the
  `Assessment` names.
- **Assessment**: the plan's section that only the testing reviewer writes,
  holding `adequate` or `gaps`, the open findings, and the planned part's
  identity.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A plan seeded with one missing regression case gets exactly one
  open BLOCKER citing that obligation, in 1 of 1 walkthrough runs on each
  route.
- **SC-002**: An exemption claim for a change under `wfctl/agents/` gets a
  BLOCKER naming the maintainer, and a claim for a README edit gets 0 findings.
- **SC-003**: Editing one obligation after an assessment changes the
  planned-part identity, and editing only `Implementation` changes it in 0 of
  the runs.
- **SC-004**: An exemption-claim review report holds no finding about obligations,
  cases, or families, since the plan has none.
- **SC-005**: Every existing plan review test passes unchanged, and wfctl's
  Python code changes only in comments and help text.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`
  all pass, with new tests pinning the skill's presence, its sections, its
  references, the host wrappers' text and grants, and the pending line.
- `uv run wfctl install-skills`, then run the installed skill on seeded plans
  for each acceptance scenario in User Stories 1 - 4, and record the results in
  the test plan's `Implementation` and the PR body's Test Details.
- `uv run wfctl doctor` reports no drift after install.
- `wfctl verify` passes once in full before the PR.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- Claude Code can start a fresh-context subagent for the reviewer, as
  `/plan-review` already assumes.
- The planning agent keeps the contract's section order, so the planned part
  holds every obligation.
- One reassessment on the no-spec route is enough for a fixable finding,
  because a no-spec change is small. A finding still open is usually one a
  person has to decide.
