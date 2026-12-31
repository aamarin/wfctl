# Feature Specification: Reviews run at least the panel and rubric main asks for

**Feature Branch**: `1488-review-panel-minimum`
**Created**: 2026-12-30
**Status**: Draft
**Input**: User description: "Proceed with the specification and implementation plan" for issue #1488, with `design.md` in this folder

A **rubric** is the skill a review group's reviewers follow, such as `code-review`. A **required** reviewer is one whose model the trunk or an approved override asks for, in a group the trunk lists. An **optional** reviewer is one only the branch asks for. The **trunk** is the branch PRs merge into, such as `main`.

## Clarifications

### Session 2026-12-30

- Q: Does the saved copy show that reviewers followed the rubric? → A: No. The saved rubric and its hash establish the intended review instructions, and don't independently prove that reviewers followed them. Decided by the maintainer in chat.
- Q: What happens when the worktree has no copy of the rubric at all? → A: It counts as different, so the warning prints and the review runs on the trusted copy. Approved by the maintainer.
- Q: Does a missing required reviewer matter when there's nothing left to review, or when the group is at its round limit? → A: No. wfctl prints today's message in both cases, since no run would start anyway. Approved by the maintainer.
- Q: What runs when the branch's `wfctl.json` doesn't list a group that `main` lists? → A: `main`'s panel. If the branch removed the group, wfctl warns and the run record keeps it. If the branch never listed it, such as when `main` added it later, nothing prints. Today either branch gets wfctl's default of three Claude reviewers, whatever `main` asks for. Decided by the maintainer.
- Q: How does wfctl tell a removed group from one the branch never listed? → A: It reads `wfctl.json` at the commit where the branch left `main`. If that file lists the group and the branch's doesn't, the branch removed it. Decided by the agent, since it reuses two readers wfctl already has.

### Session 2026-12-31

- Q: Can a wfctl installed inside the checkout under review, such as in its `.venv`, supply the trusted rubric? → A: Yes, if it's a normal install and its files match the metadata saved at install. This replaces the answer from 2026-12-30, which was no. Decided by the maintainer in chat.
- Q: What if wfctl was built from the branch under review? → A: It can't supply the rubric. Its files match their hashes, so wfctl also reads where the package was installed from. Asked by the maintainer. `research.md` R14 gives what we checked.
- Q: What if the branch chooses an older wfctl? → A: wfctl accepts it. The files are the ones that release shipped, so this isn't a changed install. The PR diff shows the new version, and the run record holds it. The maintainer asked for this risk to be documented.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A branch can't shrink its own review (Priority: P1)

The maintainer sets the reviewers on `main`. Every branch's review runs at least those, whatever the branch's own settings say, and a warning shows when a branch asked for less.

**Why this priority**: An agent can lower the count today with no warning, and CI still passes.

**Independent Test**: Lower the count on a branch, start a review, and count the reviewers.

**Acceptance Scenarios**:

1. **Given** `main` asks for two Claude reviewers, **When** the branch asks for one, committed or not, **Then** two run and a warning names the group and both counts.
2. **Given** the same `main`, **When** the branch swaps Claude for another model, **Then** both Claude reviewers still run.
3. **Given** the same `main`, **When** the branch asks for three Claude reviewers or adds a group, **Then** the extra reviewers and the new group run.
4. **Given** an override the maintainer approved for one reviewer, **When** a review starts, **Then** one reviewer runs, with the override's warning.
5. **Given** a group `main` lists, **When** the branch removes it from `wfctl.json`, committed or not, **Then** `main`'s panel runs, and a warning says the branch removed the group.

---

### User Story 2 - A branch can't change the instructions for its own review (Priority: P1)

Reviewers are given a copy of the rubric that the branch can't edit. A branch can still propose a rubric change, which applies once it merges.

**Why this priority**: An agent that can't lower the count can still weaken the rubric, with the same effect.

