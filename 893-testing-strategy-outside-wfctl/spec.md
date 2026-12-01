# Feature Specification: testing-strategy outside wfctl

**Feature Branch**: `893-testing-strategy-outside-wfctl`
**Created**: 2026-12-01
**Status**: Draft
**Input**: `design.md` in this folder. No description was typed, so brainstorm's design is the description.

## Clarifications

### Session 2026-12-01

- Q: Which repository evidence counts as naming a second reviewer? → A: A second person in `CODEOWNERS` counts with no confirmation. A review group counts only once the maintainer confirms it validates exemption claims, and an unattended run never assumes that.
- Q: When an accepted record and another file give different answers to the same question, does the record win? → A: No. It's a conflict like any other, and the maintainer answers it, or it becomes an open decision.

## User Scenarios & Testing _(mandatory)_

The maintainer of a repository that isn't wfctl runs `/testing-strategy` to
draft that repository's testing policy. Currently, the skill reaches four
cases it has no rule for. In each one, it drops what it found, answers a
question the maintainer should answer, or stops on a permission prompt. After
this change, each case has a rule, and the run finishes with every unanswered
question named for the maintainer.

### User Story 1 - Records with no area to attach to (Priority: P1)

A repository has accepted records that show a reason for an area policy, such
as a record about account deletion, which is hard to undo. It has no domain
page with a `Contexts` line, so the skill can't offer area interviews. The run
tells the maintainer which records it found and how to turn them into area
policies.

**Why this priority**: Currently, the run drops these reasons without saying
so, and the maintainer has no way to learn that an area policy was warranted.

**Independent Test**: Run the skill unattended against a scratch copy of a
repository with accepted records and no domain page. Check the closing lines
and the notes page.

**Acceptance Scenarios**:

1. **Given** no domain page and two accepted records that each show an area
   reason, **When** the run ends, **Then** its closing lines name both records
   and their reasons, and tell the maintainer to write a domain page with a
   `Contexts` line (`/model-the-domain` does this) and run the skill again, or
   to name an area.
2. **Given** the same repository, **When** the notes page is written, **Then**
   `## Evidence` names each record, its reason, and that there's no area to tie
   it to, and `## Areas` opens with the no-contexts line.
3. **Given** no domain page and no accepted record showing an area reason,
   **When** the run ends, **Then** it prints today's no-contexts line
   unchanged.
4. **Given** an unattended run, **When** the run ends, **Then** the closing
   lines from scenario 1 still print, since they offer no interview.

---

### User Story 2 - Two files disagree (Priority: P1)

Two files in the repository give different answers to the same policy
question. The skill doesn't pick one. It cites both and sends the question to
the maintainer.

**Why this priority**: A wrong guess writes a rule into the draft policy that
the maintainer never chose, and an agent planning later work reads that rule
as settled.

**Independent Test**: Run the skill against a repository where one file
requires a suite and another calls it unused. Check the question asked, or the
open decision written.

**Acceptance Scenarios**:

1. **Given** two files that answer different questions, such as one naming the
   command that runs a suite and another saying nothing gates it, **When** the
   skill reads them, **Then** it cites both under `## Evidence` and asks
   nothing about them.
2. **Given** two files that give different answers to the same question,
   **When** the run is attended, **Then** the skill asks the maintainer,
   quoting both files with their lines, and records the answer under
   `## Answers` with the date.
3. **Given** the same conflict, **When** the run is unattended, **Then** the
   draft policy's `## Open decisions` carries the question as a rule, decided
   by the maintainer, with the stricter reading as the default and both
   citations in the item.
4. **Given** any conflict, **When** the skill handles it, **Then** no file
   outranks another because of its type or how recently it changed.

---

### User Story 3 - No second reviewer (Priority: P2)

A repository has one maintainer and no second person or review group that
validates exemption claims. The drawing in the draft policy still names
someone other than the agent as the validator.

