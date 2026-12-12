# Feature Specification: PR descriptions lead with value and evidence

**Feature Branch**: `1109-pr-value-evidence`
**Created**: 2026-12-09
**Status**: Draft
**Input**: Issue #1109, and the design in `design.md`

Pre-specify design context loaded from specs/1109-pr-value-evidence/design.md.

## Clarifications

### Session 2026-12-09

- Q: This repo's required headings sit under Engineering details, so may that section carry an omit marker? → A: No. This repo's Engineering details carries no omit marker, and the shipped template's keeps one.
- Q: Does a stock template that differs only in line endings count as unedited? → A: No. doctor compares raw bytes, so a CRLF copy reads as edited and prints nothing.
- Q: Which file does doctor read? → A: Only `.github/pull_request_template.md`, the path `install-config` writes.
- Q: `testing-policy.md` sends exemption claims to Test Details, which the new template drops. Is Validation covered, is the policy amended, or does Validation keep a Test Details subsection? → A: The policy is amended (the user, 2026-12-09). It now asks for the claim in the PR body's validation or testing section, and `opening-a-change` and the template decide which heading that is. Every exemption, review, and maintainer confirmation requirement is unchanged.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The maintainer reads a PR and sees the outcome first (Priority: P1)

The maintainer opens a PR an agent wrote. The first two sections say what
problem the change solves, what it delivers, and anything still unmet or
waiting on a decision. Engineering detail follows, and the part that supports
a decision rather than stating one is collapsed. A small change reads in a
handful of sections, and a measurable change shows its result beside the
capability it qualifies.

**Why this priority**: This is the value #1109 exists for. In the review of
five PRs, a result of 8 of 15 against a target of 13 of 15 sat at the bottom
of #1085's description, below the implementation history.

**Independent Test**: Write a body with the installed skill for a one-line
fix and for #1085's change, and check that each unmet criterion appears in
Summary or Limitations and decisions and that the small fix's body has 4
sections.

**Acceptance Scenarios**:

1. **Given** this repo's new template and a one-line fix with no drawing, no
   second capability, and nothing unmet, **When** the agent writes the body,
   **Then** it holds Summary, Validation, Engineering details with the two
   required answers, and Related work, and nothing else.
2. **Given** a change with a measurable target it missed, **When** the agent
   writes the body, **Then** the result and the target appear under
   Limitations and decisions, ahead of Validation.
3. **Given** an evaluation that measured its own effort, **When** the agent
   writes the body, **Then** the effort is reported, and the supporting tables
   sit in a collapsed block under Engineering details.
4. **Given** an ordinary change that ran no benchmark, formal verification,
   or mutation testing, **When** the agent writes the body, **Then** the body
   reports none of them and `wfctl check-body` passes it.

---

### User Story 2 - A required disclosure can't be hidden (Priority: P1)

Under auto-approve the agent makes decisions nobody approved during the
session: a record it accepted, a review it signed off, a pass it declared
inapplicable. The PR body is where the maintainer reads them. `wfctl
check-body` reports any required disclosure the reader can't see, because it
sits only inside an HTML comment or a collapsed `<details>` block.

**Why this priority**: Collapsing engineering detail is part of the new
format, and without this check a collapsed block becomes a place where an
agent's decision passes the check and stays out of the reader's view.

**Independent Test**: Run `wfctl check-body` on bodies that carry each
required disclosure only inside a comment, only inside `<details>`, and in
visible text.

**Acceptance Scenarios**:

1. **Given** a branch with an agent-accepted record, **When** the body names
   the record only inside `<details>`, **Then** `check-body` reports the
   record as missing.
2. **Given** the same branch, **When** the body names the record only inside
   `<!-- -->`, **Then** `check-body` reports it as missing.
3. **Given** the same branch, **When** the body names the record in visible
   text, including text after a closed `<details>` block, **Then**
   `check-body` passes it.
4. **Given** a required section from `change_sections` placed only inside
   `<details>`, **When** `check-body` runs, **Then** it reports the section as
   missing.

---

### User Story 3 - The template says which sections a change can leave out (Priority: P2)

