# Feature Specification: Pre-open checks step

**Feature Branch**: `809-pre-open-step`
**Created**: 2026-11-30
**Status**: Draft
**Input**: Issue #809 and `design.md` in this folder. Pre-specify design context loaded from `specs/809-pre-open-step/design.md`.

## Clarifications

### Session 2026-11-30

- Q: What is one item a pre-open check finds called, beside the pre-open result that holds them? → A: A problem. The file is the pre-open result, and each item in it is a problem, with a kind of "to fix" or "needs a person". Basis: the spec used "result" for both, and the domain page reserves "record" and "verdict" for other things; `check-body` already calls its own output lines findings.
- Q: When wfctl ships a check that an existing pre-open result didn't run, does the step still read done? → A: No. The pre-open result records the name of each check that ran, and the step reads stale when the shipped list holds a check the result doesn't name. Basis: User Story 5 adds checks in #810 and #811, and without this a branch checked before an upgrade reads done on a check that never ran.
- Q: Does the step apply to a branch that recorded "no spec"? → A: Yes, the same as `review`, since the checks read the final branch whichever route the work took. Basis: `review` is not one of the rows a "no spec" answer skips (`679-no-spec-skips-spec-rows.md`), and the guard runs the record checks on every branch.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An unattended run checks the final branch before its PR (Priority: P1)

An agent running under auto-approve finishes its last review round. `wfctl
status` names the pre-open step as next, so the agent runs it without anyone
asking. The step runs every pre-open check against the branch as it now
stands, including every fix the review groups committed, and lists every
problem. A problem the agent can fix sends it back to fix it. A problem only
the user can settle, such as a record nobody has accepted, is recorded, and
the run carries on to open the PR, whose body lists it.

**Why this priority**: This is the issue's Done when. Without it, the checks
that need the final branch run only in the guard, one at a time, after the PR
body is written.

**Independent Test**: On a branch whose reviews are complete and which touches
a proposed level-2 record, turn auto-approve on, run `wfctl pre-open`, and
check that `wfctl status` shows the step done with one problem for the PR
body, and that `wfctl check-body` reports a body that doesn't name the record.

**Acceptance Scenarios**:

1. **Given** every review group has reviewed HEAD, **When** the agent runs
   `wfctl status`, **Then** the `pre-open` row is current and the next command
   is `/pre-open`.
2. **Given** auto-approve is on and the branch touches a proposed record,
   **When** the agent runs `wfctl pre-open`, **Then** the command prints the
   record under "needs a person", says it goes in the PR body, exits 0, and
   the `pre-open` row reads done with "1 for the PR body".
3. **Given** that pre-open result, **When** the agent runs `wfctl check-body`
   on a PR body that doesn't name the record, **Then** the command reports the
   record by its slug and exits 1.
4. **Given** the PR body names the record, **When** the agent runs `wfctl
   check-body`, **Then** no pre-open finding is reported.

---

### User Story 2 - Every problem is listed together (Priority: P1)

A branch with two problems hears about both in one run. The agent sees each
problem with its kind, fixes what it can, and runs the step again, instead of
learning about the second problem only after it fixes the first.

**Why this priority**: The issue's second proposal item, and what makes the
PR body useful to the user.

**Independent Test**: On a branch that both contradicts its "no boundary
moved" answer and touches a proposed record, one `wfctl pre-open` run prints
both problems, the first under "to fix" and the second under "needs a
person".

**Acceptance Scenarios**:

1. **Given** a branch with a contradicting record and a proposed record,
   **When** the agent runs `wfctl pre-open`, **Then** both problems print,
   each under its kind, and the command exits 1.
2. **Given** the same branch, **When** the agent runs `gh pr create`, **Then**
   the guard's refusal names both problems.
3. **Given** the agent deletes the exception the first problem named and
   commits, **When** it runs `wfctl pre-open` again, **Then** only the
   proposed record is listed.

---

### User Story 3 - An attended run stops for the user (Priority: P2)

With auto-approve off, a problem that needs a person stops the step, so the
agent asks the user instead of opening the PR.

**Why this priority**: The default mode keeps today's behavior, where a
person settles a person's question before the PR opens.

