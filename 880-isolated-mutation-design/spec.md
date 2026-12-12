# Feature Specification: Isolated fault and probe runs

**Feature Branch**: `880-isolated-mutation-design`
**Created**: 2026-12-06
**Status**: Draft
**Input**: `design.md`, written by `/speckit.brainstorm` for #880. No description was typed, since the step was entered unattended.

## Clarifications

### Session 2026-12-06

- Q: A fault makes one selected test fail and another error. Which outcome does wfctl record? → A: `killed`. At least one baseline-passing test reported a failure, and the errors don't cancel it. A run with errors and no failure stays `invalid`.
- Q: Does the time limit apply to each test run or to the whole batch? → A: To each run, the baseline and each fault separately. A baseline that times out makes the whole batch `inconclusive`. A fault that times out makes only that fault `inconclusive`.
- Q: Which uncommitted changes make `fault run` refuse? → A: Only changes to tracked files, staged or not. Untracked files, such as the patch files themselves, don't block a run and aren't copied.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Challenge the tests with a fault and trust the outcome (Priority: P1)

A testing reviewer has a finished change in front of it and wants to know
whether the tests would catch a defect in the code that changed. It writes a
fault, a small patch that breaks the source on purpose, picks the tests that
should catch it, and asks wfctl to run it. wfctl runs it away from the shared
worktree and reports whether a test caught it, whether it slipped through, or
whether the run couldn't say. The reviewer doesn't need to rerun the fault to
trust that report.

**Why this priority**: This is the whole point of #880. Without it, an agent
reading a red run can't tell a caught fault from one that broke the build.

**Independent Test**: In a fixture repository, run one fault the tests catch,
one they miss, and one that breaks the build. Check the three outcomes and
that the fixture's worktree is unchanged.

**Acceptance Scenarios**:

1. **Given** a clean worktree and a fault that changes a value a test asserts,
   **When** the reviewer runs it with that test selected, **Then** wfctl
   records it as killed and names the tests that failed.
2. **Given** a fault in code no selected test reads, **When** the reviewer
   runs it, **Then** wfctl records it as survived and says that a reviewer
   decides what the survivor means.
3. **Given** a fault that breaks an import, so no test can run, **When** the
   reviewer runs it, **Then** wfctl records it as invalid and never as killed.
4. **Given** a fault that changes a test file, **When** the reviewer runs it,
   **Then** wfctl records it as invalid without running it.
5. **Given** selected tests that already fail without the fault, **When** the
   reviewer runs a batch, **Then** every fault in the batch is recorded as
   inconclusive and none of them runs.
6. **Given** any of the runs above, **When** it ends, **Then** the shared
   worktree's files, its list of worktrees, and its git status are the same as
   before.

---

### User Story 2 - A broken or interrupted run never reads as success (Priority: P1)

The agent running faults can be interrupted at any moment, because the pane
restarts when its context fills or a person stops it. A run that never
finished must not leave a record that reads as killed or survived, and must not
leave the deliberate defect anywhere a later commit could pick it up.

**Why this priority**: #880 names this in its acceptance list, and an
interrupted run that reads as success is failure pattern P2 from #871.

**Independent Test**: Kill a run after the fault is applied, then list the
branch's faults and start a new run.

**Acceptance Scenarios**:

1. **Given** a run killed after its fault was applied, **When** the agent lists
   the branch's faults, **Then** the run shows as inconclusive, with its start
   time and no outcome.
2. **Given** that leftover run, **When** the agent starts another run,
   **Then** wfctl stops the leftover test command, records the leftover fault
   as inconclusive, deletes the leftover copy, and the new run proceeds. If
   wfctl can't confirm a leftover process group is the one it started, it
   leaves that group and its copy alone, warns, and deletes the copy on a later
   run once the group is gone (research R5).
3. **Given** a test command that runs past the declared time limit, **When**
   the limit passes, **Then** wfctl stops the command's process group and
   records the fault as inconclusive.
4. **Given** a run in progress on the branch, **When** a second run starts,
   **Then** wfctl refuses it and names the process and start time of the
   first.

---