A project's PR template marks each section it only wants when it applies, with
a comment line starting `Omit this section when`. The agent leaves a marked
section out when its condition holds and answers every unmarked section. A
template with no markers, such as one seeded by an older wfctl, has every
section answered, as today.

**Why this priority**: It's what lets the new template drop boilerplate
without the skill overriding a project's own template.

**Independent Test**: Run the installed skill against the new template and
against the template wfctl 0.31.0 shipped, for the same small change.

**Acceptance Scenarios**:

1. **Given** the new template, **When** a marked section's condition holds,
   **Then** the body leaves the section out.
2. **Given** the 0.31.0 template, which has no markers, **When** the agent
   writes the body, **Then** every section is present, with N/A where there
   is nothing to say.
3. **Given** a section listed in `change_sections`, **When** the template is
   checked, **Then** the section carries no omit marker.

---

### User Story 4 - An existing install learns the template changed (Priority: P3)

A user whose repo still holds an unedited PR template from an older wfctl runs
`wfctl doctor`, and it tells them a newer template exists and prints the
command that installs it. A user who edited their template sees nothing, and
their file is never replaced.

**Why this priority**: `install-config` seeds the template once and never
updates it, so without a notice existing installs keep the old format
indefinitely. It's P3 because the skill already handles old templates
correctly.

**Independent Test**: Run `wfctl doctor` in repos holding the 0.31.0 template,
the current template, an edited template, and no template.

**Acceptance Scenarios**:

1. **Given** a repo whose template is byte-identical to the 0.31.0 shipped
   template, **When** `doctor` runs, **Then** it prints an informational line
   naming `wfctl install-config github --force`, and its exit code is what it
   would be without the line.
2. **Given** an edited template, the current template, or no template,
   **When** `doctor` runs, **Then** it prints no template line.
3. **Given** an edited template, **When** `install-skills` or `doctor` runs,
   **Then** the file is unchanged.

---

### Edge Cases

- A `<details>` block that is never closed hides the rest of the body on
  GitHub, so `check-body` treats everything after its opening tag as hidden.
- `<details open>` renders expanded, but a reader can collapse it and the
  template asks for required disclosures outside any block, so `check-body`
  treats it as hidden too.
- Nested `<details>` blocks are hidden to the outermost closing tag.
- A template differing from a shipped version only in line endings reads as
  edited, so `doctor` prints nothing for it.
- A template file that can't be read or isn't UTF-8 prints no template line
  and doesn't stop `doctor`.
- A repo with a multi-template directory (`.github/PULL_REQUEST_TEMPLATE/`)
  has no single seeded file, so `doctor` prints no template line.
- No template in the repo: the skill states its default shape, which is now
  the seven sections.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The shipped PR template and this repo's template MUST order
  their sections Summary (with Before / After under it), Capabilities
  delivered, Limitations and decisions, Validation, Engineering details, and
  Related work.
