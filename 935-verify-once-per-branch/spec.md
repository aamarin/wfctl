# Feature Specification: Run the full test suite once per branch

**Feature Branch**: `935-verify-once-per-branch`
**Created**: 2026-12-02
**Status**: Draft
**Input**: `design.md` in this folder, written by brainstorm, and issue #935.

## Clarifications

### Session 2026-12-02

- Q: Once review is done, which step does `wfctl status` show as waiting for the full run? → A: A new `full-verify` substep under `review`. A substep comes up only after its parent step is done, so it comes up as soon as every review group has reviewed HEAD, and before `pre-open`.
- Q: What does `wfctl verify --light` do when the repository hasn't declared `verify_light`? → A: It refuses, records nothing, and prints the notice. When the user has set `verify_light` to an empty list, which already means the repository runs full only, `--light` runs the full `verify` list and records a full pass.
- Q: When does `wfctl status` ask the tracker whether the branch has an open PR? → A: Only once every required review group has reviewed HEAD and the latest pass at HEAD is light, since that's the only time the answer changes what status reports. No earlier step waits on the network.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A light run after each review fix (Priority: P1)

A repository declares a light command list, `verify_light`, beside its full
`verify` list in `wfctl.json`. After the agent commits a review fix, `wfctl
status` asks for `wfctl verify --light`. That run takes seconds instead of the
full suite's 17 minutes, and a pass at HEAD completes the implement step.

**Why this priority**: This is where the time goes. Over 30 days, `wfctl
verify` ran 254 times across 47 branches, about 68 hours, and most of those
runs followed a review fix.

**Independent Test**: In a repository with `verify_light` declared, commit a
change, run `wfctl verify --light`, and read `wfctl status`. The definition of
done reads met, and it says the pass was light.

**Acceptance Scenarios**:

1. **Given** a repository that declares `verify_light`, **When** the agent runs
   `wfctl verify --light`, **Then** wfctl runs only the light list and records a
   light pass with the commit it ran against.
2. **Given** a light pass at HEAD and a review group that hasn't reviewed HEAD,
   **When** `wfctl status` runs, **Then** the implement step is done, and the
   definition of done says a light pass is at HEAD.
3. **Given** a light pass at an older commit, **When** a review fix commits,
   **Then** `wfctl status` names `wfctl verify --light` as the next command.
4. **Given** a light run that fails, **When** `wfctl status` runs, **Then** it
   reports the failed commands, the same as a failed full run does today.

---

### User Story 2 - One full run before the PR opens (Priority: P1)

Once every review group has reviewed HEAD, `wfctl status` asks for one full
`wfctl verify` before `pre-open`. Status shows the wait as a `full-verify`
substep under `review`:

```
review       ▶  ← current
  full-verify  ▶  light pass at 4f2c1a9; the PR needs a full pass — run `wfctl verify`
pre-open     ○
next: /full-verify
```

`/full-verify` is a command that runs `wfctl verify` and says what to do when it
fails.

The full pass is kept even when a light run comes after it at the same commit,
and the PR body check reports a branch that has only a light pass.

**Why this priority**: Without it, a branch could reach the PR on light runs
alone, and the first full run would be CI's.

**Independent Test**: On a branch whose review groups have all reviewed HEAD,
run a light pass, then read `wfctl status`. It asks for `/full-verify`. Run the
full list, then the light list again, and read `wfctl status` once more. The
full pass is still there.

**Acceptance Scenarios**:

1. **Given** a light pass at HEAD and every review group has reviewed HEAD,
   **When** `wfctl status` runs, **Then** the `full-verify` substep under
   `review` is current, status names `/full-verify` as the next command, and
   the `full-verify` row says the PR needs a full pass.
2. **Given** a full pass at HEAD, **When** the agent runs `wfctl verify
   --light` at the same commit, **Then** the full pass stays on record, and
   `wfctl status` still reports it.
3. **Given** a branch with only a light pass at HEAD and no open PR, **When**
   `wfctl check-body` runs, **Then** it reports that the PR needs a full pass.
4. **Given** a full run that fails, **When** the agent fixes it and commits,
   **Then** `wfctl status` asks for a light run first, then review, then the
   full run again.

---

### User Story 3 - No local full run once the PR is open (Priority: P2)

After the PR opens, CI runs the full suite on every push. So once the tracker
reports an open PR for the branch, a light pass at HEAD is enough, and `wfctl
status` stops asking for a full run.

**Why this priority**: A local full run after the PR opens repeats what CI does
on the same push. It matters less than stories 1 and 2, because most runs
happen before the PR opens.

**Independent Test**: On a branch with an open PR, commit a fix, run the light
list, and read `wfctl status`. The `full-verify` row is done, and it says CI
runs the full suite on the open PR.

**Acceptance Scenarios**:

1. **Given** the tracker reports an open PR for the branch, a light pass is at
   HEAD, and no full run at HEAD failed, **When** `wfctl status` runs on a
   branch whose review groups have
   all reviewed HEAD, **Then** the `full-verify` row is done and says CI runs
   the full suite, and the definition of done is met.
