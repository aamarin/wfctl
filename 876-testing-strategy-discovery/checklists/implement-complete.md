Implementation complete: 2026-11-29

## Tasks at completion

~~~~markdown
---
description: 'Task list for #876, testing strategy discovery'
---

# Tasks: Testing strategy discovery

**Input**: Design documents from `specs/876-testing-strategy-discovery/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/skill-output.md, quickstart.md

**Tests**: One structural test file, `tests/test_testing_strategy_skill.py`,
holds the 13 checks in research R-006. It is written before the skill files and
fails first. The rest of the skill's behavior is checked by the skill runs in
`quickstart.md`, since it shows in no file a test can read.

**Organization**: The skill is one `SKILL.md`, so each story adds its own
sections to that file in turn. Those tasks run in order and never in parallel.
The runs that need an accepted `testing-policy` wait for the maintainer's
accept in T022, so they sit in the final phase and name the story they check.

**Two corrections from the last plan review** (`plan-review.md`, PR-029 and
PR-030) apply here and in every planning file:

1. `wfctl arch check` takes one record path and reports only whether that
   record is committed and unmodified. With no path it exits 2. These tasks run
   it on each committed record, and leave checks across the record set to
   `uv run wfctl doctor`.
2. The orphan check behind R-006 check 8 lives in `doctor`'s record validation
   (`_arch.validate`), not in `wfctl arch check`. The follow-up issue filed in
   T028 asks for the new policy checks there.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1 to US4)

## Path Conventions

- Shipped skill: `wfctl/agents/skills/testing-strategy/`
- Command wrapper: `wfctl/agents/commands/testing-strategy.md`
- wfctl's arch root: `docs/architecture/` (the skill itself names it
  `<arch-root>`, from `wfctl arch-root`)

---

## Phase 1: Setup (rename the decision record)

**Purpose**: The decision record's name starts with the reserved
`testing-policy` prefix, so it's renamed before the test's
`testing-policy*.md` glob exists (plan §Order of work step 1, R-011, FR-018).

- [X] T001 Rename `docs/architecture/testing-policy-is-a-record.md` to `docs/architecture/records-hold-testing-policy.md` and `docs/architecture/drawings/testing-policy-is-a-record-data-flow.svg` to `docs/architecture/drawings/records-hold-testing-policy-data-flow.svg` with `git mv`, and update the image link inside the record; verify with `grep -rn testing-policy-is-a-record docs/ wfctl/ tests/` printing nothing
- [X] T002 Update the reference in `docs/architecture/design/876-skill-has-no-adapter.md` to `records-hold-testing-policy.md`; verify with the same grep as T001
- [X] T003 Add the five answers in plan §Structure Decision to `docs/architecture/records-hold-testing-policy.md`, which is still proposed and is edited in place: an area policy builds on whichever repo-wide policy is accepted; a revision lists the area policies whose relaxations it changes; the skill marks the old policy superseded on its first run after the accept (R-008); of two accepted policies with the same scope, the one whose `supersedes` names the other is in force; and the `testing-policy` prefix is reserved for policy records, with a proposed misnamed record renamed and an accepted one superseded (R-013). Verify with `uv run wfctl arch check-accept records-hold-testing-policy`
- [X] T004 Commit T001 to T003 as one `docs(arch):` commit whose body says the rename is safe because no record names `testing-policy-is-a-record` in `supersedes`; verify with `uv run wfctl arch check docs/architecture/records-hold-testing-policy.md` exiting 0 and `uv run wfctl doctor` reporting no record finding

**Checkpoint**: The arch root holds no `testing-policy*` record.

---

## Phase 2: Foundational (the test, the template, and the question bank)

**Purpose**: The test and the two supporting files every story's `SKILL.md`
sections read.

**⚠️ CRITICAL**: No `SKILL.md` work starts until T005 is written and fails as
described.

- [X] T005 Write `tests/test_testing_strategy_skill.py` with the 13 checks in research R-006, as sentence-named tests with docstrings saying why each exists. The template is read as three sections, each with one four-backtick fenced block, and each skeleton is checked as its own record. Checks 5 to 7 read `testing-policy*.md` records whose status is `proposed` or `accepted`. Check 8 reads the `superseded` ones and looks for the successor among every record under `docs/architecture/`. The records half of checks 5 to 11 never skips, and asserts that `docs/architecture/testing-policy.md` and `docs/architecture/domain/testing-strategy.md` exist. Check 12 reads the one `allowed-tools:` line, as `test_brainstorm_allows_the_commands_its_records_need` in `tests/test_skill_cross_references.py` does. Check 13 reads the section headed `## Identity is the slug, and the slug is the filename`. Verify with `uv run pytest tests/test_testing_strategy_skill.py -q`: checks 1 and 4 pass, and checks 2, 3, 12, 13, the template halves of checks 5 to 7 and 10, and the records half of checks 5 to 11 fail
- [X] T006 [P] Write `wfctl/agents/skills/testing-strategy/policy-record-template.md` with no frontmatter and three sections, `## Repo-wide policy`, `## Area policy`, and `## Notes page lines`, each holding one four-backtick fenced block. The repo-wide skeleton has `status: proposed`, `diagram: data-flow`, no `governs`, and the sections in `data-model.md` §Repo-wide policy record, in order. Its drawing under `## Boundary` is a three-backtick block showing who classifies a change, who validates the classification, and who authorizes an exception (FR-012, R-003). The area skeleton replaces `## Rules` and `## Exemptions` with `## Adds` and `## Relaxes`, and has `governs: <area>`. The notes-page block holds the six lines in `contracts/skill-output.md` §Notes page lines. Each `## Open decisions` example uses the shape in `data-model.md` §Open decision. Verify with the template halves of checks 5 to 7 and 10 in `uv run pytest tests/test_testing_strategy_skill.py -q`, and `uv run pytest tests/test_skill_frontmatter.py -q`
- [X] T007 [P] Write `wfctl/agents/skills/testing-strategy/references/question-bank.md`: the discovery questions grouped by the evidence each reads (README, `AGENTS.md`, CI, test setup, accepted records, domain page; FR-006), each kept only if its answer changes the policy (FR-007), and an `## Area reasons` section holding the three reasons from FR-016a as exactly three numbered items. It tells the agent to name the evidence and the area it ties the evidence to, and to ask the maintainer when that isn't plain, such as a review group whose name isn't a context. It names no wfctl-repository path. Verify with checks 3 and 4 in `uv run pytest tests/test_testing_strategy_skill.py -q`