**Independent Test**: With auto-approve off, on a branch touching a proposed
record, `wfctl pre-open` exits 1 and the `pre-open` row stays current with a
reason naming the record.

**Acceptance Scenarios**:

1. **Given** auto-approve is off and the branch touches a proposed record,
   **When** the agent runs `wfctl pre-open`, **Then** it exits 1 and `wfctl
   status` shows `pre-open` in progress with "waiting on you" and the record's
   slug.
2. **Given** the same pre-open result, **When** auto-approve is turned on,
   **Then** `wfctl status` shows `pre-open` done without running the step
   again. **When** it is turned off again, **Then** the step is in progress
   again.

---

### User Story 4 - A later commit makes the step stale (Priority: P2)

The step covers the branch that will merge, so any commit or uncommitted edit
after the run sends the agent back to run it again. So does a check wfctl
ships that the pre-open result didn't run.

**Why this priority**: A pre-open result taken before the last fix says
nothing about the branch that merges, which is the problem the step exists to
fix.

**Independent Test**: Run `wfctl pre-open` on a clean branch, commit a change,
and check that the `pre-open` row reads stale and names both commits.

**Acceptance Scenarios**:

1. **Given** a pre-open result at `a1b2c3d`, **When** HEAD moves to `e4f5a6b`,
   **Then** the row reads `stale — checked at a1b2c3d, HEAD is e4f5a6b`.
2. **Given** a pre-open result at HEAD, **When** a tracked file has an
   uncommitted change, **Then** the row reads stale and says the tree has
   uncommitted changes.
3. **Given** a pre-open result at HEAD that names every shipped check but one,
   **When** `wfctl status` runs, **Then** the row reads stale and names the
   check that didn't run.

---

### User Story 5 - A later issue adds a check in one place (Priority: P3)

#810 and #811 each add a pre-open check. Each adds one function and one entry
in the step's list of checks, and neither edits the guard.

**Why this priority**: The issue names the step as the place new checks go.
It has no effect on the user until #810 or #811 lands.

**Independent Test**: A test adds a stub check to the list and sees its
problem printed and recorded by `wfctl pre-open`, while the guard's refusal
is unchanged.

**Acceptance Scenarios**:

1. **Given** a stub check added to the list, **When** `wfctl pre-open` runs,
   **Then** the stub's problem is printed and recorded with its kind.

---

### Edge Cases

- Review isn't done. The `pre-open` row reads pending whatever the pre-open
  result says, since review covers finished work first. `wfctl pre-open` still
  runs if called and records its pre-open result.
- No pre-open result exists. The row reads `not run on <sha>` once review is
  done.