**Independent Test**: Edit the rubric in the worktree, start a review, and read the copy the reviewers are given.

**Acceptance Scenarios**:

1. **Given** a rubric edited in the worktree, committed or not, **When** a review starts, **Then** the reviewers are given the trusted text, and a warning names the skill that differs.
2. **Given** an edit to a skill the rubric points to, **When** a review starts, **Then** the result is the same.
3. **Given** a branch that names another rubric, **When** a review starts, **Then** `main`'s rubric is used, with a warning.
4. **Given** a rubric that matches its trusted copy, **When** a review starts, **Then** no new warning prints.

---

### User Story 3 - A missing reviewer never counts (Priority: P2)

If a required reviewer can't run, the review doesn't start. The user picks what to do.

**Why this priority**: Today the review runs smaller and still counts. It needs a repository that lists a model other than Claude.

**Independent Test**: Ask for a model whose program isn't installed, on `main` and then only on the branch.

**Acceptance Scenarios**:

1. **Given** `main` asks for Codex and `codex` isn't installed, **When** a review starts, **Then** wfctl refuses, uses no round, and names three choices: install it, approve an override, or sign off.
2. **Given** an approved override that drops Codex, **When** the review starts, **Then** it runs and can complete.
3. **Given** only the branch asks for Codex, **When** the review starts, **Then** it runs without Codex, with today's warning.

---

### User Story 4 - Existing repositories keep working (Priority: P2)

A repository that uses wfctl with its default settings sees no change in how its reviews run, wherever wfctl is installed. The exceptions are an installed copy that was changed, one with no install metadata, and one that comes from the branch under review.

**Why this priority**: The rule reaches every repository on the next wfctl upgrade.

**Independent Test**: Start a review in a repository that has no `review` settings, ignores `.agents/`, and doesn't use `main` as its default branch.

**Acceptance Scenarios**:

1. **Given** such a repository with up-to-date skills, **When** a review starts, **Then** three Claude reviewers run in each built-in group, on the installed wfctl's rubric, with no new warning.
2. **Given** the same repository with skills from an older wfctl, **When** a review starts, **Then** it runs on the installed wfctl's rubric, and a warning names each skill that differs.
3. **Given** a branch override approved before the upgrade, **When** a review starts, **Then** the override still applies.
4. **Given** the same repository with wfctl installed in the checkout's `.venv` by uv or pip, **When** a review starts, **Then** it runs as in scenario 1, with no network access needed.
5. **Given** the same repository, **When** a rubric file of the installed wfctl was changed, its metadata is missing or damaged, or that wfctl was built from the branch, **Then** `review start` refuses, says which, and gives the commands that repair it. Once the user runs them, the review starts.

---

### Edge Cases

1. `main`'s settings can't be read, aren't valid, or can't be told apart from the branch's: wfctl refuses and says how to fix it.
2. `main` has no `wfctl.json`: the minimum is wfctl's default of three Claude reviewers in each built-in group.
3. `main`'s reviewers and the branch's added ones pass 20 in one group: wfctl refuses and names the group.
4. The branch deletes the rubric: the reviewers are given the trusted copy, and the warning says the worktree has none.
5. `main` names a rubric that it doesn't track and wfctl doesn't ship: wfctl refuses and says to commit the skill to `main`.
6. `main` names a plugin's rubric: the review runs with a warning, and the run record marks the rubric as unverified.
7. Only the branch lists the group: its reviewers read the worktree's rubric, and the run record says so.
8. The first group's program is missing: the message names a sign-off of that group alone.
9. An older wfctl started the run: it still completes without its missing reviewers.
10. The installed wfctl can't supply a skill the rubric needs: if the trunk tracks the skill, the review starts on the trunk's copy. If not, wfctl refuses and says how to reinstall it.
11. A required reviewer can't run, and the group is up to date or at its round limit: wfctl prints today's message for that case.
12. The branch's `wfctl.json` doesn't list a group that `main` lists, or the branch has no such file: the group runs `main`'s panel and rubric. A warning prints only if the branch removed it (FR-020).