### User Story 3 - Explore with probes without touching the shared tests (Priority: P2)

A reviewer suspects a case the tests don't cover and wants to try a new test
without adding it to the shared worktree. It writes a probe, a patch that adds
tests and leaves the source alone, and wfctl runs it the same way. Only the
tests the probe adds count toward its outcome.
A failing probe is reported as a candidate finding, since nobody has confirmed
it yet.

**Why this priority**: #880 asks for bounded exploratory execution with
reproducible findings, and the same copy serves it with one rule reversed.

**Independent Test**: Run a probe that adds a passing test, one that adds a
failing test, and one that changes a source file.

**Acceptance Scenarios**:

1. **Given** a probe that adds a test which passes, **When** the reviewer runs
   it, **Then** wfctl records it as passed.
2. **Given** a probe that adds a test which fails, **When** the reviewer runs
   it, **Then** wfctl records it as failed and calls it a candidate finding
   that a committed test or the maintainer has to confirm.
3. **Given** a probe that changes a source file, **When** the reviewer runs
   it, **Then** wfctl records it as invalid without running it.

---

### User Story 4 - Read the outcomes later, tied to their commit (Priority: P2)

The post-code testing reviewer (#879) and the maintainer read the outcomes
after the runs, sometimes after more commits. Each outcome has to say which
commit it ran against, so a reader can tell current evidence from old
evidence.

**Why this priority**: #879 consumes these outcomes, and #880 asks that the
evidence name its revision.

**Independent Test**: Run a fault, commit something else, and list the
branch's faults.

**Acceptance Scenarios**:

1. **Given** a recorded fault, **When** the agent lists the branch's faults,
   **Then** each line shows the fault's ID, outcome, and commit.
2. **Given** a fault recorded at an earlier commit, **When** the agent lists
   the faults after `HEAD` has moved, **Then** the line marks it as recorded at
   an older commit and keeps it.

---

### Edge Cases

- The worktree has uncommitted changes to tracked files. wfctl refuses before
  making a copy, since the outcome has to name a commit.
- The trunk's `wfctl.json` has no `faults` key. wfctl refuses and says the key
  is missing on the trunk. A key on the branch alone doesn't count.
- The branch's `wfctl.json` sets a different test command than the trunk's.
  wfctl runs the trunk's command.
- The patch doesn't apply to the commit. wfctl records it as invalid.
- The test runner writes a truncated or empty report. wfctl records the fault
  as inconclusive.
- The test runner reports errors and no failures, such as a fixture that
  breaks. wfctl records the fault as invalid.
- A patch renames a file into a test directory, or names paths with `./` or
  `a/` and `b/` prefixes. wfctl treats each one as a test change.
- The `faults` key is malformed. wfctl reports it as a finding in
  `wfctl check config` and refuses the run with the same message.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST run each fault and each probe in a copy of the
  branch's last commit that lives in the branch's state directory, and MUST
  NOT write to the production worktree or register the copy as a git worktree.
- **FR-002**: wfctl MUST refuse a run when the production worktree has
  uncommitted changes to tracked files, staged or not. Untracked files don't
  block a run and aren't copied.
- **FR-003**: wfctl MUST read the test command, its report placeholder, the
  test path patterns, and the time limit from the `faults` key in the trunk's
  `wfctl.json`, never from the branch's.
- **FR-004**: wfctl MUST run the selected tests once without any fault before
  running the faults of a batch, and MUST record every fault in the batch as
  inconclusive when that baseline fails or times out.
- **FR-005**: wfctl MUST classify each fault as exactly one of killed,
  survived, invalid, or inconclusive, using the test runner's JUnit report and
  exit status, as defined in `fault-outcome-from-test-report.md` and, rule by
  rule, in research R3. A run with
  at least one failure of a baseline-passing test is `killed` even when other
  tests report errors.
- **FR-006**: wfctl MUST record a fault that changes a path matching the test
  patterns, or a probe that changes a path outside them, as invalid without
  running it.
- **FR-007**: wfctl MUST stop a test command's process group once the
  declared time limit passes, and record the fault as inconclusive. The limit
  applies to each run separately. A baseline that times out is handled as
  FR-004 says. A process that leaves the group, such as one that calls
  `setsid`, is outside what wfctl can stop.
- **FR-008**: wfctl MUST write each outcome record atomically, after the run
  finishes, so an interrupted run never leaves a `killed` or `survived`
  record. A run stopped by a signal records `inconclusive` for its unfinished
  faults before it exits, and a hard-killed run leaves no record until the next
  run writes one.
- **FR-009**: wfctl MUST mark a run in progress with its process ID, start
  time, and fault IDs, refuse a second run while that process is alive, and
  report a run whose process is gone as inconclusive.
- **FR-010**: wfctl MUST delete the copy when a batch ends, whatever its
  outcome, and MUST delete a leftover copy from a dead run before a new run,
  except a copy whose process group wfctl can't confirm and leaves running,
  which a later run deletes once that group is gone (research R5).
- **FR-011**: Each outcome record MUST name the commit, the patch's hash, the
  test selection, the command and the trunk commit it came from, the outcome,
  the tests that failed, and, for a fault, the baseline's kept report.
- **FR-012**: `wfctl fault list` MUST show each record's ID, outcome, and
  commit, and mark a record whose commit isn't `HEAD`.
- **FR-013**: A probe MUST record passed, failed, invalid, or inconclusive by
  research R12's rules, counting only the tests whose names its patch adds, and
  wfctl MUST describe a failed probe as a candidate finding.
- **FR-014**: wfctl MUST NOT accept an outcome or an equivalence judgment from
  the caller. No command records a fault as equivalent.
- **FR-015**: No pipeline step, gate, or `wfctl status` field MUST change
  because fault records exist.
- **FR-016**: `wfctl check config` MUST report a malformed `faults` key as a
  finding, and `wfctl fault run` MUST refuse with the same message instead of
  crashing.
- **FR-017**: `docs/reference.md` MUST document the three commands and the
  `faults` key, including how a reviewer replays a mutmut mutant as a fault.

## Key Entities _(include if feature involves data)_

- **Fault**: a patch that changes source files and no test file, with the
  tests selected to catch it. Its ID is `F<n>`, numbered per branch.
- **Probe**: a patch that changes test files and no source file. Its ID is
  `P<n>`, numbered per branch.
- **Outcome record**: one file per fault or probe in the branch's state
  directory, holding the commit, patch hash, selection, command, outcome,
  failing tests, and timings.
- **Run lock**: the marker of a run in progress, holding the process ID, start
  time, and the IDs of the faults in the batch.
- **`faults` key**: the trunk's declaration of the test command, its report
  placeholder, the test path patterns, and the time limit.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: On wfctl's own code, one injected fault is killed by unchanged
  tests, one survivor reveals a gap the reviewer writes down, and one fault
  that breaks the build is recorded as invalid.
- **SC-002**: Across every run in the test suite, including killed runs, the
  production worktree's `git status --porcelain` and `git worktree list` are
  the same before and after.
- **SC-003**: No interrupted, timed-out, or broken run produces a killed or
  survived record.
- **SC-004**: A batch of 5 faults on wfctl, including the copy and its setup,
  finishes in under 2 minutes on the maintainer's machine, and the measured
  time is recorded in the PR with the machine's CPU count and the `uv` cache
  state.
- **SC-005**: Every outcome record names its commit, and a reviewer can rerun
  it from the record alone.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with new integration tests that run real batches against
  a fixture repository whose test command writes JUnit XML.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl check config` after adding the `faults` key to this repo's
  `wfctl.json`.
- The acceptance walkthrough on wfctl from SC-001 and SC-004, with outcomes,
  timings, and limits written into the PR body.
- One full `wfctl verify` before the PR.

## Assumptions

- Pre-specify design context loaded from `specs/880-isolated-mutation-design/design.md`.
- wfctl runs on POSIX hosts, so stopping a process group is available.
- A repository's test runner can write a JUnit XML report. A repository whose
  runner can't gets inconclusive outcomes.
- Choosing faults and judging survivors is the testing reviewer's job in #879,
  and this feature changes no skill.
