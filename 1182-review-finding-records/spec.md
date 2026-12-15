# Feature Specification: Review rounds record their findings

**Feature Branch**: `1182-review-finding-records`
**Created**: 2026-12-15
**Status**: Draft
**Input**: Issue #1182 and `design.md`

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A round's findings are on record (Priority: P1)

After a plan review or testing review round, the agent records what it decided. The spec folder then holds an entry for every finding in that round's report, including the ones nobody decided.

**Why this priority**: Without it, a finding carried from round to round looks the same as one that was handled. The other stories read this record.

**Independent Test**: Record one report with an empty table, and check that every finding has an entry.

**Acceptance Scenarios**:

1. **Given** a plan review report with a BLOCKER, a MAJOR, and a MINOR, **When** the agent records a table that decides only the BLOCKER, **Then** the round's file holds three entries, and the MAJOR and MINOR have no disposition.
2. **Given** a testing review report, **When** the agent records it, **Then** each `TR` finding has an entry with its priority and status.
3. **Given** a table naming an ID the report doesn't have, **When** the agent records it, **Then** wfctl refuses, names the ID, and writes nothing.
4. **Given** a recorded round, **When** the agent records the same report again with one more decision, **Then** the same file holds the new decision and the earlier ones.

---

### User Story 2 - A repeated finding shows it was never decided (Priority: P1)

A re-review carries a finding forward under its ID. The new round's entry links to the earlier one and reads as undecided unless someone decides it.

**Why this priority**: This is the #434 failure, where 14 findings stayed open through four rounds and nothing showed it.

**Independent Test**: Record two rounds where a MAJOR repeats with no decision.

**Acceptance Scenarios**:

1. **Given** round 1 left PR-002 undecided, **When** round 2's report carries PR-002 as open and is recorded with no decision for it, **Then** round 2's entry links to round 1's and has no disposition.
2. **Given** round 1 deferred PR-002, **When** round 2 carries it with no decision, **Then** round 2's entry has no disposition.
3. **Given** a finding raised again under a new ID, **When** the agent names the earlier ID in `same_as`, **Then** the entry links to the earlier finding.

---

### User Story 3 - A plan fix cites the plan it produced (Priority: P2)

A finding fixed by editing the plan has no commit. Its evidence is the plan's new identity.

**Why this priority**: Without it, the record can't hold the most common plan review fix.

**Independent Test**: Edit the plan after a review, then record the finding as applied with the plan's new identity.

**Acceptance Scenarios**:

1. **Given** `plan.md` changed since the review, **When** the agent records PR-001 as `applied` with the plan's current identity, **Then** the entry holds that identity under evidence kind `doc` and names no commit.
2. **Given** an identity that isn't the file's current one, or is the one the review read, **When** the agent records it, **Then** wfctl refuses and says which.

---

### User Story 4 - Measurement counts review findings (Priority: P2)

`wfctl measure` counts plan review and testing review findings by disposition, next to code review findings.

**Why this priority**: #1038 needs these counts to judge whether the reviews are worth their cost.

**Independent Test**: Measure a branch with one recorded round and one unrecorded round.

**Acceptance Scenarios**:

1. **Given** a recorded round, **When** `wfctl measure` runs, **Then** it shows the findings raised, repeated, fixed, and undecided, and the count for each disposition.
2. **Given** a round nobody recorded, **When** `wfctl measure` runs, **Then** that round's dispositions read as unavailable, never 0.

---

### User Story 5 - Status reports an undecided MAJOR (Priority: P2)

`wfctl status` shows when the plan review pass is done while an open MAJOR finding has no disposition.

**Why this priority**: It makes the gap visible on the branch where it happens, not only in a later measurement.

**Independent Test**: Read status on a branch whose plan review is done with one undecided MAJOR.

**Acceptance Scenarios**:

1. **Given** the plan review pass is done and PR-002 is an open MAJOR with no disposition, **When** the user runs `wfctl status`, **Then** it names PR-002 as undecided, and the next command is the same as before.
2. **Given** PR-002 then gets a disposition, **When** the user runs `wfctl status`, **Then** it reports no undecided finding.

---

### User Story 6 - The review instructions say to record (Priority: P1)

An agent following the installed `plan-review` command or the testing review skill records each round without being told separately.

**Why this priority**: A command no instruction names never runs.

**Independent Test**: Follow the installed instructions through one round on a fixture feature.

**Acceptance Scenarios**:

1. **Given** an installed tree, **When** an agent follows `/plan-review` through one round, **Then** both rounds' files exist under `findings/`.

### Edge Cases

