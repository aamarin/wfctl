Implementation complete: 2026-12-03

## Tasks at completion

~~~~markdown
---
description: 'Task list for threat markers on architecture drawings'
---

# Tasks: Threat markers

**Input**: Design documents from the `947-threat-markers` spec folder
**Prerequisites**: plan.md, spec.md, test-plan.md, research.md, data-model.md, contracts/doctor-and-accept.md, quickstart.md

**Tests**: Every behavior gets a failing test before the code that makes it pass (`testing-policy`). Each test task names the test plan obligations it carries, such as `[O1, O2]`, and the cases it writes, such as C1. A case marked `Fails before` in `test-plan.md` must be seen to fail before its implementation task starts.

**Organization**: Tasks are grouped by user story. US1 changes the two shipped pages. US2 adds the check and wires it into `wfctl doctor` and `wfctl arch accept`. US3 pins that existing records stay quiet.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel, since it changes a different file and depends on no incomplete task.
- **[Story]**: Which user story the task belongs to (US1, US2, US3).

## Path Conventions

- Source: `wfctl/` at the repository root. Shipped pages: `wfctl/agents/skills/`, never `.agents/` or `.claude/` (`layer-model`).
- Tests: `tests/` at the repository root. Unless a task names another file, a test goes in the new `tests/test_arch_threat_codes.py` (test plan Assumptions).

---

## Phase 1: Setup

**Purpose**: The release note every change commits.

- [X] T001 Write the release note with `uv run towncrier create 947.addition.md --content "…"`, saying that a threat model's list items carry codes, the record's SVG carries a matching marker on each flow, `wfctl doctor` warns about a mismatch on a proposed record, and `wfctl arch accept` refuses one, in changes/947.addition.md; verify with the release note check that `uv run wfctl verify --light` runs

**Checkpoint**: The release note check passes.

---

## Phase 2: Foundational

**Purpose**: None. The new module has no shared prerequisite beyond what `wfctl/arch/` and `wfctl.core` already provide, so the user stories start right after Setup.

---

## Phase 3: User Story 1 - The record author marks threats on the drawing (Priority: P1) 🎯 MVP

**Goal**: `threat-model.md` defines the code and where it goes, and `drawing-style.md` describes the marker and carries its three classes in the skeleton.

**Independent Test**: Follow the installed `drawing-style.md` and `threat-model.md` to draw a sample record with one marker of each response, render it in light and dark mode, and confirm each marker is readable and distinct.

**Verification**:

- Automated: `uv run pytest -q tests/test_threat_model_skills.py tests/test_drawing_style_links.py`
- Manual: `uv run wfctl install-skills`, then render the sample SVG in headless Chrome in both modes with the command in `drawing-style.md`.
- Evidence: the light and dark PNGs, which go in the PR body.

### Tests for User Story 1 ⚠️

> Write these first and see them fail before T004 and T005.

- [X] T002 [P] [US1] [O14, O29] Add C14 and C29 to tests/test_threat_model_skills.py. C14 asserts the page says each item in the three lists starts with its code in parentheses (FR-001), defines the code as a STRIDE letter or `L` plus a counter that runs per letter across `Must keep catching` and `Accepts` (FR-002), says a bare code means the record's own threat and a reference to an app-wide model names its file (FR-003), says a record with an SVG puts a marker on the item's flow (FR-004), and says accepted records aren't backfilled (FR-005). C29 asserts the page tells the author to render the drawing, show it to the user, and say placement isn't checked when asking for an accept (FR-024). Run them and confirm both fail.
- [X] T003 [P] [US1] [O13] Add C13 to tests/test_drawing_style_links.py. It parses the skeleton's `<style>` block and asserts `threat-caught`, `threat-accepted`, `threat-let-through`, and `threat-code` each appear in the base rules and in the `prefers-color-scheme: dark` rules, and that the page describes the code, the shape and color per response, and where a marker sits on a flow (FR-006, FR-007, FR-008). Run it and confirm it fails.

### Implementation for User Story 1

