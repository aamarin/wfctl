# Feature Specification: The pre-open step runs the import check

**Feature Branch**: `810-pre-open-import-check`
**Created**: 2026-12-04
**Status**: Draft
**Input**: Issue #810 and `design.md` in this folder. Pre-specify design context loaded from `specs/810-pre-open-import-check/design.md`.

## Clarifications

### Session 2026-12-04

- Q: How long may one run of the import check take before pre-open gives up on it? → A: 60 seconds, the timeout `wfctl arch approve-imports` already uses for its git calls, and a timeout records an error naming the check. Basis: the rule check walks the whole tree and took 0.55s here, while the step's 5-second `TIMEOUT` is tuned for the guard's single git calls, so a slower machine could hit it on a check that would pass. Answered with the recommendation, since nobody was asked.
- Q: What does pre-open do when the `--json` pass exits 0 but its output isn't the JSON object it expects? → A: It records an error naming `import-approval`, the same as a non-zero exit. Basis: FR-005 already reads a pass that can't list the additions as an error, and reading unparseable output as "no additions" is the silence-as-success failure the step is built to avoid. Answered with the recommendation, since nobody was asked.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A review fix that breaks the Context Map is found before the PR (Priority: P1)

A review group commits a fix that imports a module inside another context's
package. The agent runs `wfctl pre-open` before opening the PR. The step runs
the trunk's copy of the import check on the branch and lists the import as a
problem to fix, with the text the check printed. The agent fixes the import,
commits, and runs the step again.

**Why this priority**: This is the issue's Done when. Without it, the agent
learns about the import only when CI fails on the open PR.

**Independent Test**: On a branch whose trunk carries the import check, add a
module that imports through another context's module, run `wfctl pre-open`,
and check that it exits 1 with the import check's output under `✗ to fix`.

**Acceptance Scenarios**:

1. **Given** the trunk carries the import check and the branch imports
   through a module, **When** the agent runs `wfctl pre-open`, **Then** the
   command prints `✗ to fix`, a line naming the import check, and the check's
   own output, and exits 1.
2. **Given** the agent fixes the import and commits, **When** it runs `wfctl
   pre-open` again, **Then** the import problem is gone.
3. **Given** the branch edits its own copy of the import check to drop the
   rule it breaks, **When** the agent runs `wfctl pre-open`, **Then** the
   import is still reported, since the step runs the trunk's copy.

---

### User Story 2 - A widening nobody approved needs a person (Priority: P1)

A review fix adds a flat module, such as `wfctl/_new.py`, and a line to the
import check's baseline that places it, which makes the rule check pass. A new baseline line is a widening, and CI's `review` job fails
until the user approves it with `wfctl arch approve-imports`. The pre-open
step lists the widening as a problem that needs a person. With auto-approve
off, the agent stops and asks the user. With auto-approve on, the step reads
done and the PR body lists the widening.

**Why this priority**: Nothing local finds a widening today, so an unattended
run opens a PR whose `review` check fails with no earlier warning.

**Independent Test**: On a branch that adds a flat module and the baseline
line that places it, run `wfctl pre-open` with auto-approve off and on, and check the exit code and the
`pre-open` row in `wfctl status` for each.

**Acceptance Scenarios**:

1. **Given** auto-approve is off and the branch adds a flat module and a
   baseline line placing it that nobody approved, **When** the agent runs `wfctl pre-open`, **Then** the command
   prints the addition under `⚠ needs a person`, says how to keep it and how
   to drop it, tells the agent to ask the user, and exits 1.
2. **Given** auto-approve is on and the same branch, **When** the agent runs
   `wfctl pre-open`, **Then** the command prints the same problem, says it
   goes in the PR body, exits 0, and the `pre-open` row reads done.
3. **Given** that pre-open result, **When** the agent runs `wfctl check-body`
   on a PR body that doesn't name `approve-imports`, **Then** the command
   reports it.
4. **Given** the user approved the additions with `wfctl arch approve-imports`
   at HEAD, **When** the agent runs `wfctl pre-open`, **Then** the widening is
   not reported.
5. **Given** the branch edits the import check script itself, **When** the
   agent runs `wfctl pre-open`, **Then** the change to the script is listed as
   an addition that needs a person, the same as CI reports it.

---

### User Story 3 - A failure to run is an error, not a request to approve (Priority: P2)

When the import check can't run, such as when the approval check finds no
merge base with the trunk, the step records an error. It never asks the user to approve additions that may
not exist.

**Why this priority**: The approval check exits 1 both for a git failure and
for an unapproved widening. Reading every exit 1 as a widening would ask the
user to approve something nobody added.

**Independent Test**: Put a script on the trunk whose `--json` pass exits 1,
run `wfctl pre-open`, and check that the step reports that the checks
couldn't finish.

**Acceptance Scenarios**:

1. **Given** the approval check can't list the additions, **When** the agent
   runs `wfctl pre-open`, **Then** the result records an error naming the
   import check, holds no problems, and `wfctl status` reports that the
   pre-open checks couldn't finish.
2. **Given** the trunk ref is missing, **When** the agent runs `wfctl
   pre-open`, **Then** the step fails before any check runs, as it does
   today, and the error doesn't name an import check.
