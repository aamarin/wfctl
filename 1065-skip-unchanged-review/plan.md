# Implementation Plan: Skip an unchanged plan review

**Branch**: `1065-skip-unchanged-review` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this feature's spec folder

## Summary

A `/plan-review` run on a `done` pass reviews again only when the last review is missing something: a changed input, a test plan refined since its testing review, or a testing review still owed. If nothing changed, the run starts no reviewer, writes nothing, says so in one line, and hands back. Its arguments don't change that. On the `done` rows, the input check counts a report it can't compare as changed, since a false match there skips a review. The input check also stops naming "the first two rows" of the mode table, which read literally include the scan row, and names the three `N BLOCKER findings open` rows and the two `done` rows instead (#1065 items 1 and 2).

The change is prose in one command file, `wfctl/agents/commands/plan-review.md`, plus tests in `tests/test_plan_review_skill.py` that read the shipped text. wfctl's code doesn't change, since `wfctl status --json` already reports what the command needs.

## Technical Context

**Language/Version**: Python 3.11+ for the tests. The change itself is Markdown that the agent reads.
**Primary Dependencies**: None new. The tests use pytest and the `importlib.resources` lookup the file already uses.
**Storage**: N/A. The no-run outcome writes nothing, and the review mode's writes are unchanged.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`. New tests in `tests/test_plan_review_skill.py` read the mode table, the input check, the paragraph under the table, and section 8, and each is committed failing before the command changes. Then `uv run wfctl install-skills` and the three walkthroughs in [quickstart.md](quickstart.md), `uv run wfctl doctor`, and `wfctl verify`.
**Target Platform**: Any agent host that runs the installed `/plan-review` command.
**Project Type**: CLI, with agent-facing commands shipped as package data.
**Performance Goals**: A replay with nothing changed starts 0 reviewers, where today it starts a testing reviewer and a plan reviewer.
**Constraints**: No change to wfctl's code, the review cap, sign-offs, or any row that has BLOCKER findings open. Minimal-complexity bias: the `done` rows reuse the existing input check as written.
**Scale/Scope**: One command file, about 40 changed lines, 9 new tests (8 failing first and one regression guard), and 4 walkthroughs.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`, so the gates below come from `AGENTS.md` and the accepted records `wfctl arch context` prints for this branch. Complexity Tracking records the substitution.

- [x] Validation plan exists: the three commands in Definition of done, the new tests in `tests/test_plan_review_skill.py`, `install-skills` with the walkthroughs in [quickstart.md](quickstart.md), and `wfctl verify` are named.
- [x] Complexity is justified: the change adds no abstraction, infrastructure, or dependency. It splits one table row into two and reuses the existing input check on them.
- [x] Ownership is stated: the change adds no state and no derived value. wfctl still decides whether the review matches `plan.md` (`plan-edit-requires-new-review.md`), and the command still chooses the mode (`plan-review-boundaries.md`).
- [x] Failing test first (`testing-policy.md`): each new test is committed failing on today's text before the command changes.
- [x] Release note (`change-carries-release-note.md`): `changes/1065.fix.md`.
- [x] Upstream edits (`vendor-upstream-skills.md`): `wfctl/agents/commands/plan-review.md` is wfctl's own command, not a Spec Kit-derived file, so an in-place edit is the right place.
- [x] File ownership for this round: only this branch edits `wfctl/agents/`, and no open PR touches `plan-review.md` (checked again before the first edit).

Re-check after Phase 1: all gates still pass. The contract adds no file and no grant, since the no-run outcome runs only the commands the input check already runs.

## Project Structure

### Documentation (this feature)

```text
<spec folder>/1065-skip-unchanged-review/
├── design.md            # brainstorm output, decision table rows 1-7
├── spec.md              # specify and clarify output
├── test-plan.md         # obligations O1-O14, refined after this plan
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1: the mode table's done rows
├── quickstart.md        # Phase 1: the three walkthroughs
├── contracts/
│   └── plan-review-command.md   # Phase 1: the text the command carries
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/agents/commands/plan-review.md   # the mode list, section 1 mode table, the paragraph under it,
                                       # the input check's rows, plan.md exclusion, and misfire sentence,
                                       # and section 8 Hand back
tests/test_plan_review_skill.py        # new tests that read the shipped command text
changes/1065.fix.md                    # release note
```

**Structure Decision**: The change stays in the command that owns mode selection (`plan-review-boundaries.md`). The `plan-review` skill holds the review method, names no runner, and doesn't change.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution, so the gates come from `AGENTS.md` and the accepted records | The template asks for gates from a constitution this repository doesn't have | Leaving the gates out would leave the plan with no check, and gates borrowed from another project wouldn't apply here |