- [X] T004 [US1] Edit wfctl/agents/skills/architecture-decisions/references/threat-model.md. Add the item form `1. (I1) A token printed to the first-boot log: \`print(token)\`` with the code rules from FR-001 to FR-005, using the item example from contracts/doctor-and-accept.md. Add the FR-024 instruction to render the drawing and show it to the user when asking for an accept. Verify with T002.
- [X] T005 [US1] Edit wfctl/agents/skills/design-levels/references/drawing-style.md. Describe the marker: its code, a green circle for caught, an amber circle with a dashed outline for accepted, and a blue square for let through, placed on its flow's line away from the flow's label. Add the four classes to the skeleton's `<style>` block with a light and a dark rule each, following the pattern of the skeleton's other classes. Add the example marker from contracts/doctor-and-accept.md on the `record author` edge near its source end, clear of the "writes the SVG" label. Verify with T003.
- [X] T006 [US1] [O17] C17: run `uv run wfctl install-skills`, then read the installed `drawing-style.md` and `threat-model.md` under `.agents/` and confirm the new text is there.
- [X] T007 [US1] [O16] C16: draw a sample record and SVG from the installed skeleton with one caught, one accepted, and one let-through marker, render it in light and dark mode with the headless Chrome command in `drawing-style.md`, and look at both PNGs. Each code must be readable, and each response must be told apart by shape as well as color (SC-001). Keep the two PNGs for the PR body.
- [X] T008 [US1] Validate User Story 1 with `uv run pytest -q tests/test_threat_model_skills.py tests/test_drawing_style_links.py` and `uv run ruff check wfctl/ tests/` — merge gate

**Checkpoint**: The two pages carry the convention, and the PNGs show three distinct markers.

---

## Phase 4: User Story 2 - The author finds a mismatch before the record is accepted (Priority: P2)

**Goal**: `wfctl doctor` warns about a proposed record whose codes and markers don't match, and every accept path refuses the same record. Accept prints a note saying wfctl doesn't check which flow a marker sits on.

**Independent Test**: Write four sample records (a marker with no item, an item with no marker, a matching pair, and no threat model). Run `wfctl doctor` on each, then `wfctl arch check-accept` on each (SC-002).

**Verification**:

- Automated: `uv run pytest -q tests/test_arch_threat_codes.py tests/test_arch_labels.py tests/test_arch_records.py`
- Manual: the quickstart.md steps against a scratch arch root (T031).
- Evidence: `doctor` prints one warning, one warning, no warning, and no warning, and `check-accept` refuses the first two.

### Tests for User Story 2 ⚠️

> Write these first. The cases the test plan marks `Fails before` (C1, C2, C9, C11, C19, C21, C23, C25, C26, C27, C28) must fail before T018.

- [X] T009 [P] [US2] [O1, O2, O3, O10] In tests/test_arch_threat_codes.py, write C1, C2, C3, and C10 against `validate`. C1: a proposed record whose SVG has marker `I2` and no `I2` item warns "drawing marker 'I2' has no item in the threat model". C2: an item `(I1)` with no `I1` marker warns "threat model item 'I1' has no marker on the drawing". C3: `I1`, `T1`, and `L1` each on the drawing and in a list get no marker warning. C10: marker `I1` on two flows with one `I1` item gets no warning, and the same with no item gets one warning, not two. Build the records as small files in a temporary arch root, the way the existing drawing tests do.
- [X] T010 [P] [US2] [O7, O8] In tests/test_arch_threat_codes.py, write C7 and C8. C7: a fenced example of a coded item inside the threat model section, with no real coded item, isn't counted. C8: items coded `S1`, `T1`, `R1`, `I1`, `D1`, `E1`, `L1`, and `I10` are read; `X1`, `I0`, `I01`, and a bare `I` aren't; a label `I1 token` isn't a marker. A record headed `## Threat Model` with `### Must Keep Catching`, and one headed `## Threat model for the token`, each warn on a mismatch. The same mismatch under a setext heading or under `### Threat model` gets no warning (research R-003).
- [X] T011 [P] [US2] [O21, O22, O23, O26, O27] In tests/test_arch_threat_codes.py, write the `validate` half of C21, C22, C23, C26, and C27. C21: `(L1)` under `Must keep catching` and `(I1)` under `Must let through` each warn, naming the code and the list. C22: a matching record whose `I1` marker sits on a blue square gets no warning. C23: two items coded `I1` warn once, naming `I1`. C26: items `(I1)` and `(T1)` under `Must keep catching` and an uncoded item 1 under `Accepts` warn once, naming item 1 under `Accepts`, and an indented `1.` line inside `(I1)` adds nothing. C27: a proposed record with three uncoded items and an SVG with no markers warns "threat model items have no codes", and so does the same record written with `-` bullets.
- [X] T012 [P] [US2] [O11, O24] In tests/test_arch_threat_codes.py, write C11 and C24. C11: a malformed SVG, a broken SVG link, and a threat model with an unclosed fence each leave `doctor` running with the existing drawing warning printed. A record with two SVGs, the second broken and holding the only `T1` marker, gets no "has no marker" warning for `T1`, and a repeated code in its lists is still reported. A record whose only SVG is broken, with a repeated code and an uncoded item, gets both list warnings and no marker warning. C24: a record with `I1` on one SVG and `T1` on a second, and items `I1` and `T1`, gets no warning, and removing `T1` from the second gives one warning.
- [X] T013 [P] [US2] [O18] In tests/test_arch_threat_codes.py, write C18: run `wfctl doctor` through the CLI runner on a tree whose only finding is a marker warning, and assert the exit code matches the same tree with the marker fixed. Pin `NO_COLOR`.
- [X] T014 [P] [US2] [O9] In tests/test_arch_labels.py, beside the existing label tests, write C9: a drawing whose labels are `I1` and `I10` gets no "appears nowhere else in the record" warning. `I10` is three characters, so the length rule alone doesn't skip it (research R-005).
- [X] T015 [P] [US2] [O19, O20, O21, O22, O23, O25, O26, O27] In tests/test_arch_records.py, beside the `accept_blockers` tests, write C19, C20, C25, and the blocker half of C21, C22, C23, C26, and C27. C19: the C1 and C2 records each get a blocker naming the code as `problem: fix`, and `wfctl arch check-accept` exits 1 with the record left proposed. C20: the C3, C4, and C6 records, and an accepted record with no codes and no markers, get no marker blocker. C25: an accepted record whose SVG was redrawn without its `I1` marker, and one amended to add `(T1)` with no marker, are each refused through `wfctl arch accept` on the redraw and re-accept paths, stay accepted, and gain no `Log` line; the same records with no codes are accepted as before. C27's accepted half: the uncoded accepted record gets no blocker on its redraw path, and with an `I1` marker on its drawing it gets "drawing marker 'I1' has no item".
- [X] T016 [P] [US2] [O28] In tests/test_arch_records.py, beside the `wfctl arch accept` tests, write C28. A matching proposed record with markers prints the placement note naming its SVG path on `check-accept` and on `accept --dry-run`, and exits 0, and a real accept prints it too. A record with no markers prints no note. A record with markers and a failing step prints its blockers and no note, and so does a record with markers that `kind_refusals` refuses, and one the predecessor check refuses. `wfctl doctor` on the matching record prints no note.
- [X] T017 [US2] [O15] In tests/test_arch_threat_codes.py, write C15: extract the example item from the installed `threat-model.md` and the example marker from `drawing-style.md`, build a record from them, and assert no marker warning and no marker blocker (SC-004). Depends on T004 and T005.