- A check can't reach an answer, such as a `git` call that times out. `wfctl
  pre-open` prints the error, writes a pre-open result carrying the error and
  no problems, and exits 1. The row reads in progress with the error as its
  reason, so an earlier "done" at the same HEAD doesn't stand.
- The pre-open result file is unreadable or missing a field. It reads as no
  pre-open result, the way `verify.json` does.
- The branch touches no level-2 record. Both record checks find nothing, and
  the step is done with no problems.
- The branch recorded "no spec". The `pre-open` row follows `review` as on any
  other branch.
- The guard runs `gh pr create` on a branch with a problem to fix. The guard
  refuses on the record checks as it does today, whatever the pre-open result
  says.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl adds `pre-open` as a built-in pipeline step after `review`,
  with `/pre-open` as its command. It continues automatically, like `review`,
  and a "no spec" answer doesn't skip it.
- **FR-002**: The `pre-open` row reads pending until `review` is done.
- **FR-003**: `wfctl pre-open` runs every check in the step's list against the
  current HEAD and prints every problem, grouped by kind ("to fix", then
  "needs a person"), before it exits.
- **FR-004**: Each problem has a kind, the name of the check that found it, a
  subject such as a record slug, and the lines to print. The subject is what
  `check-body` looks for in the PR body.
- **FR-005**: After every run, `wfctl pre-open` writes a pre-open result to
  the branch's state dir. The pre-open result records HEAD, whether the tree
  had uncommitted changes, the time, the name of each check that ran, and
  every problem. When a check fails to reach an answer, it records the error
  instead, and the step is in progress with that error as its reason.
- **FR-006**: `wfctl pre-open` exits 1 when any problem is to fix, when a
  problem needs a person and auto-approve is off, or when a check fails to
  reach an answer. It exits 0 otherwise.
- **FR-007**: The step reads the pre-open result, never the agent's report.
  There is no command that marks it done.
- **FR-008**: The step is done when the pre-open result names the current HEAD
  on a tree with no uncommitted changes, names every check wfctl ships, holds
  no problem to fix, and either holds no problem that needs a person or
  auto-approve is on. wfctl reads the approval mode each time it reads the
  step.
- **FR-009**: The step is stale, and current, when the pre-open result names a
  different commit than HEAD, the tree has uncommitted changes, or wfctl ships
  a check the pre-open result doesn't name. The row says which.
- **FR-010**: With a problem that needs a person and auto-approve off, the
  step is in progress with a reason naming each subject, so an attended run
  stops.
- **FR-011**: The step ships with two checks: a level-2 record that
  contradicts the branch's "no boundary moved" answer (to fix), and a level-2
  record the branch touches that nobody has accepted (needs a person). Each
  returns every problem it finds, not only the first.
- **FR-012**: The worktree guard keeps refusing `gh pr create` and `gh pr
  merge` on those two checks. It calls the same two functions as the step, and
  its refusal names every problem they find.
- **FR-013**: `wfctl check-body` reports a missing or stale pre-open result as
  a finding, in the same way it reports verification.
- **FR-014**: `wfctl check-body` reports each problem that needs a person whose
  subject the PR body doesn't contain.
- **FR-015**: A `/pre-open` command ships to every installed layer. It runs
  `wfctl pre-open`, fixes each problem to fix, and runs the step again until
  none is left. A problem that needs a person stops an attended run for the
  user, and under auto-approve is left for the PR body.
- **FR-016**: The `opening-a-change` skill says to copy every problem that
  needs a person into the PR body, by its subject, and names what to do for
  each kind of guard refusal as it does today.
- **FR-017**: A new pre-open check is added by writing one function and adding
  it to the step's list. The guard doesn't change when a check is added.

## Key Entities _(include if feature involves data)_

- **Pre-open result**: what one `wfctl pre-open` run found, written to the
  branch's state dir. It records the commit, whether the tree had uncommitted
  changes, the time, the checks that ran, and every problem. A newer run
  replaces it.
- **Problem**: one thing a check found, with its kind ("to fix" or "needs a
  person"), the check's name, its subject, and its lines.
- **Pre-open check**: a function of the branch, its HEAD, and the trunk that
  returns every problem it finds.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An unattended run on a branch with a proposed record reaches the
  pre-open step after its last review round, with no prompt from a person,
  and the step records the record for the PR body.
- **SC-002**: A branch with two problems sees both in one `wfctl pre-open`
  run and in one guard refusal, where today it sees one.
- **SC-003**: A commit after the run makes the step read stale on the next
  `wfctl status`, every time.
- **SC-004**: A PR body that leaves out a problem needing a person is reported
  by `check-body` every time.
- **SC-005**: Adding a stub check changes one module, and no file under
  `wfctl/guard/`.

## Validation Strategy _(mandatory)_

1. `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`,
   all green.
2. Tests for each acceptance scenario above, written first, with `NO_COLOR`
   pinned where they assert on output.
3. A test that the guard and `wfctl pre-open` name the same records for the
   same branch.
4. `uv run wfctl install-skills --agent claude`, then run `/pre-open` on this
   branch after a review run, with at least one problem of each kind present,
   per the handoff.
5. `uv run wfctl doctor` green, and a release note under `changes/` for #809.

## Assumptions

- Pre-specify design context loaded from `specs/809-pre-open-step/design.md`.
- A record slug in the PR body is enough to show the user saw the problem. The
  repository's PR template names no section for it, and wfctl names no
  section itself, so `check-body` looks for the slug anywhere in the body.
- `wfctl pre-open` doesn't check review coverage. The step order already puts
  `review` first, and the guard checks coverage at `gh pr create`.
- Until #812 merges, the guard still refuses `gh pr create` while a record is
  proposed, so an unattended run with a proposed record stops at the guard
  after the step has recorded it.
- #810, #811, #812, #813, and #905 are out of scope.