- A report with no findings is recorded with an empty list. It then reads as a recorded round with 0 findings, not as an unrecorded one.
- A report with no `## Findings` section, or whose `Review state` is `not run`, is refused.
- A heading under `## Findings` that wfctl can't read as one finding is refused by line, such as `### PR-001 to PR-012`. So is a finding with no priority or status, and an ID that appears twice.
- A plan review summary whose `BLOCKER`, `MAJOR`, or `MINOR` count disagrees with the open findings listed is refused, since a finding may be missing.
- A finding heading inside a fenced block is an example, not a finding.
- A round file that was edited by hand and no longer parses makes recording refuse, makes measurement read the round as unavailable, and makes status say the record can't be read. None of them crash.
- A round whose report changed after it was recorded still counts in measurement, since each report is meant to be overwritten.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `wfctl review findings --report <plan-review|testing-review> --file <table>` MUST write one entry for every finding in that report, at every priority, with its ID, priority, status, and, when given, its disposition and evidence.
- **FR-002**: The command MUST take either a review group or `--report`, never both and never neither. `--run` MUST be refused with `--report`. The existing group form MUST behave as it does today.
- **FR-003**: A finding the table leaves out MUST be stored with no disposition. wfctl MUST NOT store one for it.
- **FR-004**: The command MUST refuse an entry whose ID isn't in the report, and two entries for one ID.
- **FR-005**: The command MUST refuse a report it can't read in full, as the edge cases list, naming the file and line where there is one. A refusal writes nothing.
- **FR-006**: Each round MUST have its own file, `findings/<review>/<NNN>.json` in the spec folder. A report that matches the latest round's recorded hash updates that round. Any other report starts the next one.
- **FR-007**: Updating a round MUST keep each stored decision the new table doesn't mention, and replace the one it does.
- **FR-008**: An entry whose ID appeared in an earlier round of the same review MUST link to the latest such entry through `same_as`. Its earlier disposition MUST NOT be copied.
- **FR-009**: `same_as` in the table MUST name another finding ID of the same review, in this round or an earlier one. When both have the ID, the link names the latest earlier round. A link that forms a loop, names itself, or is given for an ID an earlier round already has MUST be refused.
- **FR-010**: `applied` and `accepted` MUST name either a commit on the branch or evidence of kind `doc` whose ref is `<file> <identity>`, where the file is in the spec folder.
- **FR-011**: A `doc` identity given for a fix MUST be the file's current identity, or the one already stored for that finding in this round. It MUST NOT be the identity the review read. `test-plan.md` is identified by its planned part, and the identity the review read is the planned-part row of `testing-review.md`, for both reviews. A plan review finding's fix also can't cite a test plan that's unchanged from the `test-plan.md` row of `plan-review.md`. If the review's report has no row for `test-plan.md`, or a plan review's has none for `plan.md`, wfctl MUST refuse the fix, unless the plan review listed `test-plan.md` as `absent`. If no row names any other file, wfctl checks only that the identity is current.
- **FR-012**: The other disposition rules of `wfctl review findings` MUST apply unchanged, except that `escalated` is allowed for `testing-review` and refused for `plan-review`.
- **FR-013**: A finding marked as a security finding MUST follow the existing withholding rule, including when it's linked to one in another round, and including when a later table leaves the mark out. While details are withheld, a `doc` identity given for a fix is checked and then left out of the record, the way commits are checked and then counted. Any other ref is refused, as it is today.
- **FR-014**: `wfctl measure` MUST read round files with the reader it uses for code review records, and MUST report each round's findings raised, repeated, fixed, and undecided, and each disposition's count.
- **FR-015**: A review pass with no round file MUST read as unavailable in `wfctl measure`, and so MUST a round file it can't read. Neither reads as 0.
- **FR-020**: Across rounds, a finding MUST count as undecided or fixed by its latest recorded round, so a finding decided later doesn't stay undecided in the total.
- **FR-016**: `wfctl measure` MUST NOT publish a summary or an evidence ref from a round file.
- **FR-017**: `wfctl status` MUST report the open MAJOR findings in the current plan review report that have no disposition, and name their IDs, including while the plan review pass is done. A report with no matching round file counts every open MAJOR as undecided.
- **FR-018**: The report in FR-017 MUST NOT change any step's state, the next command, or `attention`.
- **FR-019**: The `/plan-review` command, the `plan-review` skill, and the `testing-review` skill MUST tell the agent when to record a round and how. Every report MUST be recorded once its review finishes, and again with the agent's decisions before anything overwrites it. The `/plan-review` command MUST be granted the recording command. The reviewer itself doesn't record, since it doesn't decide dispositions.

## Clarifications

### Session 2026-12-15

- Q: Does a finding the reviewer marked `fixed` read as undecided when nobody recorded a disposition for it? → A: No. Its entry has no disposition, and it counts as fixed. Only open findings count as undecided.
- Q: A plan review carries an open testing finding under its own ID, such as PR-050 for TR-022. Is that one finding or two? → A: Each review's record holds its own entry. Measurement counts each review separately and never adds the two.

## Key Entities

- **Round**: one run of a plan review or testing review, identified by its review name and number.
- **Finding entry**: one finding in one round, with the reviewer's ID, priority, status, and the agent's disposition and evidence.
- **Table**: the agent's JSON list of the findings it decided.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Every finding in a recorded report has an entry. Removing one entry makes the reconciliation test fail and name it.
- **SC-002**: A finding repeated across two rounds with no decision reads as undecided in both, and the second links to the first.
- **SC-003**: A user can tell from `wfctl status` alone which MAJOR findings of the current plan review nobody decided.
- **SC-004**: No unrecorded round shows a count of 0.
- **SC-005**: The command reads at least 87 of the 88 stored reports checked on 2026-12-15, apart from the four plan reviews whose own MINOR count is wrong.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, run together by `uv run wfctl verify`.
- `uv run wfctl install-skills`, then a walkthrough that follows the installed `/plan-review` through one round.
- `uv run wfctl doctor`.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The agent records a round before the next one overwrites its report. A round that was overwritten first reads as unavailable.
- The record's location is the maintainer's decision. This spec uses the proposal in `design.md`.
- Holding the pipeline on an undecided finding is #100's, and which decisions carry over is #1039's.