### Implementation for User Story 2

- [X] T018 [US2] Create wfctl/arch/_threat_codes.py. It reads the `## Threat model` section and its three `###` lists with `core.walk_markdown_lines`, matching headings by prefix with case ignored, skipping fenced lines, and reading only top-level numbered or bulleted items, as data-model.md describes. It reads markers as labels matching `^[STRIDEL][1-9]\d*$` from the drawings it's given. It takes the record's text, its SVG drawings, a `proposed` flag, and a flag saying an SVG drawing has a problem, and returns `Problem(problem, fix)` from `wfctl/arch/_drawing.py` in data-model.md's order, with codes sorted within each kind. It returns nothing in the three cases data-model.md lists under "When the check returns nothing", and skips the last two rows when an SVG drawing has a problem. It doesn't import `_records`. Expose an `is_marker(label)` test for T020. Verify with T009, T010, T011, and T012 at the module level.
- [X] T019 [US2] In wfctl/arch/_records.py `validate`, after the VR-007 label loop, call the module for each proposed record, passing `_svg_drawings(record)` and whether `_all_drawings(record)` returns an SVG drawing with a problem, and print each `problem` as a warning on the record. Wrap the call so an unreadable section or drawing never stops `doctor` (FR-016). Verify with T009 to T013.
- [X] T020 [US2] In the VR-007 label loop in wfctl/arch/_records.py, skip any label `is_marker` matches. Verify with T014.
- [X] T021 [US2] In wfctl/arch/_records.py `accept_blockers`, call the module whatever the record's status, passing `proposed` from the record's status, and add each problem as a `problem: fix` blocker after the drawing and kind blockers. Every accept path reads it: `wfctl arch accept`, `--dry-run`, `check-accept`, `agent-accept`, `acceptable()`, and the design gate through `accept_problems`. Verify with T015.
- [X] T022 [US2] Add `placement_note(record)` to wfctl/arch/_records.py, returning the note from data-model.md naming each SVG drawing's path when the drawings carry at least one marker, and `None` otherwise. Export it from wfctl/arch/__init__.py beside `accept_blockers`. Verify with T016.
- [X] T023 [US2] In wfctl/cli.py `_accept_record`, print `placement_note` as an `ℹ` line once `accept_blockers`, `kind_refusals`, and the predecessor check have all passed, before the usual result, on accept, `--dry-run`, and `check-accept`. The note doesn't change the exit code. Add the marker refusal to the list of checks in the `arch_accept_cmd` docstring. Verify with T016.
- [X] T024 [US2] Run T017 now that T018 to T021 are in, and confirm the pages' examples pass the check.
- [X] T025 [US2] Validate User Story 2 with `uv run pytest -q tests/test_arch_threat_codes.py tests/test_arch_labels.py tests/test_arch_records.py`, `uv run mypy`, and `uv run python .github/scripts/check_imports.py` — merge gate