3. **Given** the import check exits with a code other than 0 or 1, **When**
   the agent runs `wfctl pre-open`, **Then** the result records an error.

---

### User Story 4 - A repository without the import check sees no change (Priority: P3)

Every repository other than wfctl's own lacks `.github/scripts/check_imports.py`.
There, the pre-open step records both import checks as run with nothing
found, and prints what it printed before.

**Why this priority**: The step ships to every repository, and only this one
carries the script.

**Independent Test**: On a repository whose trunk has no import check, run
`wfctl pre-open` and check that it prints `✓ pre-open: nothing found`.

**Acceptance Scenarios**:

1. **Given** the trunk has no `check_imports.py`, **When** the agent runs
   `wfctl pre-open`, **Then** the command prints the `✓` line and the result
   lists `import-rules` and `import-approval` among the checks that ran.

---

### Edge Cases

- If the local trunk ref is behind `origin`, pre-open runs an older copy of
  the import check than CI does. Pre-open doesn't fetch, so it can be less
  current than CI, and the `review` job remains the enforcement.
- If an approval note exists on `origin` and hasn't been fetched, the
  widening reads as unapproved. The user is asked once about an approved
  widening, and nothing else goes wrong.
- If a pre-open result was written before the two checks shipped, the
  `pre-open` row reads stale and names the checks that didn't run, as it does
  for any check added later.
- If the branch has both a record problem and an import widening, both print
  under `⚠ needs a person`, and one trailer covers both.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The pre-open step MUST run two new checks, `import-rules` and
  `import-approval`, after the two record checks, and record both names in
  the pre-open result.
- **FR-002**: Both checks MUST run the copy of
  `.github/scripts/check_imports.py` on the trunk ref the step already
  compares against, never the branch's copy, and MUST run it on the branch's
  tree with `python -I` from a temporary file.
- **FR-003**: If the trunk has no copy of the script, both checks MUST find
  nothing.
- **FR-004**: `import-rules` MUST run the script with no flags. Exit 0 finds
  nothing. Exit 1 MUST produce one problem of kind `fix`, whose lines are a
  header line, `import check: an import breaks the Context Map`, followed by
  the script's output, and whose subject is `import-rules`.
- **FR-005**: `import-approval` MUST first run the script with `--approvals
  --base <trunk> --json`. A non-zero exit MUST record an error. An empty
  additions list finds nothing.
- **FR-006**: When the first pass lists additions, `import-approval` MUST run
  the script with `--approvals --base <trunk>`. Exit 0 finds nothing, since a
  person approved the additions. Exit 1 MUST produce one problem of kind
  `person` with subject `approve-imports`, listing each addition, how the user
  keeps it, and how the agent drops it.
- **FR-007**: An exit code other than 0 or 1 from either run MUST record an
  error naming the check. So MUST a run that takes longer than 60 seconds,
  and a `--json` pass whose output isn't a JSON object with an `additions`
  list.
- **FR-008**: The trailer under `⚠ needs a person` MUST read "ask the user
  about each one", for record problems and import problems alike.
- **FR-009**: `wfctl arch approve-imports` and the pre-open step MUST read the
  script's path from one shared constant.
- **FR-010**: The `pre-open` skill MUST tell the agent what to do with an
  `import-rules` problem and with an `import-approval` problem.
- **FR-011**: The new checks MUST NOT load anything beyond the standard
  library at the top level of the module the worktree guard imports.
- **FR-012**: The step MUST NOT change `check_imports.py`, the CI `review`
  job, or `wfctl arch approve-imports`'s behavior.
- **FR-013**: The `import-approval` problem MUST print each addition with
  its non-printing characters written as escapes, as the script and
  `wfctl arch approve-imports` do, since the branch writes the names an
  addition carries.

## Key Entities

- **Import check**: `.github/scripts/check_imports.py`, the script that
  checks every import between wfctl modules against the Context Map on the
  domain page. It has a rule mode, and an approval mode that lists widenings.
- **Widening**: an addition to what the import check lets through, such as a
  new baseline line, a new map arrow, or a change to the script. A person
  approves it with `wfctl arch approve-imports`.
- **Problem**: one item a pre-open check finds, with a kind of `fix` or
  `person`, a subject, and its lines.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A branch that imports through a module gets a problem to fix
  from `wfctl pre-open`, before the PR opens, in 100% of the test cases.
- **SC-002**: A branch that adds a widening nobody approved gets a problem
  that needs a person, and a branch whose widening was approved at HEAD gets
  none.
- **SC-003**: A failure to run the import check never produces a request to
  approve.
- **SC-004**: `wfctl pre-open` takes under 2 seconds longer on this
  repository than before, against the 0.63s the two modes took when measured.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with new integration tests in `tests/test_pre_open.py`
  that put the real script on the fixture's trunk.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl verify`, which also runs the branch's import check over the
  new module.
- `uv run wfctl install-skills`, then read the installed `pre-open` skill.

## Assumptions

- Pre-specify design context loaded from `specs/810-pre-open-import-check/design.md`.
- The script's exit codes stay 0 and 1, as `810-import-check-existing-flags.md`
  records. A test pins them against this repository's script.
- What the PR body says about a widening is #813's, not this change's.
- `wfctl/_pipeline.py` isn't changed, since the step's check list lives in
  `_pre_open.py`.