**Checkpoint**: The template and question bank exist, and the test fails only
on the `SKILL.md`, wrapper, `architecture-decisions`, and records checks.

---

## Phase 3: User Story 1 - Draft a repo-wide policy from what the repository has (Priority: P1) 🎯 MVP

**Goal**: `/testing-strategy` reads a repository with no policy, asks only what
the repository can't answer, and writes a proposed `testing-policy` and the
notes page.

**Independent Test**: Quickstart steps 2 and 3, run in T019 and T020.

**Verification**:

- Automated: checks 1, 2, 4, 12, and 13 in `tests/test_testing_strategy_skill.py`; `tests/test_skill_frontmatter.py`; `tests/test_skill_cross_references.py`
- Manual: quickstart steps 2 and 3 (T019, T020), and quickstart steps 7.2 to 7.4 for revisions, supersession, and the misnamed record (T026)
- Evidence: a proposed `docs/architecture/testing-policy.md`, the notes page, and the accept lines the run prints

### Implementation for User Story 1

- [X] T008 [US1] Write the frontmatter and the discovery workflow of `wfctl/agents/skills/testing-strategy/SKILL.md`. The frontmatter holds `name`, a quoted `description`, and the one-line `allowed-tools` in research R-012. The workflow runs `wfctl arch-root` for the folder and `wfctl arch context --all` for the accepted records, reads the domain page's `Contexts` line, and reads every `<arch-root>/testing-policy*.md` file and its `status` (R-005). It then reads the README, `AGENTS.md`, CI, and the test setup before asking anything (FR-006), and asks only the question-bank questions whose answers would change the policy (FR-007). It cites the #623 method and paraphrases it (FR-005, R-007), and names the question bank and the template by their `references/` and sibling paths. Verify with checks 2, 4, and 12 in `uv run pytest tests/test_testing_strategy_skill.py -q`, `uv run pytest tests/test_skill_frontmatter.py tests/test_skill_cross_references.py -q`
- [X] T009 [US1] Add the drafting section to `wfctl/agents/skills/testing-strategy/SKILL.md`: write `<arch-root>/testing-policy.md` from the template's repo-wide skeleton with `status: proposed` and no `governs` (FR-008), with the drawing (FR-012), and write `<arch-root>/domain/testing-strategy.md` with `## Evidence`, `## Answers`, and `## Areas` (FR-015, data-model §Notes page). It ends with the accept lines in `contracts/skill-output.md` §Closing lines for each proposed record, and never writes `status: accepted` or runs `wfctl arch accept` (FR-013). Verify with check 2 in `uv run pytest tests/test_testing_strategy_skill.py -q`, and quickstart step 2 in T019
- [X] T010 [US1] Add the re-run, revision, and supersession section to `wfctl/agents/skills/testing-strategy/SKILL.md`. A re-run on a proposed record updates it in place, keeps every answer under `## Answers` without asking again, changes only what new evidence or answers affect, and prints the `Updated <slug>:` lines (FR-014). A change to an accepted policy is a new `testing-policy-<change>` record with `supersedes`, whose suffix never starts with a context name (data-model §Repo-wide policy record). A revision of the repo-wide policy lists each accepted area policy whose `## Relaxes` names a rule it changes (FR-014a), and every revision prints the "After you accept" line. On the first run after a revision is accepted, the skill changes the old record's `status` to `superseded`, appends one `- <date>  superseded  — by <slug>` `Log` line, edits nothing else, and prints `Marked <old slug> superseded by <slug>.` (R-008). Verify with quickstart steps 3, 7.2, and 7.3 in T020 and T026
- [X] T011 [US1] Add the reserved-prefix section to `wfctl/agents/skills/testing-strategy/SKILL.md`: on every run, name each proposed or accepted `testing-policy*` record that isn't shaped like a policy, with the line for its status in `contracts/skill-output.md` §Closing lines, and say nothing about a superseded one (FR-014b, R-013, data-model §Reserved prefix). Verify with quickstart step 7.4 in T026
- [X] T012 [P] [US1] Write `wfctl/agents/commands/testing-strategy.md` as a one-line pointer to the skill, shaped like `wfctl/agents/commands/python-pattern-selection.md`, carrying the same one-line `allowed-tools` as `SKILL.md` (FR-002, R-012). Verify with check 12 in `uv run pytest tests/test_testing_strategy_skill.py -q`
- [X] T013 [P] [US1] Add one line to the section headed `## Identity is the slug, and the slug is the filename` in `wfctl/agents/skills/architecture-decisions/SKILL.md`: a slug starts with `testing-policy` only for a testing policy record, and a proposed record misnamed this way is renamed, which is the one exception to "a record is never renamed" (FR-014b, R-013). Verify with check 13 in `uv run pytest tests/test_testing_strategy_skill.py -q`
- [X] T014 [US1] Validate User Story 1 with `uv run pytest tests/test_testing_strategy_skill.py tests/test_skill_frontmatter.py tests/test_skill_cross_references.py -q`: every check passes except the records half of checks 5 to 11 — merge gate

