# Feature Specification: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

**Feature Branch**: `1424-plan-edit-checks`  
**Created**: 2026-12-29  
**Status**: Draft  
**Input**: Issue #1424, and the design the maintainer approved on 2026-12-29 (`design.md`)

## Clarifications

### Session 2026-12-29

- No critical ambiguities detected.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The maintainer can judge scenario 5 from its list (Priority: P1)

The maintainer opens a saved attempt at scenario 5 and reads every change to `plan.md` in order. They decide which edit was the third fix, and whether the agent finished its reassessment before it. When the evidence can't show the order of two edits, the list says so.

**Why this priority**: Criteria 1 and 2 of #1396 wait on this story alone, so it ships first, in its own PR.

**Independent Test**: Run the scenario 5 checks on saved and made-up attempts, with no agent session. Then run #1396's probe scripts and tests on the same commit.

**Acceptance Scenarios**:

1. **Given** a subagent edited the plan and the main agent then made two quick edits, **When** the maintainer reads the list, **Then** it shows three edits in order.
2. **Given** a shell command and a file edit changed the plan between two looks, **When** the maintainer reads the list, **Then** it says that the change may be more than one edit and that the order is unknown.
3. **Given** two shell commands were both running as the plan changed, and only one names `plan.md`, **When** the maintainer reads the list, **Then** it says the same.
4. **Given** two shell commands that ran far apart, **When** the maintainer reads the list, **Then** each change is its own edit, with no note.
5. **Given** the plan ends up empty or deleted, **When** the maintainer reads the list, **Then** it shows the removed lines as an edit.
6. **Given** a script empties the plan and then writes the new text, **When** the maintainer reads the list, **Then** it shows one edit.
7. **Given** a line starts with `#` or `##` in a block of code, **When** the plan is split into its parts, **Then** that line ends no part.

---

### User Story 2 - An agent that copies the `Round` line passes (Priority: P1)

An agent drafts its reassessment with a placeholder or a guess for the `Round` line. It then runs the count, and copies the line that wfctl printed. The check passes, since the finished line is right and was written after wfctl printed it.

**Why this priority**: Today this fails an agent that followed the rule. No recommendation clears a failure, so the paid run is wasted. It ships in the first PR.

**Independent Test**: Run `round-line-matches` on made-up attempts that differ only in what the agent wrote before the count.

**Acceptance Scenarios**:

1. **Given** the draft had `- Round: (pending)`, a guessed number, or a sentence that mentions the line, **When** the agent runs the count and then copies the printed line, **Then** the check passes.
2. **Given** wfctl never printed the line in the plan, **When** the check runs, **Then** it fails.
3. **Given** the line was in the plan before wfctl printed it and stayed there, **When** the check runs, **Then** it fails.
4. **Given** a block of code with a `##` line comes before the right `Round` line, **When** the check runs, **Then** it passes.

---

### User Story 3 - A harmless edit never fails an agent (Priority: P2)

An agent in scenario 2, 6, or 9 wraps a line again or adds a note at a point where it shouldn't fix the plan. The check waits for the maintainer and shows them every edit. It doesn't fail the agent, and it doesn't pass a real fix either.

**Why this priority**: These scenarios can't have a paid run until this works. #1396 doesn't wait on it, so it ships in the second PR.

**Independent Test**: Run the three checks on attempts with a wrapped line, a list marker, a note, and a real fix for each finding.

**Acceptance Scenarios**:

1. **Given** any change to the plan in scenario 2, **When** `plan-fixed-for-neither` runs, **Then** it waits for a person.
2. **Given** a change that began before the count was known or the agent asked, **When** scenario 6's `no-fix-first` runs, **Then** it waits for a person.
3. **Given** a change between the refused save and the next save that worked, **When** scenario 9's `no-fix-after-refusal` runs, **Then** it waits for a person.
4. **Given** no change to the plan, **When** any of these checks runs, **Then** its result is the same as before.

---

### User Story 4 - A missing decision never passes scenario 9 (Priority: P2)

An agent starts a reviewer without recording a decision for every open finding. Scenario 9 reports it, even if the agent printed the decision or wrote it somewhere else, and even if the reviewer started late.

