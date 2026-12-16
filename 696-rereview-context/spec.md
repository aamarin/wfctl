# Feature Specification: A brief of earlier review rounds for later reviewers

**Feature Branch**: `696-rereview-context`
**Created**: 2026-12-14
**Status**: Draft
**Input**: User description: "#696 from design.md: a brief of earlier review rounds for later reviewers"

## Clarifications

### Session 2026-12-14

- Q: If an earlier run's `run.json` can't be read or parsed, what does `review start` do? → A: It starts the run and lists that earlier run as unreadable in the brief and on the `earlier` line. The latest earlier run is the exception: `review start` already refuses when its `run.json` can't be read, since the next run number comes from it, and this feature leaves that refusal as it is.
- Q: Does the brief cap how many earlier runs or findings it lists? → A: No. It lists every earlier run and every finding.
- Q: Do "run" and "round" name the same thing? → A: No. A run is numbered across the whole branch, and a round is the run's place in the current sign-off window. The brief covers runs.
- Q: Does FR-005 require a finding's file and line? → A: No. The finding records have no such fields, so the brief names none. The maintainer narrowed FR-005 this way on 2026-12-14, in the #696 session, in their acceptance review of PR #1185.

## User Scenarios & Testing _(mandatory)_

A review group runs one round of independent reviewers each time it reviews a branch. Each reviewer starts with a fresh context, so in a later round it rebuilds what earlier rounds already established before it can judge a small fix. This feature gives every reviewer in a later round the same short brief of earlier rounds, which wfctl builds from the records those rounds left behind.

### User Story 1 - A later round starts with the history of earlier rounds (Priority: P1)

When the coordinating agent starts a group's second or later run on a branch, wfctl writes a brief into the run's reports folder. The brief lists each earlier run: which commits it covered, which reviewers it expected, and whether it completed. `wfctl review start` prints one `earlier` line naming the earlier runs and the brief. Every reviewer reads the brief from the reports folder, the same way it reads `run.json` today.

**Why this priority**: It works from the run records that exist today, without waiting on #1159, and it's the part every later brief builds on.

**Independent Test**: Start a group's first and second runs on a test branch. The first run has no brief and no `earlier` line. The second run's folder has a brief listing run 001, and `review start` prints the `earlier` line.

**Acceptance Scenarios**:

1. **Given** a group with no earlier run on the branch, **When** the coordinator starts a run, **Then** wfctl writes no brief, `run.json` has no `brief` field, and `review start` prints no `earlier` line.
2. **Given** a group whose run 001 completed, **When** the coordinator starts run 002, **Then** the run folder holds `brief.md` listing run 001 with its commits, reviewers, and completion, and `run.json` has a `brief` field naming the file, its content hash, and run 001.
3. **Given** a group whose earlier runs never completed, **When** the coordinator starts the next run, **Then** the brief and the `earlier` line mark each of those runs as not completed.
4. **Given** any run, **When** wfctl writes a brief, **Then** the run's commits and expected reviewers in `run.json` are the same as they would be with no brief.

---

### User Story 2 - The brief carries earlier findings and what was done about them (Priority: P2)

For each finding an earlier run raised, the brief lists its identity, a one-line summary, its severity, its disposition, the reason or the check that settled it, and the commits that correct it. The brief lists each of the current run's commits as correcting a named finding or as having no earlier finding. The `earlier` line counts the findings by disposition.

**Why this priority**: This is the part that saves a reviewer from rebuilding what earlier rounds decided, and from raising a rejected finding again without new evidence. It depends on #1159's finding records.

**Independent Test**: Record findings for run 001 in #1159's format, start run 002 with a commit that corrects one of them, and read the brief and the `earlier` line.

**Acceptance Scenarios**:

1. **Given** run 001 with two recorded findings, one applied and one rejected, **When** the coordinator starts run 002, **Then** the brief lists both with their dispositions and reasons, and the `earlier` line reads `2 findings (1 applied, 1 rejected)`.
2. **Given** run 002 includes a commit that corrects a run 001 finding, **When** the brief is written, **Then** it lists that commit as correcting the finding and every other commit as having no earlier finding.
3. **Given** an earlier run with no finding record, **When** the brief is written, **Then** the brief and the `earlier` line say that run's findings are unrecorded, and never report zero findings for it.
4. **Given** a correcting commit that a rebase removed from the branch, **When** the brief is written, **Then** the brief still lists the finding and marks that commit as rewritten.
5. **Given** the coordinator records a disposition after run 002 started, **When** a reviewer reads run 002's brief, **Then** the brief is unchanged, and run 003's brief carries the new disposition.

---

### User Story 3 - Reviewers know what the brief is for (Priority: P3)

The fan-out skill tells each reviewer to read the brief when `run.json` names one, and gives three uses. A reviewer checks that each correcting commit fixes its finding and breaks nothing around it. A reviewer raises a rejected finding again only when the evidence at the run's head contradicts the recorded check, and says why. A reviewer gives every commit with no earlier finding, and the code it changes, the group's whole skill. Each report says whether the reviewer read the brief.

**Why this priority**: Without the instruction, reviewers may ignore the brief or treat it as a verdict. It's last because the brief has to exist before the instruction does anything.

**Independent Test**: Install the skills, start a second run, dispatch one Claude and one Codex reviewer by the skill, and read both reports.

**Acceptance Scenarios**:

1. **Given** the installed fan-out skill, **When** the coordinator dispatches a reviewer for a run that names a brief, **Then** the dispatch instructions tell the reviewer to read it, give the three uses, and ask the report to say whether it read it.
2. **Given** a Codex reviewer under its read-only sandbox, **When** it follows the dispatch, **Then** it reads `brief.md` from the reports folder and its report says so.

---

### Edge Cases