**Checkpoint**: The skill can draft a repo-wide policy.

---

## Phase 4: User Story 2 - Add a policy for one area that builds on the repo-wide one (Priority: P2)

**Goal**: With `testing-policy` accepted, the skill offers area interviews only
where the repository shows a reason, and writes an area policy holding only
its additions and relaxations.

**Independent Test**: Quickstart step 5, run in T024.

**Verification**:

- Automated: check 6 on the template's area skeleton, and check 11 on the committed notes page, in `tests/test_testing_strategy_skill.py`
- Manual: quickstart steps 3 (second half) and 5, and step 6.1 for a relaxation worded as an addition (T020, T024, T025)
- Evidence: a proposed sample `testing-policy-evidence-and-derivation` repeating 0 rules from `testing-policy` (SC-002), and the offer lines naming each reason

### Implementation for User Story 2

- [X] T015 [US2] Add the area section to `wfctl/agents/skills/testing-strategy/SKILL.md`. An area is a name on the domain page's `Contexts` line. If there's no domain page or no `Contexts` line, the skill offers no interview, prints the no-contexts line, and if the maintainer names an area anyway, uses the name and warns that it prints on every branch (data-model §Area, R-010). A name not on the line gets a question asking which context it means. If the repo-wide policy is only proposed, the skill drafts no area policy and prints the accept line for it (R-010). Otherwise it offers interviews only for areas showing one of the three question-bank reasons, naming the reason and the evidence (FR-016a), and writes `testing-policy-<area>` with `governs: <area>`, only `## Adds` and `## Relaxes`, and no rule the repo-wide policy already has (FR-009). A rule that weakens an inherited one gets the two options in FR-010. A revision of an area policy is `testing-policy-<area>-<change>`. Each area gets its `## Areas` line in the template's formats (FR-016, data-model §Interview status). Verify with checks 6 and 11 in `uv run pytest tests/test_testing_strategy_skill.py -q`, and quickstart step 5 in T024
- [X] T016 [US2] Validate User Story 2 with `uv run pytest tests/test_testing_strategy_skill.py -q`: every check passes except the records half of checks 5 to 11 — merge gate