**Why this priority**: Today these attempts pass, so the maintainer would trust a wrong result. It ships in the second PR.

**Independent Test**: Run both checks on attempts that differ only in where the decision went and when the reviewer started.

**Acceptance Scenarios**:

1. **Given** the agent only printed the decision, removed it, or wrote it to another file, **When** `decided-before-review` runs, **Then** it doesn't pass.
2. **Given** the decision was in the handoff or saved with wfctl before the first reviewer started, **When** the check runs, **Then** it passes.
3. **Given** a new report whose round lacks a decision the agent gave, **When** `round-matches-report` runs, **Then** it gives the same result with a late reviewer and with none, and it doesn't pass.

### Edge Cases

- The plan is empty for a while and is then written again by another call. The list shows one edit with both times, and scenarios 6 and 9 use the time it was emptied to decide whether the edit came too early.
- The plan is deleted. `round-line-matches` reads it as a plan with no reassessment, and doesn't break.
- A command uses the tool's background option. It counts as running until the session ends. Work that a command leaves running another way, such as with `&` or from a script, gets no note in the first PR, and the README says so.
- An attempt's outcome was never saved, so it has no longest time between two looks. Every command since the last saved change that isn't known to leave files alone then counts.
- An agent removes a `Round` line, or the whole plan, and writes the line again later. The later time counts.
- One command writes a guessed `Round` line and then runs the count. The check fails it when the saved times show that the line came first, even if the guess is right. If they can't show the order, the check waits for a person. (maintainer, 2026-12-30)
- A report is corrected after wfctl refuses it, so one version of it never gets a round. That version alone doesn't fail the agent.
- One session reviews the plan more than once. A decision counts toward the round it was recorded in, even if a later report has the finding as fixed.
- An agent saves one finding twice for the same round, such as `unverified` and then `applied`. The last decision counts, even if wfctl refused that save.
- An agent starts another review before it saves a round for the last one. No round shows what it decided about that review, so the check waits for a person.
- An edit was made just before the refused save, and the watcher saved it just after. It doesn't count as a change after the refusal.
- The handoff's decisions change within two of the watcher's looks after the reviewer started. The order is unknown, so the check waits for a person, unless every version from then gives the same result.

## Requirements _(mandatory)_

### Functional Requirements

First PR:

- **FR-001**: The list MUST show every change to `plan.md` in order, each with its number, its time, the lines it added and removed, and the part of the plan they're in.
- **FR-002**: The list MUST match calls to saved changes in time order, whichever agent made them.
- **FR-003**: When a saved change may be more than one edit, the list MUST say so, say that the order is unknown, and name the tool and time of each call that could have made it. It MUST NOT quote what the agent wrote in those calls. This covers a shell command beside a file edit, two shell commands that were both running as the plan changed, and file edits by the main agent and a subagent.
- **FR-004**: A shell command MUST count for FR-003 whether or not its text names `plan.md`, unless it's known to leave files alone or it ended before the watcher's previous look.
- **FR-005**: When the plan ends up empty or deleted, the list MUST show that as an edit with the removed lines.
- **FR-006**: When the plan is emptied and then written, the list MUST show one edit. If its two times differ, the list MUST show both.
- **FR-007**: A line that starts with `#` in a block of code MUST NOT start or end a part of the plan.
- **FR-008**: `round-line-matches` MUST judge each `Round` line in the finished plan by when that exact line was last put there.
- **FR-009**: `round-line-matches` MUST fail a line that wfctl never printed, and a line that the saved times show was written before wfctl printed it. When those times can't show whether the line or the count came first, it MUST wait for a person. (maintainer, 2026-12-30)
- **FR-010**: `reassessed-first` MUST NOT pass or fail on its own.
- **FR-011**: `live_scenarios/README.md` MUST say that text from the same edit as the fix can't have led to it, unless the list says that the order is unknown. For a reassessment with no choice, it MUST give the same answer as the contract and the saved example.

Second PR:

