# Implementation Plan: A brief of earlier review rounds for later reviewers

**Branch**: `696-rereview-context` | **Date**: 2026-12-14 | **Spec**: spec.md
**Input**: Feature specification from `spec.md` in this spec folder

## Summary

When a review group starts a run after its first, `wfctl review start` writes `brief.md` into the run folder and records it in `run.json`. Every reviewer in the run then reads the same short history of earlier runs. The brief lists each earlier run, and each finding with its disposition once #1159's finding records exist. `review start` prints one `earlier` line naming the runs and the brief, and the fan-out skill tells each reviewer how to use it.

The code has three parts:

1. A new module, `wfctl/evidence/_brief.py`, builds the brief's text, its summary, and the `earlier` line from values it's handed (R-001).
2. `_review.start` reads the earlier runs leniently, asks git which correcting commits are still on the branch, and writes `brief.md` and then `run.json` under the existing start lock (R-002, R-003, R-006).
3. The CLI prints the `earlier` line, and the fan-out skill gains a seventh dispatch bullet (R-011).

Until #1159 ships, `start` gets no finding reader, so every earlier run's findings read as unrecorded (R-004). User Story 1 ships complete on this branch. User Story 2's finding entries are built and tested against the provisional `Finding` type, and they reach a real run once #1159's reader is wired in.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: the standard library only (`hashlib`, `dataclasses`). No new dependency.
**Storage**: files in the branch's state dir: `brief.md` and a `brief` field in `run.json`, both written with `core`'s `write_atomic`.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and the walkthrough in `quickstart.md`.
**Target Platform**: Linux and macOS, wherever `review start` runs today. The start lock already needs POSIX `fcntl`.
**Project Type**: CLI
**Performance Goals**: `review start` does one more git ancestry check per correcting commit, and reads each earlier `run.json` once. On #1167's 8 code runs that's 8 small file reads, which is small next to the git calls `commit_range` already makes.
**Constraints**: the brief changes no run's commits or reviewers (FR-009). Minimal-complexity bias.
**Scale/Scope**: one group's runs on one branch. The most seen is #1167's code group with 8 runs. The brief has no cap (FR-004).

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repo has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records instead, as listed under Complexity Tracking.

- [x] Validation plan exists: the three commands in `AGENTS.md`'s Definition of done, the new cases in `test-plan.md`, and the walkthrough in `quickstart.md`.
- [x] Complexity is justified: one new module, justified in R-001. No new dependency, no new state store, and no new command.
- [x] Ownership is stated: wfctl computes the brief at `review start` from records, and the coordinator never writes it (`review-brief-from-records`). The coordinator can't compute it, because it would be choosing what its own panel sees. #1159 owns the finding records, and this feature only reads them.
- [x] Contexts are packages: the new module is in `wfctl/evidence/`, the same context as `_review.py`, so no baseline line or Context Map arrow is added (`contexts-are-packages`).
- [x] A change carries a release note: `changes/696.addition.md` (`change-carries-release-note`).
- [x] Testing policy: every case marked `yes` under `Fails before` in `test-plan.md` commits its failing test before its code (`testing-policy`).
- [x] Coverage is unchanged: `run.json`'s commits come from `commit_range` exactly as now, and C3 tests it (`review-covers-unreviewed-commits`).

Re-checked after Phase 1: the data model and contracts add no state beyond the one file and one field above, so every gate still holds.

## Project Structure

### Documentation (this feature)

```text
<spec folder>/
├── plan.md              # This file
├── research.md          # Phase 0: R-001 to R-011
├── data-model.md        # Phase 1: the file, the field, the internal types
├── quickstart.md        # Phase 1: the walkthrough C13 runs
├── contracts/
│   ├── brief-file.md          # brief.md's shape
│   ├── review-start-output.md # the earlier line
│   └── dispatch-bullet.md     # the fan-out skill's seventh bullet
├── test-plan.md         # refined after Phase 1
└── tasks.md             # Phase 2 (/speckit.tasks)
```

### Source Code (repository root)

```text
wfctl/
├── evidence/
│   ├── __init__.py      # no change: _brief is used inside the context only
│   └── _brief.py        # new: EarlierRun, Finding, RunFindings, Brief, build_brief
├── _review.py           # earlier_runs(); start() takes findings= and writes brief.md
├── cli.py               # review start prints the earlier line
└── agents/skills/fanning-out-code-review/SKILL.md   # the seventh dispatch bullet

tests/
├── test_brief.py                # new: build_brief from plain values
├── test_review.py               # start writes brief.md and the field
├── test_review_cli.py           # the earlier line
└── test_review_fanout_skill.py  # the dispatch bullet

docs/reference.md        # step 1 of "A run has three steps" names the brief
changes/696.addition.md  # release note
```

**Structure Decision**: one new module inside the existing `wfctl/evidence/` package, and edits to the three files that already own `review start`. `test-plan.md` listed every unit case under `tests/test_review.py`. The cases that only build text go in `tests/test_brief.py`, because `changed_tests.py` runs `tests/test_<name>.py` and `tests/test_<name>_*.py` for a changed `wfctl/evidence/_<name>.py`, so a light verify of a change to `_brief.py` runs them.

## Phases of implementation

The order follows the user stories' priority and the outside dependencies:

1. **Run history (User Story 1).** `_brief.py`'s types and `build_brief` for runs, the framing, and the unrecorded case. Then `earlier_runs`, the write in `start`, the `brief` field, and the `earlier` line. This part is complete on its own.
2. **Findings (User Story 2).** The `## Findings` entries, the commit list, rewritten commits, the disposition counts, and the `findings=` parameter on `start`, each tested with a stub reader. The CLI still passes no reader until #1159's format is agreed (E1).
3. **Reviewer instruction (User Story 3).** The dispatch bullet, after #1174 merges or written to merge cleanly beside it (R-011). Then the walkthrough.

## Complexity Tracking

| Item | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| Gates from `AGENTS.md` and accepted records instead of a constitution | The repo has no constitution file | Leaving the gates out would leave this check empty |
| A new module, `wfctl/evidence/_brief.py` | Keeps the builder free of I/O and testable from plain values, and puts new code in the package (R-001) | Adding it to `_review.py` grows a 2,407-line flat module that `contexts-are-packages` asks to shrink |