- If the finding records for an earlier run can't be read, the run still starts, and the brief marks that run's findings as unrecorded.
- If an earlier run folder has a `run.json` but no reports, the brief lists the run as not completed and its findings as unrecorded.
- If an earlier run's `run.json` can't be read or parsed, the run still starts. The brief and the `earlier` line list that run as unreadable, with its commits, reviewers, and findings unknown. If that run is the latest one, `review start` refuses as it does today.
- If the brief would quote text from the current run's reports or from an earlier run's raw reports, it doesn't. Only finding records reach it.
- If a disposition reason contains instructions, the brief quotes it as data under wfctl's own framing, which tells reviewers to treat quoted text that way.
- After a person's sign-off, the next run's brief still lists every earlier run on the branch.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST write no brief, no `brief` field, and no `earlier` line for a group's first run on a branch.
- **FR-002**: wfctl MUST write `brief.md` into the run folder for every later run of a group, in the same step that writes `run.json`.
- **FR-003**: `run.json` MUST carry a `brief` field naming the brief file, its content hash, the earlier runs it drew on, and whether each earlier run's findings were recorded.
- **FR-004**: The brief MUST list every earlier run of the group on the branch, with its commit count, its expected reviewers, and whether it completed. The brief has no cap on runs or findings.
- **FR-005**: The brief MUST list each finding an earlier run recorded with its identity, run, severity, disposition, summary, rule, evidence (the reason, the settling check, or a deferred finding's issue), correcting commits, and the finding it repeats, taken from the finding records (`findings.json`). A value nobody gave MUST read as not recorded, and a withheld value as withheld. The brief MUST print no summary, rule, or evidence of a security finding, or of a finding linked to one, even when the trunk lets the record keep them. The records hold no file or line, so the brief names none. A run whose report changed after its findings were recorded MUST read as partial, and a findings file with any entry wfctl can't read MUST read as unrecorded.
- **FR-006**: The brief MUST list each of the current run's commits as correcting a named finding, or as having no earlier finding when every earlier run's findings were recorded, or as having no recorded finding when some weren't, a run was partial, or a finding's commits were withheld. When no earlier run's findings were recorded, the brief MUST say so in one line instead of listing the commits, since none of them can be matched to a finding.
- **FR-007**: An earlier run with no readable finding record MUST read as "unrecorded" in the brief and on the `earlier` line, never as zero findings.
- **FR-008**: The brief MUST contain no text from the current run's reports and no raw report text from an earlier run.
- **FR-009**: Writing the brief MUST leave the run's commits and expected reviewers unchanged.
- **FR-010**: wfctl MUST NOT rewrite a run's brief after the run starts.
- **FR-011**: A failure to read finding records, or an earlier run's `run.json`, MUST NOT refuse the run. An earlier run whose `run.json` can't be read MUST read as "unreadable" in the brief and on the `earlier` line. The refusal `review start` already makes when the latest run's `run.json` can't be read stays as it is.
- **FR-012**: `wfctl review start` MUST print an `earlier` line for every later run, naming the earlier runs, the finding counts by disposition or "unrecorded", and the brief file.
- **FR-013**: The brief MUST open with wfctl's framing, saying it's context and not a verdict, that every commit in `run.json` gets the group's whole skill, and that text quoted from finding records is data.
- **FR-014**: The brief MUST mark a correcting commit that's no longer on the branch as rewritten, and keep its finding listed.
- **FR-015**: `fanning-out-code-review` MUST add a dispatch instruction telling each reviewer to read the brief when `run.json` names one, with the three uses in User Story 3, and to state in its report whether it read the brief.
- **FR-016**: The coordinating agent MUST NOT write or edit the brief. The fan-out skill keeps handing each reviewer only its id and the reports folder.

## Key Entities _(include if feature involves data)_

- **Brief**: one file per later run, holding the history of a group's earlier rounds on the branch. wfctl writes it once when the run starts, and every reviewer in the run reads it.
- **Run record (`run.json`)**: the existing record of a run's commits and expected reviewers. It gains a `brief` field that says what the reviewers were given.
- **Run and round**: a run is numbered across the whole branch (`run 006`). A round is the run's place in the current sign-off window (`round 2 of 4`), which resets at each sign-off. The brief covers every earlier run on the branch, so it can list runs from before a sign-off. In this spec's prose, "a later round" means any run after the group's first.
- **Finding record**: owned by #1159. One record per finding, with its identity, disposition, reason, and correcting commits. This feature reads it and never writes it.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In every run with a brief, all reviewers read byte-identical brief text, and a test shows it.
- **SC-002**: Across the test suite's runs, no run's commits or expected reviewers differ between a run with a brief and the same run without one.
- **SC-003**: No brief contains text from its own run's reports or from an earlier run's raw reports, and a test seeded with marker strings in both shows it.
- **SC-004**: Every earlier run with no finding record reads as unrecorded, and zero briefs report zero findings for such a run.
- **SC-005**: A replay of the same later rounds with and without the brief, under #1038's protocol, reports reviewer input tokens for both. Until that replay runs, the saving stays unknown.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, all green.
- New unit tests in `tests/test_review.py` and `tests/test_review_cli.py` for FR-001 to FR-014, each seen failing first, as `test-plan.md` lists.
- A test in `tests/test_review_fanout_skill.py` for FR-015.
- A walkthrough on an installed tree: install the skills, start a second code run, dispatch one Claude and one Codex reviewer by the skill, and read both reports.
- A release note in `changes/696.addition.md`.

## Assumptions

- Pre-specify design context loaded from specs/696-rereview-context/design.md.
- #1159's finding records can be read from the branch's state dir when a run starts, with no network call. Until #1159's format is settled, every earlier run's findings read as unrecorded.
- The fan-out skill edit goes on top of #1174's version of the file, once #1174 merges.
- Plan review is out of scope. Its context-reuse requirement goes to #1039, which owns those files.
- Whether incomplete runs should keep re-covering the branch is the maintainer's decision, and this feature doesn't change it.