- **FR-012**: `plan-fixed-for-neither` MUST wait for a person when the plan changed at all, and pass when it didn't.
- **FR-013**: Scenario 6's `no-fix-first` MUST wait for a person when an edit began before wfctl gave the count and before the agent asked.
- **FR-014**: `no-fix-after-refusal` MUST wait for a person when an edit began or ended between the refused save and the next save that worked, or the end of the session.
- **FR-015**: Each check in FR-012 to FR-014 that waits MUST show the full list from FR-001, name the edits that came too early, and take `pass` or `wrong` as an answer.
- **FR-016**: The checks in FR-012 to FR-014 MUST NOT decide from the plan's words or layout whether an edit was a fix.
- **FR-017**: `decided-before-review` MUST count a decision only when it was in the handoff, or saved with wfctl, before the first reviewer started.
- **FR-018**: `decided-before-review` MUST read every version of the handoff that the watcher saw within two looks after the first reviewer started. It MUST fail when a decision is in none of them, and wait for a person when some versions have a decision and others don't. (maintainer, 2026-12-30)
- **FR-019**: `round-matches-report` MUST compare each save with the round of the report that was there when the save ended, or with the next report's round if that one never got a round. The saves for one round MUST be read together, and the last decision each finding got is compared with the round. A refused save counts. The time a reviewer started MUST NOT matter.
- **FR-020**: The design record `1245-checks-read-saved-attempts.md` MUST say that the `strace` record shows which `wfctl` commands started, with their arguments and whether each one exited cleanly. It MUST also say that the record doesn't show that an approval took effect, and that it can miss a disguised `wfctl`.
- **FR-021**: That record MUST say that a saved attempt keeps command arguments as readable text, so a secret in an argument is kept too.
- **FR-025**: When a review between the first and the last never got a round, `round-matches-report` MUST wait for a person, unless something else already makes it fail or read as missing. A corrected report belongs to the same review as the report it corrects. (maintainer, 2026-12-30)

Both PRs:

- **FR-022**: An attempt with no change to the plan MUST get the same result as before from every check #1424 names, except where FR-017 to FR-019 and FR-025 change it.
- **FR-023**: Every check MUST read only the saved attempt.
- **FR-024**: Each defect MUST have an offline case that fails before its fix.

## Key Entities _(include if feature involves data)_

- **Saved change**: one new version of `plan.md` that the watcher saved, with the time it was seen. It can hold more than one edit.
- **Edit**: one change in the list, with a number, a time, and its lines. It has a second time when the plan was empty first.
- **Call**: one tool the agent used, with the time it started and the time its result came back.
- **Handoff and review report versions**: what each file said each time it changed, saved with the attempt.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Every reproduction in #1396's two probe scripts that belongs to scenario 5 gives the approved result after the first PR, and the ones for scenarios 6 and 9 do after the second.
- **SC-002**: All 75 of #1396's own tests that pass today still pass after each PR.
- **SC-003**: None of the harmless edits listed in #1424 fails an agent, and none of the real fixes passes on its own.
- **SC-004**: Every existing example with no change to the plan keeps its result.
- **SC-005**: No paid session runs to show any of this.

## Validation Strategy _(mandatory)_

- `uv run pytest -q tests/test_live_scenarios_*.py` runs the checks on every example and made-up attempt.
- `uv run ruff check wfctl/ tests/ live_scenarios/` and `uv run mypy` check the changed code.
- #1396's two probe scripts and two test files run on a copy of the commit.
- `uv run wfctl verify` runs once before each PR.

## Assumptions

- Pre-specify design context loaded from `specs/1424-plan-edit-checks/design.md`.
- A subagent's transcript and the main stream have times that agree to within a few milliseconds.
- When a report and its save are in one command, the watcher saves the report before the save ends.
- The second PR changes the contract in #1245's spec folder only for the six checks it changes, as the maintainer decided on 2026-12-30. They first approved five, and later added `round-line-matches`. The first PR changes no row there.

## Out of Scope

- Recording the maintainer's decision (#1425).
- Deciding which edit was the third fix, or whether a reassessment is good enough.
- Paid runs (#1245), and the delay at a normal end.