## Requirements _(mandatory)_

### Functional Requirements

Reviewers:

- **FR-001** (AC1, AC2): For each group the trunk lists, a review MUST run at least the trunk's count for each model, whether the branch's change is committed or not.
- **FR-002** (AC3): A branch MUST be able to add reviewers and groups.
- **FR-003** (AC4): An approved override MUST apply after the minimum, and MUST be able to go below it.
- **FR-004** (AC5, AC6): If a required reviewer can't run, `wfctl review start` MUST refuse, write no run, use no round, and name the user's three choices. An approved override that drops that model MUST let the review start and complete.
- **FR-005** (AC7): If an optional reviewer can't run, the review MUST start without it, with today's warning.
- **FR-006**: A group with more than 20 reviewers after the branch's additions MUST be refused by name.
- **FR-007**: `wfctl review start`, `wfctl review groups`, `wfctl relay`, and `wfctl config review` MUST use the same panel. `wfctl config review --show-origin` MUST name the trunk when a count comes from it.

- **FR-020** (AC15): If the branch doesn't list a group the trunk lists, the group MUST run with the trunk's settings. If the group was listed at the commit where the branch left the trunk, `wfctl review start` MUST warn that the branch removed it, and the run record MUST keep the warning. If wfctl can't read which groups that commit listed, the warning MUST say it can't tell. Otherwise it MUST print nothing new.

Rubrics:

- **FR-008** (AC8): A group the trunk lists MUST use the rubric the trunk names.
- **FR-009** (AC9, AC11): For those groups, each run MUST save a trusted copy of the rubric and the skills it points to, and MUST print its path. Nothing in the worktree may change that copy's text. A branch that changes a rubric on purpose MUST still be reviewable.
- **FR-010** (AC12): The trusted copy MUST come from the trunk when it tracks the skill, and otherwise from the installed wfctl. If neither has the rubric, or a skill that its links lead to, `wfctl review start` MUST refuse. This covers a skill reached through another linked skill too, and a linked file that only the worktree has.
- **FR-011** (AC9, AC10): If the worktree's copy of the rubric, or of a skill it links to directly, differs from the trusted one or is missing, `wfctl review start` MUST warn and name it. If they match, it MUST print no new warning. A file only the worktree has isn't a difference, since the reviewers aren't given it.
- **FR-012** (AC13): A plugin's rubric MUST run with a warning and be recorded as unverified, in every group.
- **FR-013** (AC12): A group only the branch lists MUST use the branch's rubric, and the run record MUST say so, unless the rubric comes from a plugin (FR-012).

Refusals and records:

- **FR-014** (AC14): If the trunk's review settings can't be read, aren't valid, or can't be trusted, `wfctl review start` MUST refuse and say how to fix it. It MUST NOT use the branch's settings in their place. The settings can be trusted only if wfctl reads them from a branch on `origin`, and origin's default branch isn't the branch under review.
- **FR-015** (AC15): Each replaced setting MUST print a warning that names the group and what was replaced, and the run record MUST keep it.
- **FR-016** (AC16): The run record MUST hold the rubric's source, the copy's path and hash, and whether the worktree's version matched, or that the rubric is unverified.
- **FR-017**: The output, the run record, and the documentation MUST present the saved copy and its hash as the instructions a run was given. They MUST NOT present them as proof that a reviewer followed those instructions.
- **FR-018**: Reviewer commands MUST still come only from the trunk.
- **FR-019**: The panel skill MUST give each reviewer the path `wfctl review start` printed, including a reviewer it asks a second time. If `wfctl review start` refuses during an unattended run, the skill MUST have the agent ask the user and hold the run.
- **FR-021**: `docs/reference.md` and the release note MUST say when an installed wfctl can't supply the rubrics, and MUST give the commands that repair it. `docs/reference.md` MUST also say that a branch can choose an older wfctl, that this isn't a changed install, and where the maintainer sees it.
- **FR-022** (AC12): An installed wfctl MUST be able to supply the copy wherever it's installed, without network access, if its install metadata backs it up. It MUST NOT supply a skill if the metadata is missing, was changed, or can't be read, if it's an editable install inside the checkout under review, if its metadata names the checkout, a folder or file inside it, or a commit of this repository that isn't on the trunk, as its source, or if one of the skill's files differs from the one that was installed. If no other trusted copy exists, the message MUST say which of these applies and how to fix it.