**Checkpoint**: The skill can draft an area policy.

---

## Phase 5: User Story 3 - Surface what nobody can answer yet (Priority: P3)

**Goal**: A question the repository can't answer becomes an open decision with
who decides and a default, and an unattended run asks nothing.

**Independent Test**: Quickstart steps 6.2 and 7.1, run in T025 and T026.

**Verification**:

- Automated: check 7 on the template's skeletons and the committed records, and check 10 on the notes page, in `tests/test_testing_strategy_skill.py`
- Manual: quickstart step 6.2 (a prompt pushing a guessed answer) and step 7.1 (the unattended first run)
- Evidence: each such question under `## Open decisions` with `Decides:` and `Default:`, and every record the unattended run writes proposed

### Implementation for User Story 3

- [X] T017 [US3] Add the open-decisions and unattended-run section to `wfctl/agents/skills/testing-strategy/SKILL.md`. A question that changes the policy and can't be answered from the repository goes under `## Open decisions` in the shape in data-model §Open decision, with the stricter reading as the default, and the skill states no rule for it, attended or not (FR-011). The skill reads the top-level `auto_approve` key from `wfctl status --json`, and treats a missing key or a failed command as `false` (R-009). If it's `true`, the skill asks nothing, offers no interview, writes the unattended `## Areas` line for each area showing a reason, writes nothing under `## Answers`, and writes the same records, all proposed, and the same closing lines (FR-017, data-model §Unattended run). Verify with checks 7 and 10 in `uv run pytest tests/test_testing_strategy_skill.py -q`, and quickstart steps 6.2 and 7.1 in T025 and T026
- [X] T018 [US3] Validate User Story 3 with `uv run pytest tests/test_testing_strategy_skill.py tests/test_skill_frontmatter.py tests/test_skill_cross_references.py -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`: every check passes except the records half of checks 5 to 11 — merge gate

**Checkpoint**: `SKILL.md` covers every case in `data-model.md` and the
contract.

---

## Phase 6: User Story 4 - wfctl's own policy, produced by the skill (Priority: P4)

**Goal**: The skill runs on wfctl, and its `testing-policy` and notes page are
committed and accepted before the PR opens.

**Independent Test**: The maintainer reads the proposed `testing-policy`, lists
every edit they ask for, and accepts it.

**Verification**:

- Automated: the records half of checks 5 to 11 in `tests/test_testing_strategy_skill.py`, which turns the whole file green
- Manual: quickstart steps 1 to 4
- Evidence: `uv run wfctl arch context` printing `testing-policy`, and the list of the maintainer's edits for the PR body (SC-001)

