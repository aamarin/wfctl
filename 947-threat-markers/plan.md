# Implementation Plan: Threat markers

**Branch**: `947-threat-markers` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from the `947-threat-markers` spec folder

## Summary

A record's threat model lists get a code at the start of each item, such as `(I1)`, and the record's SVG drawing gets a marker with the same code on the flow the item targets. `wfctl doctor` warns about a proposed record whose codes and markers don't match, and `wfctl arch accept` refuses it for the same reasons. `wfctl arch accept` also refuses an accepted record with a mismatch when it takes a redraw sign-off or a re-accept. A proposed record with a threat model and an SVG drawing must carry codes. Once the codes match, accept and `check-accept` print a note saying wfctl doesn't check which flow each marker sits on, and `threat-model.md` tells the author to show the user the rendered drawing.

The work has two halves:

1. Two shipped pages change. `threat-model.md` defines the code and where it goes, and `drawing-style.md` describes the marker and adds its three classes to the skeleton.
2. One new module, `wfctl/arch/_threat_codes.py`, reads the codes from the threat model lists and the markers from the drawing labels, and returns each problem it finds. The records module calls it from two places: the warnings loop in `validate`, which `doctor` runs, and `accept_blockers`, which every accept path reads.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: none new. The check uses `re` and the shared markdown walker in `wfctl.core`.
**Storage**: N/A. The check reads record files and SVG files and writes nothing.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, plus a walkthrough that renders a sample SVG in headless Chrome in light and dark mode.
**Target Platform**: any platform wfctl runs on.
**Project Type**: CLI.
**Performance Goals**: no measurable change to `wfctl doctor`. The check reads labels the drawing reader already returned and one section of a record already in memory.
**Constraints**: the check never changes `doctor`'s exit code (FR-014), and never stops `doctor` when a file can't be read (FR-016). Minimal-complexity bias.
**Scale/Scope**: seven records in this repo carry a threat model today. All are accepted or superseded, so `doctor` doesn't read them, and none has a marker on its drawing, so none is refused on its next redraw.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`. The gates below come from the accepted records `wfctl arch context` printed for this branch and from `AGENTS.md`, as Complexity Tracking records.

- [x] Validation plan exists: the three commands above, the unit tests in `test-plan.md`, and the rendered PNGs.
- [x] Complexity is justified: one new module with no new dependency. design.md explains why the check isn't inline in `_records.py` (2089 lines) or in the SVG reader.
- [x] Ownership is stated: `threat-model.md` owns the item form, the drawing reader owns the labels, and the new module owns only the comparison. It keeps no state.
- [x] `contexts-are-packages`: the new module sits inside `wfctl/arch/` with a leading underscore, and imports only `wfctl.core`, which is shared. The import check needs no new baseline line or arrow.
- [x] `layer-model`: the two pages change under `wfctl/agents/skills/`, never under `.agents/` or `.claude/`.
- [x] `testing-policy`: each behavior gets a failing test before the code. The `Fails before` cases in `test-plan.md` name them.
- [x] `change-carries-release-note`: the branch commits `changes/947.addition.md`.
- [x] `a-rule-is-expressed-as-a-check`: a mismatch shows in the record and its drawing, so the rule ships as a check as well as prose.
- [x] Level 2: no boundary moves. Both contexts carry a `wfctl arch none` answer, and the `architecture-records` reason now covers the accept refusal.

## Project Structure

### Documentation (this feature)

```text
947-threat-markers/
├── design.md
├── spec.md
├── test-plan.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── doctor-and-accept.md
└── scans/
    └── clarify.md
```

### Source Code (repository root)

```text
wfctl/arch/
├── _threat_codes.py      # new: read codes and markers, return problems
└── _records.py           # validate() and accept_blockers() call it; placement_note()

wfctl/cli.py              # accept, --dry-run, and check-accept print the placement note

wfctl/agents/skills/
├── architecture-decisions/references/threat-model.md   # code form and rules
└── design-levels/references/drawing-style.md           # marker and skeleton classes

tests/
├── test_arch_threat_codes.py    # new: the check's unit tests
├── test_arch_labels.py          # marker labels don't trip the label warning
├── test_arch_records.py         # accept_blockers refusals and the placement note
├── test_threat_model_skills.py  # the page's new rules
└── test_drawing_style_links.py  # the skeleton's marker classes

changes/947.addition.md
```

**Structure Decision**: the check is one module in the `arch` package, called from the two functions that already hold doctor's record warnings and accept's refusals. Adding to `accept_blockers` reaches every accept path at once: `wfctl arch accept`, `--dry-run`, `check-accept`, `agent-accept`, `acceptable()`, and the design gate through `accept_problems`.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates taken from accepted records and `AGENTS.md` | The plan template asks for gates with a source | Gates borrowed from another project would be false |