## What the saved copy proves

The saved copy and its hash show which instructions a review was meant to follow. They don't show that a reviewer opened the file or followed it. An agent can still send a reviewer to another file (T13 in `review-panel-from-trunk`), and #658 covers forged reports. The reports stay on the machine for the maintainer to read.

This change adds no check of what a reviewer did.

## Scope boundaries

| Not covered here | Where it belongs |
| --- | --- |
| Trust in the local copy of the trunk | #715 |
| Forged reports and review records | #658 |
| An agent that changes an installed file and its saved hash, or sets out to deceive the review in another way | #658, through privilege separation |
| `AGENTS.md`, `CLAUDE.md`, and other project instructions | #1491 |
| How a person approves an override | #1418 |
| The worktree guard's rules | #1128 |
| Checking a plugin's text | No issue. The maintainer decided on 2026-12-30 not to include it |
| The rubrics of the plan review, and of the testing review before code | #1491 |

**#1489 and the plan and testing reviews.** #1489 covered only the rubrics that review groups use. FR-009 to FR-013 and FR-016 deliver all four of its criteria, and it's closed as superseded. It never covered the plan review or the testing review before code, which read their rubrics from the worktree without `wfctl review start`. #1491 researches that gap, and evaluates whether the trusted copy built here can be reused for it. Neither issue waits for the other. A repository that runs `testing-review` as a review group after the code is covered here.

## Key Entities

- **Minimum panel**: The trunk's reviewers for each model in each group it lists.
- **Trusted copy**: The skills folder saved with a run, which the branch can't edit through its own files.
- **Run record**: What one review run expected. It gains the rubric's details and the settings that were replaced.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: For every way listed in T1 to T4 of `review-panel-from-trunk`, the review runs at least the reviewers `main` asks for and uses the rubric it names.
- **SC-002**: For every edit listed in T5 to T8 and T18 to T20, the copy the reviewers are given holds the trusted text, or the review doesn't start.
- **SC-003**: No review completes with a required reviewer missing unless the maintainer approved an override or the run started under an older wfctl.
- **SC-004**: A repository with default settings, up-to-date skills, and a wfctl that uv or pip installed from a release sees the same reviewers and no new warning, wherever wfctl is installed.
- **SC-005**: Saving the trusted copy adds under half a second to starting a review.

## Validation Strategy _(mandatory)_

1. `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, and `uv run mypy`.
2. The cases in `test-plan.md`, each new behavior seen failing before its code.
3. The import check, so new code stays inside its context.
4. The walkthroughs in `quickstart.md`, run from this branch's code.
5. `uv run wfctl doctor`, and a release note in `changes/1488.change.md`.

## Assumptions

1. Pre-specify design context loaded from `design.md` in this folder.
2. A repository gets the rubric protection only once its installed panel skill is updated, since that skill tells reviewers which path to read. `/start-session` updates it, and `wfctl doctor` reports an old one. The reviewer counts are protected as soon as wfctl is upgraded.
3. The warning in FR-011 covers the rubric and the skills it links to directly. A change to a skill further away prints no warning, and the reviewers still get its trusted text.
4. A reviewer follows a relative link from the file that holds it. No automated test shows what a real reviewer opens. A live scenario would, and it needs the maintainer's approval first.
