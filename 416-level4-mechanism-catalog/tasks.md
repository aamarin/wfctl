# Tasks: One pattern-selection skill for every language

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`,
`contracts/skill-route.md`, `quickstart.md`, and `test-plan.md` in this folder
**Tests**: required. `testing-policy` asks for each failing test to be committed
before the change that makes it pass, so Phase 2 writes and commits every new
test before any skill moves.

## Phase 1: Setup

- [x] T001 Confirm the baseline is green on the branch before any edit: `uv run pytest -q tests/test_skill_cross_references.py tests/test_install_skills.py`

## Phase 2: Foundational (failing tests first)

Every test below fails on the current tree, since `pattern-selection` doesn't
exist yet. Commit them together, as one `test(...)` commit, before Phase 3, and
record the failure lines for `test-plan.md`'s `Implementation` section.

- [x] T002 [P] [US1] [O1] Add a test that §4, the level-4 gate row, and the level-4 bullet of "Where the levels land" in `wfctl/agents/skills/design-levels/SKILL.md` each name `.agents/skills/pattern-selection`, each read from its own slice, in `tests/test_skill_cross_references.py`
- [x] T003 [P] [US1] [O2] Add a test that no file under `wfctl/agents/` contains `python-pattern-selection`, in `tests/test_skill_cross_references.py`
- [x] T004 [P] [US1] [O4] Add a test that the route table in `wfctl/agents/skills/pattern-selection/SKILL.md` links every file under `references/`, every link resolves, and a row covers a language with no reference, in `tests/test_skill_cross_references.py`
- [x] T005 [P] [US1] [O5] Add a test that `references/typescript.md` and `references/cpp.md` say, before their first `##` heading, that they're unvalidated, that a consuming repository's decision counts as use, and that the note comes off in a later change; that `cpp.md` names C++17 there; and that `references/python.md` doesn't say it's unvalidated, in `tests/test_skill_cross_references.py`
- [x] T006 [P] [US2] [O6] Add a test that the core carries its eight sections in order with `<arch-root>/implementation/` in Verification, and that no file under `references/` names `implementation/` or has a departure heading, in `tests/test_skill_cross_references.py`
- [x] T007 [P] [US2] [O7] Add a test that `design-passes` step 5 names `.agents/skills/pattern-selection`, in `tests/test_skill_cross_references.py`
- [x] T008 [P] [US1] [O12] Add a test that the `pattern-selection` description contains "level 4" and "Not for drawing or moving a boundary" and none of "Python", "TypeScript", or "C++", in `tests/test_skill_cross_references.py`
- [x] T009 [US1] [O3] Change `_SUPPRESSED_ON_A_MIRRORING_LAYER` in `tests/test_install_skills.py` to name `pattern-selection` in place of `python-pattern-selection`
- [x] T010 Run the new and changed tests, confirm each fails on an assertion about the behavior (not an import or a missing name), and commit them as `test(pattern-selection): pin one route for every language (#416)`; record each failure line in `test-plan.md` under `Implementation`

**Checkpoint**: the failing tests are committed.

## Phase 3: User Story 1, a TypeScript implementer gets mechanism guidance (P1)

**Goal**: §4 sends every language to `pattern-selection`, and its route table
reaches a TypeScript or C++ reference.
**Independent test**: T002 - T005, T008, and T009 pass; quickstart step 2.

- [x] T011 [US1] `git mv wfctl/agents/skills/python-pattern-selection wfctl/agents/skills/pattern-selection` and `git mv wfctl/agents/commands/python-pattern-selection.md wfctl/agents/commands/pattern-selection.md`
- [x] T012 [US1] Rewrite `wfctl/agents/skills/pattern-selection/SKILL.md` as the neutral core per research R1 and data-model.md: route table first (keyed on the file being edited, with the embedded-language note and a last row for no reference), then the eight sections. Replace "Use it while writing Python" in When to Use and drop the Overview's "accepted record" wording for the superseded record, naming `pattern-selection-routes-by-language` as proposed instead (PR-005). Description per T008. Verify with T004, T006, T008
- [x] T013 [US1] Rewrite the wrapper's description in `wfctl/agents/commands/pattern-selection.md` so it names no language, and point it at `pattern-selection/SKILL.md` (PR-005). Verify with T003
- [x] T014 [P] [US1] Write `wfctl/agents/skills/pattern-selection/references/typescript.md`: unvalidated note first, then what TypeScript changes about the constraints, its red flags, and no checked source (research R3). Verify with T005, T006
- [x] T015 [P] [US1] Write `wfctl/agents/skills/pattern-selection/references/cpp.md`: unvalidated note and C++17 floor first, notes that need C++17 marked, its red flags, Iglberger named as further reading with no guideline number (research R3). Verify with T005, T006
- [x] T016 [US1] Rewrite `design-levels` §4, the level-4 gate row, and the level-4 bullet of "Where the levels land" in `wfctl/agents/skills/design-levels/SKILL.md` to name `pattern-selection` in every language, and remove the "no equivalent pattern-selection skill" sentence. Touch nothing in the level-2 section. Verify with T002 and the existing `test_the_level_4_gate_names_the_package_layout_skill`
- [x] T017 [US1] Rename the `_MIRRORED_SKILLS` entry in `wfctl/cli.py` and fix the comments that name the old skill, including the "below"/"above" wording that flips with the new sort order (PR-006). Verify with T009 and `uv run mypy`