**Checkpoint**: The four sample records get the outcomes SC-002 states.

---

## Phase 5: User Story 3 - Existing records stay quiet (Priority: P3)

**Goal**: No record accepted before this convention starts warning in `doctor` or failing in accept.

**Independent Test**: Run `uv run wfctl doctor` on this repository after the change and confirm no marker warning appears (SC-003).

**Verification**:

- Automated: `uv run pytest -q tests/test_arch_threat_codes.py`, which holds C4, C5, C6, and C12
- Manual: `uv run wfctl doctor` on this repository.
- Evidence: no marker warning in the doctor output.

### Tests for User Story 3

> These cases aren't `Fails before`. They pin quiet behavior that T018 to T021 must keep.

- [X] T026 [P] [US3] [O4, O5, O6] In tests/test_arch_threat_codes.py, write C4, C5, and C6. C4: a proposed record with an SVG marker and no threat model section gets no marker warning. C5: an accepted record with a mismatch, and one with no codes, each get no marker warning from `validate`. C6: proposed records with a fence drawing, one with uncoded items and one with coded items, each get no marker warning.
- [X] T027 [P] [US3] [O12] In tests/test_arch_threat_codes.py, write C12: run `validate` and `accept_blockers` over every record in `docs/architecture/` with its real status and assert no marker problem. Then, for each of the seven records with a threat model, assert the reader finds at least one item in its lists, so a misread numbering fails here rather than passing silently.

### Implementation for User Story 3

- [X] T028 [US3] Fix any case T026 or T027 finds in wfctl/arch/_threat_codes.py. Verify with T026 and T027.
- [X] T029 [US3] Run `uv run wfctl doctor` on this repository and confirm it prints no marker warning (SC-003) — merge gate

**Checkpoint**: Existing records stay quiet in `doctor` and pass accept's marker check.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T030 Run `uv run wfctl install-skills` again and `uv run wfctl doctor`, and confirm no drift.
- [X] T031 Run quickstart.md against a scratch arch root: the four sample records from US2's Independent Test through `uv run wfctl doctor` and `uv run wfctl arch check-accept`, and confirm each outcome SC-002 states.
- [X] T032 Validate the branch with `uv run wfctl verify --light` — merge gate

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: none.
- **US1 (Phase 3)**: after Setup.
- **US2 (Phase 4)**: after Setup. T017 and T024 also need T004 and T005 from US1.
- **US3 (Phase 5)**: its tests can be written beside US2's, but they pass only once T018 to T021 are in.
- **Polish (Phase 6)**: after all three stories.

### Within Each User Story

- Tests are written and seen to fail before implementation, for every `Fails before` case.
- T018 comes before T019, T020, and T021. T022 comes before T023.

### Parallel Opportunities

- T002 and T003 change different files.
- T009 to T016 can be written in parallel, since T009 to T013 share one new file only by appending separate tests, and T014 to T016 change other files.
- US1's page edits (T004, T005) and US2's tests (T009 to T016) don't touch the same files.

## Logical PR Boundaries

One PR. The check is meaningless without the convention in the pages, and the pages ship a rule nothing enforces without the check (`a-rule-is-expressed-as-a-check`). `/speckit.decompose` makes the final call.

---

## Parallel Example: User Story 2

```bash
Task: "C1, C2, C3, C10 in tests/test_arch_threat_codes.py"
Task: "C9 in tests/test_arch_labels.py"
Task: "C19, C20, C25 in tests/test_arch_records.py"
```

---

## Implementation Strategy

### MVP First

1. Setup (T001).
2. US1 (T002 to T008). pfms #1376 can start drawing markers once the pages ship.
3. Stop and check the PNGs.

### Incremental Delivery

1. US1 gives the convention.
2. US2 adds the warning and the refusal.
3. US3 pins that existing records stay quiet.

---

## Notes

- Obligation tags are part of each task's text, which `wfctl step complete implement` compares later. Retagging an incomplete task after that reads as a new task.
- Every obligation in test-plan.md is `planned`, so each has a task: O1 to O3 and O10 (T009), O7 and O8 (T010), O21 to O23, O26, and O27 (T011, T015), O11 and O24 (T012), O18 (T013), O9 (T014), O19, O20, and O25 (T015), O28 (T016), O15 (T017), O13 (T003), O14 and O29 (T002), O16 (T007), O17 (T006), O4 to O6 (T026), and O12 (T027).
~~~~