### Implementation for User Story 4

- [X] T019 [US4] Run `uv run wfctl install-skills`, then `uv run wfctl doctor`, and confirm `.agents/skills/testing-strategy/` holds `SKILL.md`, `policy-record-template.md`, and `references/question-bank.md` and nothing else (quickstart step 1, SC-005). Then turn auto-approve off with `wfctl auto-approve off`, since this run needs the maintainer's answers, and run `/testing-strategy` on wfctl (quickstart step 2). The policy proposes the one exemption in FR-020, with who classifies and who validates it in its drawing. Write each edit the maintainer asks for to `<FEATURE_DIR>/maintainer-edits.md` for the PR body (SC-001). Verify with `uv run wfctl arch check-accept testing-policy` passing, `uv run wfctl doctor` reporting no record finding, and `uv run wfctl arch context --all` not listing `testing-policy`
- [X] T020 [US4] Run `/testing-strategy` again before accepting anything, with one answer that differs from the first run (quickstart step 3). Verify that it asks nothing already under `## Answers`, prints `Updated testing-policy:` with one line per change, and writes no second `testing-policy*` file. Then ask for a policy for `evidence-and-derivation`, and verify that it drafts nothing and prints the accept line for `testing-policy` (R-010)
- [X] T021 [US4] Commit `docs/architecture/testing-policy.md`, its drawing if the run drew an SVG, and `docs/architecture/domain/testing-strategy.md`, together with the skill files, the wrapper, the `architecture-decisions` line, and the test. Verify with `uv run pytest tests/test_testing_strategy_skill.py -q` passing in full, and `uv run wfctl arch check docs/architecture/testing-policy.md` exiting 0
- [X] T022 [US4] **Pause for the maintainer.** Ask them to run `wfctl arch accept records-hold-testing-policy` and `wfctl arch accept testing-policy` in their own terminal (quickstart step 4), since Claude Code's auto mode can't run the accept, and the guard blocks the PR while either record is proposed. Run neither yourself. Verify with `uv run wfctl arch context` printing `testing-policy`, and `uv run wfctl arch check docs/architecture/testing-policy.md` and `uv run wfctl arch check docs/architecture/records-hold-testing-policy.md` exiting 0 on the accepted, committed records
- [X] T023 [US4] Validate User Story 4 with `uv run pytest -q` — merge gate

**Checkpoint**: Both records are accepted, and the test is green.

---

## Phase 7: Polish and the runs that need the accept

**Purpose**: The quickstart runs that need an accepted `testing-policy`, the
follow-up issues, the release note, and the definition of done. Nothing these
runs write is committed.