**Why this priority**: Without a rule, the drawing names nobody or names the
agent, which removes the one check the agent can't pass on its own. It ranks
below stories 1 and 2 because the fallback matches what wfctl's own policy
already does.

**Independent Test**: Run the skill against a repository with no
`CODEOWNERS` file and no review group, and read the `## Boundary` drawing.

**Acceptance Scenarios**:

1. **Given** a repository that names a second reviewer, such as a second
   person in `CODEOWNERS` or a review group the maintainer confirms validates
   exemption claims, **When** the drawing is written, **Then** that reviewer
   validates the classification.
2. **Given** a repository that names no second reviewer, **When** the drawing
   is written, **Then** it reads "the maintainer validates the classification,
   at the PR".
3. **Given** an attended run with no second reviewer, **When** the skill
   drafts the drawing, **Then** it confirms the fallback with the maintainer.
4. **Given** an unattended run with no second reviewer, **When** the draft is
   written, **Then** the drawing names the maintainer at the PR, and the
   draft's `## Open decisions` carries "the maintainer validates each
   exemption claim at the PR" as the default.
5. **Given** any run, **When** the drawing is written, **Then** the validator
   is never the agent that classified the change, and never blank.

---

### User Story 4 - wfctl run through `uv run` (Priority: P2)

A repository's docs run wfctl through `uv run`. An unattended run of the
skill types bare `wfctl`, which the skill already grants, and finishes
without a permission prompt. The skill doesn't grant the `uv run` form, since
`uv run` syncs the project first and would let a run with prompts off execute
code it had edited (`docs/architecture/design/893-testing-strategy-runs-bare-wfctl.md`).

**Why this priority**: The prompt stops an unattended run outright, but the
maintainer can work around it today by adding allow rules.

**Independent Test**: Read the grant line in the skill and its wrapper, and
run the skill unattended in a checkout whose docs say `uv run wfctl`.

**Acceptance Scenarios**:

1. **Given** the skill and its wrapper, **When** their grant lines are read,
   **Then** each of the four read-only commands appears in its bare form only,
   and both files carry the same set.
2. **Given** either grant line, **When** it's matched against
   `wfctl arch accept testing-policy`, **Then** nothing matches.
3. **Given** a checkout whose docs say `uv run wfctl`, **When** the skill
   runs unattended, **Then** it types bare `wfctl` and reaches its closing
   lines with no prompt.

### Edge Cases

- If a repository has a domain page with no `Contexts` line, story 1's rule
  applies, since the skill treats that the same as a missing page today.
- If a record shows an area reason but isn't accepted, it doesn't count, the
  same as today.
- If two files disagree and a third agrees with one of them, it's still a
  conflict for the maintainer, since the number of files doesn't make one
  right.
- If the repository has an agent review group and the maintainer doesn't
  confirm that it validates exemption claims, the maintainer validates at the
  PR. In an unattended run nobody can confirm it, so the maintainer validates.
- If an accepted record and another file disagree, it's a conflict under
  story 2. The record doesn't win, since it may predate the other file.
- If a repository runs wfctl through any wrapper, such as `uv run` or
  `pipx run`, the skill still types bare `wfctl`. If wfctl isn't on the
  `PATH`, the command fails rather than prompting, and the remedy is to
  install wfctl as a tool.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: When the domain page is missing or has no `Contexts` line, and
  at least one accepted record shows one of the three area reasons, the skill
  MUST print a closing line that names each such record and its reason. The
  line MUST tell the maintainer to write a domain page with a `Contexts` line,
  naming `/model-the-domain`, and run the skill again, or to name an area.
- **FR-002**: The FR-001 closing line MUST print in attended and unattended
  runs, and whether or not the repo-wide policy is accepted.
- **FR-003**: When FR-001 applies, the notes page's `## Evidence` MUST name
  each record, its reason, and that there's no area to tie it to.