## Phase 4: User Story 2, a departure gets written down in any language (P1)

**Goal**: the core states the departure route once, and no reference adds one.
**Independent test**: T006 and T007 pass.

- [x] T018 [US2] Change step 5 of `wfctl/agents/skills/design-passes/SKILL.md` to name `.agents/skills/pattern-selection`. Verify with T007
- [x] T019 [US2] Change `wfctl/agents/skills/python-package-layout/SKILL.md` to name `pattern-selection` in its three places, keeping its Authority line a pointer to the core's route rather than a second statement of it (PR-004). Verify with T003

## Phase 5: User Story 3, Python keeps what it had (P2)

**Goal**: every item of the old skill is in the core or the Python reference.
**Independent test**: the C13 review.

- [x] T020 [US3] Write `wfctl/agents/skills/pattern-selection/references/python.md`: a status line saying it's exercised on every wfctl change, what Python changes about the constraints (callables, named arguments), the `pickle` and "Pythonic" red flags with the Pythonic paragraph, and both source paragraphs. Verify with T004, T005, T006
- [x] T021 [US3] [O13, O14] Review: compare the old skill (`git show HEAD~:wfctl/agents/skills/python-pattern-selection/SKILL.md` from before T011) with the new core and `references/python.md` item by item (13 constraints, 14 red flags, sources, Verification items), and read each reference for restated core text, gates, or verdicts and the route table for the mixed-language note; record the result in `test-plan.md` under `Implementation`
- [x] T022 [P] [US3] Change the row in `wfctl/agents/skills/model-the-domain/references/source-map.md` to name `pattern-selection`. Verify with T003

## Phase 6: User Story 4, a consuming repository moves to the new name (P2)

**Goal**: `install-skills --prune` swaps the old skill for the new one.
**Independent test**: the C8 walkthrough.

- [x] T023 [US4] Replace the two `python-pattern-selection` bob entries in `.gitignore` with `.bob/skills/pattern-selection` only, since bob installs no commands (PR-007)
- [x] T024 [US4] [O9] Walkthrough: `git check-ignore -v .bob/skills/pattern-selection`, and `grep python-pattern-selection .gitignore` printing nothing; record the result in `test-plan.md`
- [x] T025 [US4] [O8] Walkthrough: in a scratch git repo under the scratchpad, install from `main` with the old skill, then run `uv run --project <this worktree> wfctl install-skills --prune --yes --agent claude` there and list `.agents/skills` and `.claude/skills`; record the result in `test-plan.md`
- [x] T026 [US4] Write `changes/416.change.md` with `uv run towncrier create`: the new name, the TypeScript and C++ references, and that a repository runs `install-skills --prune` to drop the old skill (PR-008)

## Phase 7: Polish and cross-cutting

- [x] T027 [P] Update the two docstrings in `tests/test_skill_cross_references.py` that name `python-pattern-selection` (around lines 306 and 338) so they stay true (PR-006)
- [x] T028 [P] Add one line to `docs/references/README.md` saying the skill it cites was renamed to `pattern-selection` in #416
- [x] T029 [O10] Walkthrough: `uv run wfctl install-skills --prune --yes --agent claude`, then follow `.claude/skills/pattern-selection/SKILL.md` for a Python mechanism choice and check each path and command it names; record the result in `test-plan.md`
- [x] T031 [O16] Add a test that `clean-code`'s description names level 4 and doesn't claim the mechanism, in `tests/test_skill_cross_references.py` (code review round 2)
- [x] T030 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl doctor` (PR-009), then fill the gap analysis in `test-plan.md`'s `Implementation` section

## Dependencies

- Phase 2 before everything else; T010 commits the failing tests.
- T011 before T012 - T015, T020.
- US1 (Phase 3) before US2 - US4, since every later task edits files T011 renames or T016 rewrites.
- T021 after T012 and T020.
- T030 last.

## Parallel examples

- T002 - T008 touch one test file, so they're written together in one sitting
  but are independent of each other.
- T014, T015, and T020 are three separate reference files.
- T022, T027, and T028 are separate files.

## Implementation strategy

US1 and US2 together are the MVP: the route and the departure route in every
language. US3's Python reference lands in the same branch because the rename
would otherwise drop Python's specifics. US4 is the rename's upgrade path.
