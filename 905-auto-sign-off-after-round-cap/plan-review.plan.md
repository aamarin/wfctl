# Implementation Plan: Auto-approve signs off once the round cap ends the review

**Branch**: `905-auto-sign-off-after-round-cap` | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/905-auto-sign-off-after-round-cap/spec.md`

## Summary

Under auto-approve, `wfctl review agent-sign-off --head <sha>` signs off on the branch's tip once every group that owes commits has used the trunk's round cap with no blocker in its completed last round. The sign-off is stored in `reviews/agent-sign-off.json`, apart from the person's, so it covers commits without opening a round window, and writes `signed off by auto-approve` to the review notes. The notes reader counts that line only after recounting the rounds from the notes. The default cap goes from 3 to 4, and the review skill and `opening-a-change` tell the agent to file unfixed findings before running it.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: typer, rich; no new ones
**Storage**: the branch's state directory (`reviews/agent-sign-off.json`) and git notes under `refs/notes/wfctl-review`
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, through `wfctl verify`
**Target Platform**: Linux and macOS shells, GitHub Actions for the `review` job
**Project Type**: CLI
**Performance Goals**: the recount adds one pass over the branch's noted commits, which `coverage_from_notes` already reads
**Constraints**: `_review` and `_review_notes` import nothing that loads typer or rich, since the guard imports them; minimal-complexity bias
**Scale/Scope**: one new command, one new state file, one new note line, two skill edits

## Design records

- `docs/architecture/agent-signs-off-at-round-cap.md` (accepted, level 2): the six checks, the failed-check outcomes, the threat model, and the default of 4.
- `docs/architecture/design/905-agent-sign-off-own-file.md` (proposed, level 3): the separate state file and the recount in the notes reader.

## Constitution Check

This repository has no `.specify/memory/constitution.md`. The gates come from `AGENTS.md`'s definition of done and the accepted records, recorded here as the substitution.

- [x] Validation plan exists: `wfctl verify` runs pytest, ruff, mypy, the release note check, and the import check, and `test-plan.md` names each new test.
- [x] Complexity is justified: one new state file and one new function in the notes reader, each argued in `905-agent-sign-off-own-file.md` against a one-file baseline.
- [x] Ownership is stated: wfctl computes whether the review ended, from the trunk cap, the round counts, and the last run's reports; CI's `check reviews` computes whether the line counts, from the notes; the user owns the grant. The agent computes none of them, since ending the review is always cheaper for it.
- [x] Imports follow the Context Map: every touched module is in the `evidence` context or is `cli.py`, so no new arrow or baseline line.
- [x] A release note: `changes/905.change.md`, since the default cap changes for existing users.

## Project Structure

### Documentation (this feature)

```text
specs/905-auto-sign-off-after-round-cap/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── test-plan.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── _review_config.py     # DEFAULT_ROUNDS = 4
├── _review.py            # agent sign-off file, coverage_from_state, trunk_rounds(trunk=), last-run blocker reader, agent_sign_off_refusal
├── _review_notes.py      # AGENT_SIGN_OFF_LINE, counted_agent_sign_offs, coverage_from_notes appends them
├── cli.py                # review agent-sign-off, check reviews message, check-body finding
└── agents/skills/
    ├── fanning-out-code-review/SKILL.md   # at-cap path under auto-approve
    └── opening-a-change/SKILL.md          # Step 1 cap paragraph
tests/
├── test_review_config.py
├── test_review.py
├── test_review_notes.py
├── test_review_cli.py
├── test_worktree_guard.py
├── test_check_body*.py
└── test_review_fanout_skill.py
changes/905.change.md
```

**Structure Decision**: The checks live in one function in `_review.py`, `agent_sign_off_refusal`, which takes the grant as a boolean so `_review` doesn't import the evidence package, and returns the first refusal as a value with its message and next line. `cli.py` reads the mode, calls it, prints, and writes. The recount lives beside the notes reader in `_review_notes.py`, as research R3 says.

## Phases for tasks

1. Default cap: change `DEFAULT_ROUNDS`, rename its test, and fix tests and docs that assume 3 (AGENTS.md's "the default is 3" lines, the review skill's example header).
2. State: `agent_sign_off_path`, `agent_sign_off`, `agent_signed_off`, and `coverage_from_state(..., agent=True)` returning the agent tip, with `review sign-off` and its `--group` form passing `agent=False` (research R3a). Tests C13, C23, C25.
3. Check: `last_run_blocker(agent_dir, group)` over the latest completed run in the window of every required group (research R4), and `agent_sign_off_refusal(...)` returning the first failed row of the contract's table. Tests C3 to C11, C24, C5b.
4. Notes: `trunk_rounds(trunk=)`, `agent_sign_off_counts` and `counted_agent_sign_offs` in `_review_notes.py` with the window and first-group rules pinned in research R3, and `coverage_from_notes` appending the counted tips. Tests C14 to C16.
5. Command: `review agent-sign-off` in `cli.py`, in the contract's order: `_refuse_unprotected`, mode, grant, head, repair, then the checks, then the local recount, then the file, the event, the note, and the send. Tests C2, C12, C8, C26, C27, C28.
6. `review start`'s cap refusal under auto-approve (research R4b). Test C29.
7. Guard: a test that the guard leaves the command alone in auto mode (C18).
8. check-body: `_agent_sign_off_findings`. Test C17.
9. Skills: the at-cap path in `fanning-out-code-review` and `opening-a-change`, and a skill-text test (C19), then `uv run wfctl install-skills` and the walkthrough (C20).
10. Release note, `AGENTS.md`'s review section, and the level-3 record's `review sign-off` exception.

## Complexity Tracking

No gate is violated. The constitution substitution is recorded under Constitution Check.
