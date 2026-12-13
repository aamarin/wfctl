# Feature Specification: Delivery measurement as a tested wfctl command

**Feature Branch**: `1143-measurement-capability`
**Created**: 2026-12-12
**Status**: Draft
**Input**: `design.md` and `measurement-contract.md` in this folder. The report answers why each verification ran, what it accomplished, and what it cost. Secondary facts are kept only when a source already records them. Each review run saves why it was started and the method versions, not who asked.

## Clarifications

### Session 2026-12-12

- Q: Nothing records which earlier fix introduced a finding. What does this change record? → A: A count. When starting a review run, the agent states how many of the previous run's findings were caused by earlier fixes.
- Q: Are these three error cases handled as proposed: an unreadable tracker, a damaged records line, and an unknown review reason? → A: Yes, as a starting point to revisit after results.
- Q: Does automatic collection go on after the `measure` label is removed? → A: No. Records already collected stay, and a run by hand still works.
- Q: What does a run by hand do when it can't read the label history? → A: It still measures, using the intervals already stored, and prints a warning.
- Q: After `--recover` on an unlabelled branch, what does a run with no option cover? → A: The whole branch up to now, as if nothing had been recovered.

## User Scenarios & Testing _(mandatory)_

The maintainer decides what changes in the method. An agent evaluating the method is the main reader of the measurement.

### User Story 1 - See what a delivery cost (Priority: P1)

A user runs `wfctl measure` on a branch, in any repository that uses wfctl, and gets the tokens, agent time, waiting time, prompts, compactions, and restarts for that delivery, broken down by role, stage, and model.

**Why this priority**: Cost is the base of every comparison, and today only an untested script in wfctl's own repository computes it.

**Independent Test**: Run the command over fixture agent logs in a fixture repository, and compare the totals with the current script's totals for the same logs.

**Acceptance Scenarios**:

1. **Given** a branch with agent logs, **When** the user runs `wfctl measure`, **Then** the branch's spec folder holds a machine-readable summary, the records behind it, and a readable report.
2. **Given** a repository other than wfctl, **When** the user runs the command, **Then** it produces the same three files without needing any part of wfctl's own layout.
3. **Given** a branch whose logs are gone and were never collected, **When** the user runs the command, **Then** the values that depend on them read as `unavailable` with a reason, never as 0.

### User Story 2 - See why each review ran and what it found (Priority: P1)

A reader sees every plan, testing, code, and security review iteration on the branch: why it was started, what made it due, what it cost, what it reported, what changed before the next one, and how it ended.

**Why this priority**: Two deliveries with the same iterations and tokens can differ completely in value. Without this, the report can't tell a useful review from a repeated one.

**Independent Test**: Build a fixture branch with several review runs, including one that never completed, and read the list from the summary.

**Acceptance Scenarios**:

1. **Given** a review run started with a reason, **When** the branch is measured, **Then** the iteration shows that reason and the method versions in use when it started.
2. **Given** a review run started without a reason, **When** the branch is measured, **Then** the reason reads as `unavailable`.
3. **Given** a run that never completed, **When** the branch is measured, **Then** it's still listed, with its elapsed time `unavailable`.
4. **Given** a run started with a count of findings that earlier fixes caused, **When** the branch is measured, **Then** the previous run shows that count, and a run nobody gave a count for reads as `unavailable`, not 0.
5. **Given** findings that nobody has identified across runs, **When** the branch is measured, **Then** the report gives counts per report and doesn't claim which findings are new, repeated, or resolved.

### User Story 3 - Collect without being asked (Priority: P2)

A user adds the `measure` label to an issue, and wfctl collects when a review run completes, when a session ends, and at pre-open.

**Why this priority**: Agent logs get deleted, so evidence that waits for someone to run a command is often lost.

**Independent Test**: With the label set, run each of the three commands and check that records were added, then repeat with a source that fails.

**Acceptance Scenarios**:

1. **Given** an issue labelled `measure`, **When** any of the three moments happens, **Then** new records are added and nothing is committed or pushed.
2. **Given** an issue without the label, **When** the same commands run, **Then** nothing is collected.
3. **Given** a collection that fails, **When** the command finishes, **Then** it prints one warning line and its own result is unchanged.
4. **Given** records collected earlier, **When** the logs are deleted and the branch is measured again, **Then** every earlier record and total is still there.

### User Story 4 - Recover a missed interval (Priority: P3)

A user measures a time range that wasn't enrolled, while the sources still exist.

**Why this priority**: It makes older deliveries usable as baselines.

**Independent Test**: Run recovery over fixture logs for a range with no enrollment.

**Acceptance Scenarios**:

1. **Given** an unmeasured range, **When** the user recovers it, **Then** the interval is marked as recovered, so a reader can tell it from a prospective one.

### Edge Cases

- A branch with no review runs gets an empty review list, and its cost values are still reported.
- The label is removed and added again, so the branch has several intervals.
- The installed skills change between two collections, and the skill version reads as `partial`.
- A reviewer call can't be linked to one review slot, so that slot's tokens and observed model read as `unavailable`.
- A reviewer runs outside the agent, such as Codex, and its usage reads as `unavailable`.
- A reader meets a summary with a format version it doesn't know and refuses it.
- A testing review's earlier runs were replaced on disk, so they read as `partial`.
- A plan review was interrupted before writing its scan section, so it's listed as unrecorded.

## Requirements _(mandatory)_

### Functional Requirements

**Command and files**