- **FR-002**: This repo's template MUST carry `Needs a spec?` and `Moves a
  boundary?` under Engineering details, outside any `<details>` block.
- **FR-003**: The shipped template MUST keep a Type of Change section, marked
  as one a change can leave out.
- **FR-004**: Before / After, Capabilities delivered, Limitations and
  decisions, and Type of Change MUST each carry a comment line starting
  `Omit this section when`, followed by its condition. Engineering details
  MUST carry one in the shipped template and none in this repo's template.
  Summary, Validation, and Related work MUST carry none.
- **FR-005**: No heading listed in a repo's `change_sections`, and no section
  that contains one, MUST carry an omit marker in this repo's template.
- **FR-006**: `opening-a-change` MUST leave out a marked section when its
  condition holds, and MUST answer every unmarked section, writing N/A where
  there is nothing to say.
- **FR-007**: `opening-a-change` MUST report only the evidence the change's
  own methods produced, and MUST hold the conditional-reporting table from
  #1109 saying when each kind of evidence belongs in the body.
- **FR-008**: `opening-a-change` MUST send unmet success criteria, material
  risks, decisions made under auto-approve, pre-open problems that need a
  person, and open questions to the template's section for limitations and
  decisions, falling back to Additional Context and then to the last section.
  Summary also names each unmet success criterion in one line, so the shortfall
  reaches the first section even when Capabilities delivered comes between
  Summary and Limitations and decisions (SC-002).
- **FR-009**: `opening-a-change` and `test-planning`'s plan contract MUST send
  test-plan escalations and exemption claims to the template's validation
  section, naming Validation first and Test Details as the fallback. No skill
  or test may treat a heading as what the testing policy requires, since the
  policy names only the section's purpose.
- **FR-010**: `opening-a-change` MUST tell the agent to keep every disclosure
  `check-body` requires outside collapsed blocks, and to collapse only
  supporting detail.
- **FR-011**: `opening-a-change` Step 3's default shape, used when a repo has
  no template, MUST name the seven sections.
- **FR-012**: `wfctl check-body` MUST count a required disclosure only in text
  outside HTML comments and `<details>` blocks. This covers design exception
  reasons, plan sign-off reasons, the agent sign-off line, agent-accepted
  record slugs, pre-open subjects that need a person, and `change_sections`
  headings.
- **FR-013**: `wfctl check-body` MUST NOT require any section or content
  beyond what it requires today, other than the visibility rule in FR-012.
- **FR-014**: `wfctl doctor` MUST print an informational line naming `wfctl
  install-config github --force` when `.github/pull_request_template.md` is
  byte-identical to a PR template an earlier wfctl release shipped, comparing
  raw bytes with no line-ending normalization, and MUST NOT change its exit
  code for it. It reads no other template path.
- **FR-015**: `wfctl doctor` MUST print no template line when the template is
  edited, is the current shipped template, is missing, or can't be read.
- **FR-016**: wfctl MUST ship the content hash of every PR template it has
  released, including the current one.
- **FR-017**: `install-config` MUST keep refusing to overwrite an existing
  template without `--force`, and no command MUST replace an edited template.
- **FR-018**: The skill MUST NOT quote the template's heading lines, so the
  template stays the one place the sections are listed.
- **FR-019**: Review-panel output MUST stay out of both templates and every
  body the skill writes.

### Key Entities

- **PR template**: the repo's file that lists the sections a description
  carries, their order, their comment guidance, and each section's omit
  condition.
- **Omit marker**: a comment line in a template section, starting `Omit this
  section when`, that gives the condition for leaving the section out.
- **Required disclosure**: text `check-body` looks for in the body because the
  reader can't see its source, such as a design exception's reason.
- **Shipped-hash list**: the content hashes of every PR template a wfctl
  release has shipped.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A one-line bug fix's body has 4 sections under this repo's
  template, where the current template asks for 13.
- **SC-002**: In the rewritten #1085 body, the 8 of 15 result appears in the
  first two sections, where today it is in the last.
- **SC-003**: Each of the 6 required-disclosure finders reports a disclosure
  placed only in a comment or a collapsed block, and passes it in visible
  text.
- **SC-004**: `doctor` reports the update in a repo holding any of the 8
  released template versions other than the current one, and in none of the
  edited, current, or missing cases.
- **SC-005**: The maintainer reviews the three example bodies (a bug fix, a
  cross-boundary capability, and an evaluation) and finds them readable and
  complete.

## Validation Strategy _(mandatory)_

- The definition of done: `uv run pytest -q`, `uv run ruff check wfctl/
  tests/`, `uv run mypy`, the release note check, and the import check.
- `uv run wfctl check config`, since this repo's template changes and `check
  config` reads it against `change_sections`.
- `uv run wfctl doctor`, after `uv run wfctl install-skills`.
- Unit tests for the template order and markers, the visibility rule in every
  finder, the shipped-hash list, and the skill's text.
- Integration tests for `doctor` against the four template states.
- Walkthroughs with the installed skill: the new template, the 0.31.0
  template, and the three example bodies, compared against #1085 and #1101.
- This branch's own PR body, written with the new skill and checked against
  the issue's tables.

## Assumptions

- GitHub renders a `###` heading inside `<details>` when a blank line follows
  `<summary>`.
- No project relies on hiding a required disclosure in an HTML comment.
- `testing-policy.md`, as amended for #1109, asks for exemption claims in the
  PR body's validation or testing section and names no heading.