- **FR-004**: When no accepted record shows an area reason, the skill MUST
  print today's no-contexts closing line unchanged.
- **FR-005**: The skill MUST NOT derive area names from record names or
  slugs.
- **FR-006**: Before treating two files as a conflict, the skill MUST check
  that both answer the same part of a question from the question bank, since
  some bank questions ask two things. If they answer different parts or
  different questions, the skill cites both and asks nothing about them.
- **FR-007**: For a conflict, the skill MUST cite both files with their lines
  under `## Evidence`, and treat the question as one the repository doesn't
  answer.
- **FR-008**: Attended, the skill MUST ask the maintainer about a conflict,
  quoting both files. Unattended, it MUST write the question as an open
  decision with the stricter reading as the default and both citations.
- **FR-009**: The skill MUST NOT rank files by type or by how recently they
  changed to settle a conflict. An accepted record is a file like any other
  here, so a record and a file that disagree are a conflict.
- **FR-010**: The `## Boundary` drawing's validator MUST be a reviewer the
  repository names, or the maintainer at the PR if it names none. It MUST NOT
  be the classifying agent, and MUST NOT be blank. A second person in
  `CODEOWNERS` counts as a named reviewer. A review group counts only once the
  maintainer confirms that it validates exemption claims, so an unattended run
  never counts one.
- **FR-011**: Attended, the skill MUST confirm the maintainer fallback with
  the maintainer. Unattended, it MUST write the fallback as an open decision
  with "the maintainer validates each exemption claim at the PR" as the
  default.
- **FR-012**: The skill and its wrapper MUST grant each of their four
  read-only commands in the bare form only, and MUST carry the same grant
  set. The skill MUST tell the agent to type each `wfctl` command with
  nothing in front of `wfctl`, even if the repository's docs use a wrapper.
- **FR-013**: No grant in either file may match `wfctl arch accept`.
- **FR-014**: The change MUST NOT edit section 7 of the skill, and MUST NOT
  change the policy record format in `policy-record-template.md`.

## Key Entities

- **Area reason**: one of the three reasons in the question bank that
  warrant an area policy. A mistake there is hard to undo, it's a safety
  check, or the repository already treats it as special.
- **Conflict**: two files that give opposite answers to the same part of a
  question from the question bank.
- **Validator**: the person or review group the drawing names as checking
  the agent's classification of a change.
- **Grant line**: the skill's `allowed-tools` frontmatter, listing the
  commands the host runs without a prompt.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An unattended rerun against a scratch copy of pfms reaches all
  four cases and prints the new behavior for each, with zero permission
  prompts.
- **SC-002**: In that rerun, every accepted pfms record that shows an area
  reason appears in the closing lines.
- **SC-003**: The draft policy's drawing names a validator other than the
  agent in every run.
- **SC-004**: No draft policy carries a rule that settles a conflict in favor
  of one file without the maintainer's answer or an open decision.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with new tests in `tests/test_testing_strategy_skill.py`
  for each rule a file can show: the bare grant set and the instruction to
  type bare `wfctl`, the no-accept match, the closing line forms in section 12, the conflict step in
  section 3, and the validator order in section 4.
- A `git diff` against the merge base with `main` in the quickstart, showing
  section 7 and `policy-record-template.md` unchanged. A test can't hold this,
  since CI's shallow checkout has no `main` to compare against.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl install-skills`, then `uv run wfctl doctor`.
- The pfms rerun from SC-001, unattended, writing to a scratch folder as the
  #876 quickstart did.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- The four decisions were made under `auto_approve`, and the maintainer
  approves or changes them at the PR.
- Claude Code matches an `allowed-tools` pattern against the command as
  typed, so a bare `wfctl` entry doesn't pre-approve the `uv run` form.
- Every repository that runs the skill has a bare `wfctl` on its `PATH`.
- pfms has a file that calls end-to-end tests unused, as the issue says. The
  rerun confirms or corrects which file.
