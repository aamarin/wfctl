# Implementation Plan: Reviews run at least the panel and rubric main asks for

**Branch**: `1488-review-panel-minimum` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md` and `design.md` in this folder

## Summary

`wfctl review start` runs at least the reviewers the trunk asks for, and gives them a copy of the rubric the branch can't edit. One function adds the trunk's missing reviewers before the approved overrides apply. One new module builds the trusted copy from the trunk and the installed package. If a required reviewer can't run, or the trunk's settings can't be trusted, wfctl refuses before it uses a round.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer`, already a runtime dependency. No new dependency.
**Storage**: `rubric/` in each run's private report folder, and two new fields in `run.json`
**Testing**: `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run mypy`, the import check, and two walkthroughs
**Target Platform**: macOS and Linux, under any host wfctl supports
**Project Type**: single CLI
**Performance Goals**: `review start` takes under half a second longer (SC-005). The copy measured under 0.05 seconds.
**Constraints**: no new setting, command, or flag. CI, the worktree guard, and the override approval don't change.
**Scale/Scope**: up to 20 reviewers in a group, and about 50 skills in a copy

## Constitution Check

The repository has no constitution file, so these gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: the three commands above, the cases in `test-plan.md`, and the walkthroughs in `quickstart.md`.
- [x] Complexity is justified: one new function for the minimum, one small one that lists a file's groups, and one new module. The two level-3 records give the simpler path each one beat.
- [x] Ownership is stated: the trunk decides the minimum and the rubric, wfctl builds the trusted copy, and the user approves anything smaller.
- [x] Security control: `review-panel-from-trunk` holds the threat model, and the maintainer accepted it in chat on 2026-12-30.

Rechecked after Phase 1: no new violation.

## Project Structure

### Documentation (this feature)

```text
1488-review-panel-minimum/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── tasks.md          # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── _review_config.py     # with_minimum, and which groups a wfctl.json lists
├── _review.py            # start: refuses a missing required reviewer, writes the copy, records both fields
├── cli.py                # the four panel commands use with_minimum; review start's refusals and lines
├── evidence/
│   ├── __init__.py       # lazy exports
│   ├── _rubric.py        # new: build, compare, hash, and write the trusted copy
│   └── _folders.py       # is_private_report skips rubric/
└── agents/skills/
    ├── fanning-out-code-review/SKILL.md                    # reviewers get the rubric: path
    └── architecture-decisions/references/threat-model.md   # item 4 names the panel and rubric
docs/reference.md         # the minimum, the refusals, and what the saved copy shows
AGENTS.md                 # "Declaring reviewers"
THREAT_MODEL.md           # T22
changes/1488.change.md
tests/
```

**Structure Decision**: `_rubric.py` goes in the `evidence` package, so the import check's baseline needs no new line. `cli.py` passes the package's skills folder in, because `evidence` may not import `install`.

## How `review start` changes

The new steps are 1, 3, 5, and 7:

1. Refuse if the clone has no trusted trunk (R8), or if `review.rounds` on the trunk isn't valid (R7).
2. Resolve the branch's groups, as today.
3. Apply `with_minimum`. If a group the trunk lists is missing from the branch's file, read `wfctl.json` at the merge base to see whether the branch removed it (R12).
4. Apply the approved overrides, as today.
5. Build the trusted copy, or name the plugin or branch the rubric comes from. Refuse if a trusted copy is missing.
6. Check for new commits, the first group, and the round limit, as today.
7. Refuse if a required model can't run.
8. Use the round, write `rubric/`, then write `run.json`, so a start that stops partway leaves no run.

`review groups`, `relay`, and `config review` run steps 2 to 4 only, so the user can still read the panel while fixing `main`.

## Order of work

Each step commits its failing tests first, then its code.

1. **The minimum.** `with_minimum`, the four commands, the warnings, `replaced`, and `--show-origin`. Includes the warning for a removed group. Delivers FR-001 to FR-003, FR-006 to FR-008, FR-015, and FR-020.
2. **The refusals.** Missing required reviewers, invalid rounds, and an untrusted trunk. Delivers FR-004, FR-005, FR-014, and FR-018.
3. **The trusted copy.** The test helper, `_rubric.py`, `rubric/`, the run record, and the report count. Delivers FR-009 to FR-013 and FR-016.
4. **The panel skill and the documents.** Delivers FR-017 and FR-019, with the release note.
5. **The walkthroughs**, then the full checks.

All five ship in one PR. Without step 3, a branch that can't rename a rubric could still edit it, and without step 4, reviewers wouldn't be given the saved copy.

## Design records

2 listed in `design.md`, both `proposed`:

1. `docs/architecture/design/1488-minimum-before-overrides.md`
2. `docs/architecture/design/1488-run-saves-trusted-skills.md`

## Risks

1. **Existing tests.** Every `review start` test needs a rubric in its fake package, and the new `rubric:` line moves the roster down for tests that read it by position. Six tests also describe behavior this change replaces, and `test-plan.md` lists them. R11 puts the setup in one helper.
2. **An old panel skill.** It ignores the `rubric:` line and sends reviewers to the worktree's rubric. The release note tells users to run `wfctl install-skills` after they upgrade.
3. **This branch's own reviews.** The installed `wfctl` runs them, so they aren't protected by this change until it merges and wfctl is reinstalled.
4. **Disk use.** Each run keeps about 1.3 MB, and nothing deletes old runs.
5. **#723.** It assumes reviewer counts and rubrics come from the branch. The PR says its text needs an update.

## Left out on purpose

1. No check that a reviewer read the saved copy, and no lock on it after the run starts (T13, #658).
2. No protection for the local copy of the trunk (#715).
3. No setting to turn the minimum off. An approved override already allows a smaller panel.
4. No cleanup of old runs.

## Complexity Tracking

None.