- **FR-001**: `wfctl measure [branch]` MUST measure one branch, defaulting to the current one, with a compact default output, a structured output option, and a recovery option that takes a start and an end.
- **FR-002**: Each measurement MUST write three files to the branch's spec folder: a versioned summary, the records it was computed from, and a readable report generated from the summary.
- **FR-003**: The readable report MUST answer, in order, why each verification ran, what it accomplished, and what it cost.
- **FR-004**: The summary MUST be rebuildable from the records alone, and the same records and rules MUST give the same digest.
- **FR-005**: A collection MUST add to the records already there and never drop one. A records line it can't read MUST be kept, with a warning, and totals MUST read as `partial`.
- **FR-006**: Records and summary MUST NOT depend on which agent produced them, so support for another agent changes only how its sources are read. Only Claude Code is supported here.

**Values**

- **FR-007**: Every value MUST carry its unit, source, availability (`measured`, `estimated`, `partial`, or `unavailable`), and attribution (`recorded`, `stated`, or `inferred`).
- **FR-008**: An unavailable value MUST be empty with a reason, and a total over values with any gap MUST be `partial`.
- **FR-009**: Cost MUST cover tokens and agent time by role, stage, model, and review iteration, with compaction and measurement overhead shown on their own.
- **FR-010**: The summary MUST state which model each call used, which model each reviewer slot asked for, and where the two differ.
- **FR-011**: The summary MUST identify the method: wfctl version, skill bundle hash, agent version, and the trunk's configuration.
- **FR-012**: The summary MUST state the verification outcome: verify results, review verdicts, sign-offs, and whether the PR was opened.
- **FR-013**: Each usage measurement that #1155 needs MUST be produced from existing evidence or listed as `unavailable` with the reason.

**Review iterations**

- **FR-014**: The summary MUST list every plan, testing, code, and security review iteration, including unfinished ones, with what made it due, what changed since the last one, its reviewers, tokens, time, findings, the corrections before the next one, and how it ended.
- **FR-015**: Starting a code or security review run MUST accept why it was started, as one of `first`, `correction`, `changed-input`, `asked`, or `other`, and save it with the method versions at that moment. Any other reason MUST be refused, naming the allowed ones.
- **FR-016**: A plan review MUST record the same reason in its scan section.
- **FR-025**: Starting a review run, including a plan review pass, MUST accept how many of the previous run's findings were caused by earlier fixes. The value is optional, attributed as `stated`, and `unavailable` when not given.
- **FR-017**: The measurement MUST be built from the review records wfctl already keeps and MUST NOT create a second record of a review.
- **FR-018**: A secondary fact, such as who started a review, MUST be kept only when a source already records it.
- **FR-019**: The measurement MUST NOT judge an iteration, a finding, or a method.

**Collection**

- **FR-020**: Collection MUST happen only for issues labelled `measure`, read through the tracker backend, or when a user runs the command.
- **FR-021**: While an issue carries the `measure` label, wfctl MUST collect when a review run completes, when a session ends, and at pre-open.
- **FR-022**: Collection MUST make no model call, MUST NOT commit or push, and MUST NOT change any gate, review cap, or approval.
- **FR-023**: A failed collection MUST print one warning and let the command carry on. When the tracker can't be read to check the label, that automatic collection is skipped with the warning. A run by hand still measures, with a warning.

**Content**

- **FR-024**: The files MUST hold no message text, finding text, command line, path, credential, or relay reason.

## Key Entities _(include if feature involves data)_

- **Interval**: A measured time range on a branch, set by the label or by recovery.
- **Record**: One fact read from a source, such as a model call, an event, or a commit, with an identity that stays the same across collections.
- **Review iteration**: One review run or plan review pass, with its reason, method, reviewers, cost, findings, and ending.
- **Summary**: The versioned totals, identities, and availability computed from the records.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: On the #1114 and #1115 baseline fixtures, the command's totals match the current script's totals to the token.
- **SC-002**: A reader can answer why each review ran, what it reported, and what it cost from the measurement files alone, without opening an agent log.
- **SC-003**: No value that's missing its source is ever reported as 0.
- **SC-004**: Collecting, deleting the logs, and collecting again loses no record and changes no total.
- **SC-005**: Fixture logs that contain message text, commands, paths, and credentials leave none of them in any measurement file.
- **SC-006**: On one real session, the command's totals have been compared with the current script's totals on the same logs, and any difference is explained.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- Tests over fixture agent logs for SC-001, SC-003, SC-004, and SC-005.
- A test in a fixture repository that isn't wfctl.
- One manual run on a real Claude Code session for SC-006.
- `uv run wfctl install-skills`, then a review run that passes a reason, since the review skill and plan review wrapper change.

## Assumptions

- Pre-specify design context loaded from `design.md` and `measurement-contract.md`.
- Finding identity, duplicates, and disposition come from #1159, built in parallel. Until it ships, new, repeated, and resolved findings read as `unavailable`.
- The count of findings caused by earlier fixes says how often it happens, not which fix caused which. That link is left to #1159 and #1088's retrospective. A branch's last run has no next run to report it, so it reads as `unavailable`.
- Reviewer calls can be linked to their review slot often enough to compare reviewers. This isn't verified yet.
- On a subscription plan, Claude Code reports no token totals to compare with. Its `/cost` and `/usage` commands show only the share of the plan's session and weekly limits used, and it writes no totals to a file. Its session logs still record each message's token usage, so the command reads the same figures on a subscription as on an API key. That's why SC-006 compares the command with the current script, which reads those logs independently, rather than with Claude Code. A comparison with Claude Code's own totals needs a session billed through an API key, where `/cost` prints them, so it's left out of this feature.
- Publication stays with the existing spec storing, so measurements collected after the last store stay local until the next one.