2. **Given** the tracker reports no open PR, or gives no answer, **When**
   `wfctl status` runs on a branch whose review groups have all reviewed HEAD,
   **Then** it asks for a full run.

---

### User Story 4 - A repository chooses whether to run light (Priority: P2)

A repository that hasn't declared `verify_light` keeps running the full list
every round, as it does today. `wfctl check config` and `wfctl verify` print a
notice offering two choices: declare a light list, or set `verify_light` to an
empty list to keep full runs on purpose and turn the notice off.

**Why this priority**: Without the notice, a repository keeps paying for a full
run every round without knowing it can choose otherwise. A repository whose CI
skips tests, such as database tests, needs to choose to keep its local full
runs.

**Independent Test**: In a repository with no `verify_light` key, run `wfctl
verify` and `wfctl check config`. Both print the notice. Set `verify_light` to
`[]` and run both again. Neither prints it.

**Acceptance Scenarios**:

1. **Given** no `verify_light` key, **When** `wfctl verify` runs, **Then** it
   runs the full list and prints the notice with the two choices.
2. **Given** no `verify_light` key, **When** `wfctl status` runs after a review
   fix, **Then** it names `wfctl verify` as the next command, as it does today.
3. **Given** `verify_light` set to an empty list, **When** `wfctl verify` or
   `wfctl check config` runs, **Then** neither prints the notice, and every
   round runs the full list.
4. **Given** `verify_light` set to an empty list, **When** the agent runs
   `wfctl verify --light`, **Then** wfctl says the repository runs full only,
   runs the full `verify` list, and records a full pass.
5. **Given** no `verify_light` key, **When** the agent runs `wfctl verify
   --light`, **Then** wfctl refuses, records nothing, and prints the notice
   with the two choices.

---

### User Story 5 - wfctl's own light list picks tests by file name (Priority: P3)

This repository declares a `verify_light` list that runs `ruff`, `mypy`, the
release note check, the import check, and the tests whose file names match
what the branch changed since `main`. A change to a skill's text runs that
skill's tests.

**Why this priority**: It's what makes stories 1 to 3 pay off in this
repository, but other repositories get the feature without it.

**Independent Test**: On a branch that changes only one skill's `SKILL.md`,
run `wfctl verify --light` and read which tests ran. Only that skill's test
files ran, and the run took under a minute.

**Acceptance Scenarios**:

1. **Given** a branch that changes `wfctl/agents/skills/<skill>/SKILL.md`,
   **When** the light list runs, **Then** it runs `tests/test_<skill>*.py`, with
   dashes in the skill name turned into underscores.
2. **Given** a branch that changes `wfctl/<path>/_<name>.py`,
   `wfctl/_<name>.py`, or `wfctl/<name>.py`, **When** the light list runs,
   **Then** it runs `tests/test_<name>.py` and `tests/test_<name>_*.py`.
3. **Given** a branch that changes a file under `tests/`, **When** the light
   list runs, **Then** it runs that file.
4. **Given** a branch that changes `tests/conftest.py`, `pyproject.toml`, or
   `uv.lock`, **When** the light list runs, **Then** it runs the whole suite.
5. **Given** a branch that changes only docs, **When** the light list runs,
   **Then** it runs no tests and passes.

---

### Edge Cases

- If the tree changes while a light run is in progress, the light run is
  inconclusive, the same as a full run today, and it records no pass.
- If the working tree has uncommitted changes, a light pass doesn't complete
  the implement step, the same as a full pass today.
- If the `verify_light` list changes after a light pass, that pass is stale,
  the same as a full pass when `verify` changes.
- If `verify_light` isn't a list of command lists, `wfctl check config` reports
  it, and `wfctl verify --light` refuses to run.
- A `verify.json` written before this change has no kind, and wfctl reads it as
  a full pass, since `wfctl verify` ran the full list.
- A `verify` event in the log written before this change has no kind, and
  `wfctl timings` counts it as full.
- If a light record is left from before a full run, it doesn't change what the
  `full-verify` substep or `check-body` report, since a full pass at HEAD wins
  over any light record, and a light record at an older commit counts for
  nothing.
- If the tracker times out on the PR lookup, wfctl treats the branch as having
  no open PR and asks for a full run.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `wfctl.json` MUST accept a `verify_light` key, shaped like
  `verify`: a list of commands, each a list of arguments. An empty list is
  valid and means the repository runs full only.
- **FR-002**: `wfctl check config` MUST report a malformed `verify_light`.
- **FR-003**: `wfctl verify --light` MUST run the `verify_light` list and record
  the result in its own record, separate from the full record. `wfctl verify`
  MUST keep writing only the full record.
- **FR-004**: Each record MUST carry the same fields the full record carries
  today, including the commit and whether the tree was clean, and MUST be
  written only by wfctl.
- **FR-005**: The `verify` event in the event log MUST carry the kind of run,
  and an event with no kind MUST read as full.
- **FR-006**: The implement step MUST be done when a light or a full pass is
  at HEAD on a clean tree.
