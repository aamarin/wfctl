# Implementation Plan: Review rounds per delivery

**Branch**: `1207-review-rounds-per-delivery` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the three design records it lists

## Summary

wfctl counts review rounds for each delivery of an issue, and the maintainer gets
two commands: one opens the next delivery, and one adds rounds to the current one.

The issue's round tally keeps counting up. A new file beside it records where each
delivery started and what was added. One function turns those into a group's used
rounds and limit, and every local command calls it. The agent's check for an
earlier blocker keeps its own window, which starts only at a person's sign-off,
since opening a delivery accepts nothing. GitHub works out the same two
numbers from the review notes.

A branch renamed to another issue's number keeps the rounds it already ran. wfctl
reads its earlier names from the git reflog and adds the runs stored under them.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None added
**Storage**: `deliveries.json` and `deliveries.lock` in the issue's state folder, a `round.json` file in each new tally folder, a `delivery.json` file in each new run folder, two new fields in `sign-off.json`, and new lines in the review notes
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the import and release note checks
**Target Platform**: Linux and macOS, and GitHub Actions for the `review` check
**Project Type**: CLI
**Performance Goals**: The guard makes no new read, since it lists unreviewed commits and never counts rounds. `review start`, `wfctl status`, and the agent's sign-off each read the branch's reflog once
**Constraints**: An older wfctl has to read every changed file and note without failing. The run records (`run.json`) don't change, since #1182 reads them. #1212 owns `resolve_agent_dir`, `project_state_dir`, `names_no_issue`, and `resolve_round_dir`, so this change edits none of them. Both branches agreed on 2026-12-15 that #1212 also adds a third value to `_rounds_used`, and this change only reads its result. This change checks `WFCTL_STATE_DIR` itself before it reads or writes a delivery record. The earlier names need `resolve_agent_dir` to return a branch's own folder for its old name, which #1212 keeps.
**Scale/Scope**: A few deliveries for each issue, and fewer than 100 rounds

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md` and the
accepted records.

- [x] Validation plan exists: `test-plan.md` gives every requirement a case, and
      `uv run wfctl verify` runs once on committed code.
- [x] Complexity is justified: one new module holds the delivery record. Keeping it
      in `_review.py` would add a second storage format to a file of over 2,400 lines.
- [x] Ownership is stated: `delivery-rounds-follow-branch.md` and
      `review-round-window.md` say wfctl counts, the maintainer authorizes, and the
      `review` check recounts. Each says why the other side can't.
- [x] A failing test is committed before its code (`testing-policy.md`).
- [x] The import map holds: the new module is in the `wfctl/evidence` package, which
      `_review.py` already belongs to, so it needs no baseline line.
- [x] The branch commits `changes/1207.change.md` (`change-carries-release-note`).

## Project Structure

### Documentation (this feature)

```text
1207-review-rounds-per-delivery/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── test-plan.md
├── contracts/
│   ├── cli.md
│   └── review-notes.md
└── tasks.md
```

### Source Code (repository root)

```text
wfctl/
├── evidence/
│   ├── _deliveries.py      # new: the delivery record, its lock, the count rule, and earlier names
│   ├── _prompted.py        # the authorize spelling
│   ├── __init__.py         # exports
│   └── _measure/           # _sources.py, _summary.py, _render.py: authorizations
├── _review.py              # start, sign-off, status, and the cap refusal
├── _review_notes.py        # delivery and authorization lines, and the recount
├── _review_gate.py         # the authorize command is person-only
├── _evidence.py            # the capped reason and remedy in status
├── guard/_hook.py          # the pre-check reads "authorize"
├── cli.py                  # the two commands, messages, and note writes
└── agents/
    ├── codex/rules/wfctl.rules
    └── skills/             # fanning-out-code-review, opening-a-change

tests/
├── test_review_deliveries.py       # new: the record, the count, and #1079
├── test_review_authorize_cli.py    # new: both commands
├── test_review_rename.py           # renames and copies to another issue
├── test_review_notes.py
├── test_review_gate.py
├── test_prompted_rules.py
└── test_measure_summary.py

THREAT_MODEL.md, AGENTS.md, README.md, docs/reference.md, changes/1207.change.md
```

**Structure Decision**: `_deliveries.py` owns the file format, the rule for used
rounds and limit, and the reflog read behind it. `_review.py` keeps the run records and asks `_deliveries.py` for a
group's standing. `cli.py` writes the notes, as it does for a sign-off today.

## Delivery Order

1. The delivery record and the count rule, with the #1079 sequence as the first
   failing test.
2. `review start`, status, and the agent's sign-off use the count rule. The blocker
   check keeps the window that starts at the person's sign-off.
   The earlier names come right after, in the same function, with the rename of a branch
   at 4 of 4 to another issue's number as their first failing test. The agent's sign-off
   refuses on such a branch.
3. The guard, the `ask` rule, and the Codex rule cover `review authorize`. This
   comes before the command, so no commit has a command nobody guards.
4. The two authorize commands.
5. The review notes, which name the issue, and the GitHub recount.
6. The measurement.
7. The threat model, docs, skills, and release note.

## Risks

| Risk | How the plan handles it |
|---|---|
| An issue with rounds and no record is mistaken for a lost record | Only a tally folder that names a delivery makes a missing record an error |
| A crash between writing the record and the round | The record is written first. A record with no round is valid, and the reverse would refuse |
| #1212 changes how the round folder is found | The split is under Constraints. Whoever merges second rebases and reruns both sets of round tests, including a rename at the cap with `WFCTL_STATE_DIR` set |
| Opening a delivery hides an earlier blocker from the agent's sign-off | `last_run_blocker` counts its window from the person's sign-off alone, and a test opens a delivery after a first group's blocker |
| A git release changes the reflog's wording | A test renames and copies a real branch, so it fails rather than missing the rename |
| #1212 moves the folder a renamed branch left behind | The rename test also runs with `WFCTL_STATE_DIR` set, and whoever merges second runs it |
| #1182 changes the measure files too | It adds its own record kind, and this change adds an event's fields. Whoever merges second reruns both sets of measure tests |
| The shared `wfctl` can't be reinstalled, so Claude Code's prompt can't be tried here | Tests cover the guard and the rules. The maintainer tries the prompt once the tool is reinstalled, and the PR says it wasn't run |