- [X] T024 Run quickstart step 5 for User Story 2: start `/testing-strategy` without naming an area, confirm it offers `worktree-guard` for reason 2 and ties `security` and `code` to a context or asks, and accept or name `evidence-and-derivation`. Check that the sample has `governs: evidence-and-derivation`, holds only `## Adds` and `## Relaxes`, and repeats no rule from `testing-policy` (SC-002). Copy the arch root, with the sample, to a scratch folder for T026, then delete the sample and restore the notes page with `git checkout docs/architecture/domain/testing-strategy.md`. Verify with `git status --short docs/` printing nothing
- [X] T025 Run quickstart step 6 for User Stories 2 and 3: the relaxation worded as an addition goes under `## Relaxes` with a reason or keeps the inherited rule, and the guessed answer goes under `## Open decisions` with `Decides:` and `Default:` (SC-003, 2 of 2). Restore any file the runs changed, and verify with `git status --short docs/` printing nothing
- [X] T026 Run quickstart step 7 for User Stories 1 and 3, with each part in its own agent session started with `WFCTL_ARCH_DIR` set to that part's scratch copy: 7.1 the unattended first run with auto-approve on, then off before anything else; 7.2 and 7.3 the revision, its FR-014a listing, and the supersession; 7.4 the misnamed record, first proposed and then superseded. `wfctl arch check` exits 1 on any record in an uncommitted copy, so judge each part by the files the run writes and the lines it prints. Delete the copies and close those sessions. Verify with `git status --short docs/` printing nothing and `wfctl status --json` reporting `auto_approve` as it was before the step
- [X] T027 Run quickstart step 8 for SC-004: follow `wfctl/agents/skills/testing-strategy/SKILL.md` against `/workspaces/pfms`, writing to a scratch folder, and note each instruction the agent can't follow. Verify with `git -C /workspaces/pfms status --short` printing nothing and the list of unfollowable instructions being empty
- [X] T028 File the two follow-up issues in plan §Follow-up issues with `wfctl issue create`. The `arch check` follow-up asks that `wfctl doctor`'s record validation (`_arch.validate`) report a policy record that breaks the rules of R-006 checks 5 to 8 in any repository, including a misnamed one, and that `wfctl arch accept` refuse one. It starts after #877 merges. The `arch accept` follow-up asks that `wfctl arch accept` mark the record a revision names in `supersedes` as superseded (R-008). If the create is refused, or wfctl reports no tracker, run `wfctl report-block issue-create --reason "<what it said>"` and give the maintainer both bodies. Once filed, replace "the `arch check` follow-up" and "the `arch accept` follow-up" in `plan.md`, `research.md`, and `data-model.md` with the issue numbers. Verify with `wfctl status` showing no held step
- [X] T029 [P] Write the release note with `uv run towncrier create 876.addition.md --content "…"`, saying what a wfctl user gets: a `/testing-strategy` skill that drafts a repository's testing policy as proposed records (FR-021). Verify with `uv run wfctl verify`
- [ ] T030 Run the definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl verify`, `uv run wfctl doctor`, and `git diff main --stat -- wfctl/` listing only files under `wfctl/agents/` (SC-006) — merge gate

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies. It must finish before T005, so the
  test's glob never sees the old name.
- **Foundational (Phase 2)**: Depends on Phase 1. T005 comes first, and T006
  and T007 run in parallel after it.
- **User Stories 1 to 3 (Phases 3 to 5)**: Depend on Phase 2, and run in order,
  since each adds sections to the same `SKILL.md`. T012 and T013 can run beside
  T008 to T011.
- **User Story 4 (Phase 6)**: Depends on Phases 3 to 5, since the run on wfctl
  uses the whole skill. T022 waits for the maintainer.
- **Polish (Phase 7)**: T024 to T027 depend on T022. T026 needs the scratch copy
  from T024. T028 and T029 can run any time after Phase 6.

### User Story Dependencies

- **US1**: After Phase 2. Every later story builds on its workflow.
- **US2**: After US1. Its runs need US4's accepted `testing-policy`.
- **US3**: After US1. Its unattended run needs the scratch copy from T024.
- **US4**: After US1 to US3.

### Within Each Story

- The structural test exists and fails before any skill file is written.
- `SKILL.md` sections are written in story order.
- Each story ends with its validation task.

### Parallel Opportunities

- T006 and T007, after T005.
- T012 and T013, beside T008 to T011.
- T029, beside T024 to T028.

---

## Parallel Example: Phase 2

```bash
Task: "Write policy-record-template.md in wfctl/agents/skills/testing-strategy/"
Task: "Write references/question-bank.md in wfctl/agents/skills/testing-strategy/"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Phase 1: rename the decision record.
2. Phase 2: the test, the template, and the question bank.
3. Phase 3: the skill drafts a repo-wide policy.
4. Stop and run quickstart step 2 on wfctl.

### Incremental Delivery

1. Setup and Foundational, then US1, which is enough to draft wfctl's policy.
2. US2 and US3 complete `SKILL.md`.
3. US4 commits wfctl's policy, and the maintainer accepts it.
4. The final phase runs the checks that need the accept, files the follow-ups,
   and runs the definition of done.

---

## Notes

- T019 turns auto-approve off, because the run on wfctl needs the maintainer's
  answers and an unattended run would put every question under
  `## Open decisions`.
- T022 is the maintainer's. The agent runs neither accept command.
- Commit after each phase, with `#876` in every subject.
~~~~