- **FR-007**: The `review` step MUST have a built-in `full-verify` substep. It
  is done when a full pass is at HEAD on a clean tree, or when the tracker
  reports an open PR, a light pass is at HEAD, and no full run at HEAD failed
  or was inconclusive. A full run that failed or was inconclusive at HEAD keeps
  the substep in progress even with a PR open, since CI would fail on the same
  commit. Like any substep, it comes up
  only once `review` is done, so once every required review group has reviewed
  HEAD and it isn't done, it is current and `wfctl status` names
  `/full-verify`, a command that runs `wfctl verify`, as the next command.
- **FR-008**: Before that point, `wfctl status` MUST name `wfctl verify
  --light` as the next command when `verify_light` is a non-empty list and no
  pass is at HEAD.
- **FR-009**: When the tracker reports an open PR for the branch, a light pass
  at HEAD MUST complete the `full-verify` substep, unless a full run at HEAD
  failed or was inconclusive (FR-007), and its row MUST say CI runs the full
  suite.
- **FR-010**: When the tracker gives no answer about a PR, wfctl MUST treat the
  branch as having no open PR.
- **FR-010a**: `wfctl status` MUST ask the tracker about an open PR only when
  every required review group has reviewed HEAD and the latest pass at HEAD is
  light. In every other case it MUST make no tracker call for this feature, and
  it MUST NOT cache the answer between runs.
- **FR-011**: `wfctl check-body` MUST report a branch with no open PR whose only
  pass at HEAD is light.
- **FR-012**: A light run MUST never replace or change the full record.
- **FR-013**: The definition of done shown by `wfctl status`, in text and JSON,
  MUST say which kind of pass is at HEAD. It reads only `wfctl.json` and the
  two records, never a step's state or the tracker, so a light pass reads `met`
  with `light pass at <sha>; no full pass at HEAD`. The `full-verify` row is
  what says the PR needs a full pass.
- **FR-014**: When `wfctl.json` has a valid non-empty `verify` list and no
  `verify_light` key, `wfctl verify` and `wfctl check config` MUST print a
  notice naming the two choices. An empty list MUST turn the notice off. A
  malformed `verify_light` MUST print its problems instead of the notice.
  `wfctl doctor` MUST NOT print it. `wfctl check config` MUST report a
  `verify_light` declared with no `verify` list.
- **FR-015**: When `verify_light` is an empty list, `wfctl verify --light` MUST
  say the repository runs full only, run the full `verify` list, and record the
  result as a full pass. When `wfctl.json` has no `verify_light` key, `wfctl
  verify --light` MUST refuse with a nonzero exit, record nothing, and print
  the FR-014 notice.
- **FR-016**: `wfctl timings` MUST report light and full runs separately.
- **FR-017**: The `pre-open` and `opening-a-change` skills, and the
  `speckit.implement` command wrapper, MUST say to run the light list after
  each review fix and one full run before the PR. The
  `fanning-out-code-review` skill MUST say a reviewer runs neither `wfctl
  verify` nor `wfctl verify --light`, since both write a record the parent
  agent relies on. The wrapper replaces the
  `speckit-implement` skill's step 9c, since that skill is spec-kit-derived and
  an edit there is reverted by the next upstream pull.
- **FR-018**: This repository MUST declare a `verify_light` list that runs
  `ruff`, `mypy`, the release note check, the import check, and a script that
  picks tests by file name as User Story 5 describes.

## Key Entities

- **Full record**: the last full run on the branch, holding the commands, the
  exit code, the failed commands, the commit, whether the tree was clean,
  whether the run was inconclusive, and when it ran. It is today's record,
  unchanged.
- **Light record**: the last light run on the branch, with the same fields as
  the full record.
- **Light list**: the `verify_light` key in `wfctl.json`. Missing means the
  repository hasn't chosen, and an empty list means it runs full only.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A branch with two review rounds that each commit a fix, and no
  failing full run, records exactly one full run in its event log.
- **SC-002**: In this repository, a light run after a skill-text fix finishes
  in under a minute.
- **SC-003**: No branch reaches `check-body` with only a light pass and no open
  PR without a finding.
- **SC-004**: A light run at the same commit as a full pass leaves the full pass
  reported by `wfctl status`.
- **SC-005**: A repository with no `verify_light` sees no change in which runs
  `wfctl status` asks for.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`,
  all green.
- `uv run wfctl check config` on this repository after declaring
  `verify_light`.
- `uv run wfctl install-skills` and `uv run wfctl doctor`, since the change
  edits skills under `wfctl/agents/`.
- Unit tests for each acceptance scenario above, using the existing
  `tests/test_verify.py`, `tests/test_evidence.py`, and `tests/test_timings.py`
  patterns, and a fake tracker for the open-PR lookup.
- Tests for the test-selection script, covering each of User Story 5's rules.
- An end-to-end run on this branch: two review rounds that each commit a fix,
  then `wfctl timings` and `events.jsonl` show one full run.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- The PR lookup reuses the tracker's `branch` read, which the session report
  already makes, so no new tracker verb is needed.
- #669 may later replace this repository's file-name matching with a better
  test selector. This issue's first version matches file names, as #935's own
  text suggests, and doesn't wait on #669 or #671.
- `tests/conftest.py` stays unedited here, since #936 is measuring why each run
  is slow and will recommend changes there.
