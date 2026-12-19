# Feature Specification: Trace agreed criteria into the test plan and flag stale walkthroughs

**Feature Branch**: `1278-acceptance-trace`
**Created**: 2026-12-18
**Status**: Draft
**Input**: `design.md` in this spec folder, written by brainstorm under auto-approve, and issue #1278 as narrowed by the maintainer on 2026-12-18.

## Clarifications

### Session 2026-12-18

- Q: What does the coverage check do with a test plan whose issue row is the older `issue #<n>` form instead of `agreed-scope.md`? → A: It counts coverage against the agreed scope and skips the identity comparison, since the plan contract tells a plan written before the agreed scope existed to keep that row.
- Q: Does the stale walkthrough check count uncommitted edits? → A: No. It compares the `ran at` commit with HEAD, and pre-open already records a dirty tree in its result, which makes the step's result stale on its own.
- Q: What does the stale check do with a `ran at` value that isn't a commit git can resolve? → A: It reports the row stale as not in the branch's history, so an unreadable commit never reads as current.

### Session 2026-12-19

- Q: Does an `issue #<n>` row still skip the comparison after the scope is amended? → A: No (maintainer). This replaces the first answer of 2026-12-18. A row whose id differs from `agreed-scope.md`'s reads as an earlier agreed scope.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The agent finds a missing criterion before any code (Priority: P1)

The maintainer agrees an issue's acceptance criteria with the agent. Before implementation starts, the agent runs plan review and analyze, and both report any agreed criterion that no planned test covers. The maintainer no longer reopens the issue to compare each criterion with the plan.

**Why this priority**: In #1212 and #1181, a criterion went missing from the plan even though every planned task had a test. A gap found before the code costs one plan edit, and a gap found at the PR costs a rework.

**Independent Test**: Save an agreed scope with six criteria, write a test plan whose obligations name five of them, and run the scope check. It reports the sixth by number and first words.

**Acceptance Scenarios**:

1. **Given** an agreed scope with six criteria and a test plan naming five, **When** the agent runs the scope check, **Then** it prints that one of six criteria has no obligation, names it, and says to add an obligation or ask the maintainer to amend the issue.
2. **Given** a criterion named only by a withdrawn obligation, **When** the scope check runs, **Then** the criterion reads as uncovered, and the line names the withdrawn obligation and its reason.
3. **Given** a criterion named only by an escalated obligation, **When** the scope check runs, **Then** it reads as waiting on the maintainer.
4. **Given** the maintainer amended the scope after the test plan was written, **When** the scope check runs, **Then** it reports that the plan was written against an earlier scope, counts nothing, and names `/test-planning`.
5. **Given** a `✗ acceptance-coverage` line, **When** plan review or analyze runs, **Then** it records the line as a finding.

---

### User Story 2 - Pre-open flags a walkthrough that ran on older code (Priority: P1)

The agent ran a walkthrough and recorded the commit it ran at. Later commits changed the code. Before the PR opens, pre-open reports the walkthrough as stale and lists the commits that changed code since, so the agent reruns it or says why it can't.

**Why this priority**: In #1276, the PR disclosed that the live approval steps ran on earlier code, the full suite passed, and the PR claimed to close the issue anyway. Nothing asked for the walkthrough to run again.

**Independent Test**: In a scratch repository, record a walkthrough row at one commit, add a commit that changes code, and run pre-open. It reports the row stale and lists the commit.

**Acceptance Scenarios**:

1. **Given** a walkthrough row that ran at a commit followed by a code change, **When** pre-open runs, **Then** it reports the row stale, lists the commits that changed code, and the agent has a problem to fix.
2. **Given** later commits that change only tests, docs, or release notes, **When** pre-open runs, **Then** the row stays current.
3. **Given** a merge from `main` that changes code, **When** pre-open runs, **Then** the row is stale and the merge is listed.
4. **Given** a walkthrough commit that a rebase removed from the branch's history, **When** pre-open runs, **Then** it reports that the commit isn't in the branch's history.

---

### User Story 3 - A fully covered delivery needs no long report (Priority: P2)

When every criterion has an obligation and every walkthrough is current, the agent reports one count line for coverage and one passing line per check. The maintainer reads nothing more.

**Why this priority**: The issue asks for a brief count and exceptions by default, and the last demonstration case is a delivery that needs no lengthy report.

**Independent Test**: Run the scope check and pre-open on a plan that names every criterion and has current walkthroughs. Coverage prints one line.

**Acceptance Scenarios**:

1. **Given** every criterion has a covering obligation, **When** the scope check runs, **Then** it prints exactly one coverage line with the count.
2. **Given** the same plan and current walkthroughs, **When** pre-open runs, **Then** both checks pass with no problems.

---

### Edge Cases

