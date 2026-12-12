# Implementation Plan: An issue or PR filed through wfctl can carry a new SVG drawing

**Branch**: `1090-issue-svg-attach` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

wfctl gains one attach operation for issues and PRs. The tracker config maps an `attach` verb in both its `verbs` and `changes` sections, and the GitHub backend maps it to `gh issue edit` and `gh pr edit` with `--attach`. wfctl checks the drawing and the backend's verbs before writing anything, runs `attach` after `create` or `edit`, reads the body back through `content`, and reports one of eight outcome codes. The `writing-an-issue` skill sends a new SVG to `--attach`.

The design records are `docs/architecture/backend-tracker-attaches-drawings.md` (accepted by the agent under auto-approve) and `docs/architecture/design/1090-attach-after-write.md` (proposed). Both were read before this plan was written.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer` and `rich`, already used. No new dependency.
**Storage**: a temporary body file per attach, under the system temp folder, removed when the attach ends.
**Testing**: `uv run pytest -q` with a fake backend that records its argv, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl tracker-check github`, and two end-to-end checks against GitHub (test plan C1 and C16).
**Target Platform**: any host wfctl runs on, since the verb runs as an argv with no shell.
**Project Type**: CLI
**Performance Goals**: an attach of up to 10 MB finishes within the 120-second timeout (research R5).
**Constraints**: wfctl never parses tracker output (`tracker-reads-report-failure.md`), and `tracker` may import no context (`docs/architecture/domain/wfctl.md`). Minimal-complexity bias.
**Scale/Scope**: one drawing per command; issues and PRs on the GitHub backend.

## Constitution Check

This repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records, as the template asks.

- [x] Validation plan exists: the commands above, plus the cases in `test-plan.md`.
- [x] Complexity is justified: one new module in `tracker`. `_tracker.py` holds config resolution, and the attach operation runs on top of it (research R7).
- [x] Ownership is stated: the backend uploads and rewrites the reference; wfctl checks the drawing, reads the body back, and decides the outcome; the skill draws the SVG and writes its alt text (`backend-tracker-attaches-drawings.md`, Owns truth).
- [x] Imports follow the Context Map: `_attach.py` imports only `_tracker.py` and the standard library. The CLI records the outward action through a callback, as `dispatch` does today.
- [x] A release note: `changes/1090.addition.md`.
- [x] Skills are exercised: `uv run wfctl install-skills`, then the commands `writing-an-issue` and `scaffold-tracker` name (test plan C18).

## Project Structure

### Documentation (this feature)

```text
1090-issue-svg-attach/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── tasks.md              # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── tracker/
│   ├── __init__.py                      # re-export attach, preflight, check_drawing, AttachResult
│   ├── _attach.py                       # new: checks, temporary body, attach + read-back, outcome
│   ├── _tracker.py                      # ALLOWED: verbs.attach; ALLOWED_CHANGES: attach, content;
│   │                                    #   _REQUIRED for both attach entries (recording is in _attach.py)
│   └── backends/github/github.json      # verbs.attach, changes.attach, changes.content
├── cli.py                               # issue: attach verb, --attach/--alt/--body-file;
│                                        #   change: attach verb; change-attach recorder
└── agents/skills/
    ├── writing-an-issue/                # drawing rule sends a new SVG to --attach; allowed-tools
    └── scaffold-tracker/                # verb table lists attach (both) and changes.content

tests/
├── test_tracker_attach.py               # new: every unit and integration case in test-plan.md
│                                        #   except C3, C13, and C14
├── test_tracker.py                      # C9 if validate_config cases sit better there
├── test_github_tracker_scripts.py       # C13
└── test_skill_cross_references.py       # C3, C14

changes/1090.addition.md
```

**Structure Decision**: the attach operation is one module in the `tracker` package, since that package already translates the issue and change verbs and both commands call it. `cli.py` only parses options and prints the outcome line.

## Implementation notes

1. `check_drawing(file, alt, body, body_dir)` returns `invalid` with the rule, or the drawing's absolute path and the reference's original target. It runs before any backend call, for every command (data-model.md, Drawing).
2. `preflight(repo_root, section)` resolves `attach` and `content` with `_resolve_read` and returns `unsupported`, `no-tracker`, or `bad-config` when either can't run. `create --attach` and `edit --attach` call `check_drawing` and `preflight` before `create` or `edit` runs, and so do `issue attach` and `change attach` before their first backend call.
3. `attach(repo_root, section, item, drawing, body, wrote)` writes the body to a 0600 temporary file with the target replaced by the absolute path (research R2, R11), runs `attach` with a 120-second timeout, then runs `content`, takes the body after the first blank line (research R8), and computes the outcome. It removes the temporary file in a `finally`.
4. `issue create --attach` captures `create`'s stdout to find `item`, and still prints it (research R4). `dispatch` prints stdout and discards it today, so the create path calls `_run_write` with a capture flag or a new sibling, without changing what the other verbs print. A `create` that exits non-zero with a first line reports `failed` and the retry command and runs no `attach` (research R9).
5. `attach` calls `wrote("attach")` only on `shown`. The issue command's recorder writes `issue-attach`, and `change attach` passes a recorder that writes `change-attach`.
6. The retry line names the file's absolute path and the alt text, quoted for a POSIX shell with `shlex.quote`, and the body file's absolute path when the command was given one (contracts/cli.md, Output).
7. `--security` on `create --attach` and `edit --attach` refuses before anything runs, as today. `issue attach` and `change attach` take no `--security` (research R11).
8. The `scaffold-tracker` skill states what `attach` relies on from `create` and `content` (contracts/cli.md), and the level-3 record `1090-attach-after-write` names the `create` contract under Consequences.

## Follow-up

The line in `opening-a-change` that tells the agent to attach a PR drawing waits for #1109. Decompose files it as its own issue.

## Complexity Tracking

No violations.