- No test plan exists yet. The scope check prints an information line and keeps its exit code, and pre-open reports a problem the agent fixes by running `/test-planning`.
- The agreed scope has no acceptance criteria heading. The scope check says there is nothing to cover.
- No agreed scope is saved. The scope line already says so, and coverage prints nothing of its own.
- An obligation names a criterion number the agreed scope doesn't have. The check reports the obligation and the number.
- An obligation row has fewer cells than the table's header, or the test plan has no `Obligations` heading. The row counts as no obligation, and nothing crashes.
- A `Source` cell names several sources, such as `AC2, FR-003`. Each criterion number in it counts, and `AC20` doesn't count as `AC2`.
- A commit and its revert leave the code as it was. The walkthrough stays current.
- A walkthrough row says the walkthrough wasn't run. It has no commit, so the stale check skips it.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST number the agreed criteria `AC1`, `AC2`, and so on, as the `- [ ]` and `- [x]` items under the first heading of any level in `agreed-scope.md` whose text contains "Acceptance criteria", case ignored, in the order they appear.
- **FR-001a** (amended 2026-12-19, maintainer's acceptance review): A heading titled "Acceptance criteria" that has items MUST be read in place of one that only mentions the words.
- **FR-003a** (amended 2026-12-19): A criterion any `escalated` obligation names MUST be reported as waiting on the maintainer, even when another obligation covers it. Only `planned`, `reused`, `exemption claimed`, and `accepted risk` cover, and `planned` or `reused` MUST list a case. Any other disposition is a problem the agent fixes.
- **FR-013a** (amended 2026-12-19): A walkthrough case no `Case evidence` row says `ran at` MUST be reported until it runs or the obligations it shows are `accepted risk` or `withdrawn`. A row naming `Decides:` is a problem for a person, and any other is the agent's to fix.
- **FR-002**: wfctl MUST count an obligation as naming a criterion when its `Source` cell holds that criterion's `AC<n>` token as a whole word. A cell can name several sources.
- **FR-003**: wfctl MUST read each criterion as covered when an obligation names it with a disposition other than `withdrawn` or `escalated`, as waiting on the maintainer when only `escalated` obligations name it, and as uncovered otherwise.
- **FR-004**: `wfctl scope check` MUST print the coverage after its scope lines, in the strings `design.md` gives for each state, and MUST keep the exit code it gives today for the scope.
- **FR-005**: When the test plan's `Inputs` row for `agreed-scope.md` doesn't match the current file, wfctl MUST report that the plan was written against an earlier agreed scope, count nothing, and name `/test-planning`. A plan whose issue row is the older `issue #<n>` form is compared by that row's id, which matches the saved scope until an amendment changes it (maintainer, 2026-12-19).
- **FR-006**: wfctl MUST report an obligation that names a criterion number the agreed scope doesn't have, naming both.
- **FR-007**: With no test plan, `wfctl scope check` MUST print an information line, and pre-open MUST report a problem the agent fixes, naming `/test-planning`.
- **FR-008**: With no acceptance criteria heading in the agreed scope, wfctl MUST say there is nothing to cover. With no agreed scope saved, coverage MUST print nothing of its own.
- **FR-009**: wfctl MUST treat an `Obligations` row with fewer cells than the header, or a plan with no `Obligations` heading, as no obligation, without raising an error.
- **FR-010**: `wfctl pre-open` MUST run `acceptance-coverage` as a check. An uncovered criterion, an unknown criterion number, an earlier-scope plan, and a missing plan are problems the agent fixes. A criterion waiting on the maintainer is a problem for a person.
- **FR-011**: `wfctl pre-open` MUST run `stale-walkthrough` as a check. A `Case evidence` row naming `ran at <commit>` is stale when any file outside `tests/`, `docs/`, and `changes/` differs between that commit and HEAD. The problem names the case and the commit, counts the later commits that change those files, and lists up to two of them with `…and <n> more` for the rest.
- **FR-012**: A `ran at` commit that isn't an ancestor of HEAD, or that git can't resolve, MUST be reported stale as not in the branch's history. The check compares committed code only, since pre-open records a dirty tree separately.
- **FR-013**: The stale check MUST skip rows that name only `passes at` or `read at`, and rows with no `ran at` commit.
- **FR-014**: The `test-planning` skill MUST write `AC<n>` in an obligation's `Source` for each agreed criterion it delivers. Plan review MUST record a `✗ acceptance-coverage` line as a BLOCKER finding, and analyze as a CRITICAL one. The plan contract MUST describe both checks and no longer say wfctl's code doesn't parse the plan.
- **FR-015**: The PR body MUST give, for #1212 / PR #1276 and #1181 / PR #1257, the earliest observable gap and the workflow step that could have caught it, and mark unknowns where an artifact was unavailable.

### Key Entities

- **Agreed criterion**: one acceptance criterion in the saved agreed scope, known by its position number `AC<n>`.
- **Obligation**: one row of the test plan's `Obligations` table, with a `Source` that can name criteria and a `Disposition` that decides whether it covers them.
- **Walkthrough row**: one row of the test plan's `Case evidence` table naming the commit a walkthrough ran at.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A plan that leaves one of six agreed criteria uncovered is reported at plan review, before any implementation commit, with no prompt from the maintainer.
- **SC-002**: A walkthrough recorded before a later code commit, as in #1276, is reported at pre-open, before the PR opens, with no prompt from the maintainer.
- **SC-003**: A fully covered delivery with current walkthroughs gets one coverage line from the scope check, and pre-open reports no problems for either check.
- **SC-004**: All three demonstration cases run in one walkthrough on an installed tree, with the commit it ran at recorded in the test plan.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with new tests in `tests/test_coverage.py`, `tests/test_walkthrough.py`, and `tests/test_pre_open.py`, and the reused tests in `tests/test_scope.py`.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl install-skills --agent claude`, then the walkthroughs the test plan names as C19 - C21.
- `uv run wfctl doctor`, and the release note check.

## Assumptions

- Pre-specify design context loaded from `design.md` in this spec folder.
- Issues in this repository list acceptance criteria as checkboxes under an "Acceptance criteria" heading.
- The whole-delivery assessment, including the difference between readiness to merge and readiness to close, belongs to #1147. The maintainer amended #1278 on 2026-12-18 to drop it from this issue.
- PFMS #1491 / PR #1500 can't be read from this session, so it isn't part of the investigation.
