# Implementation Plan: The session restart runs the command it sends, or says why it can't

**Branch**: `1107-restart-send-misfire` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

The restart hook checks whether `wfctl end` would refuse this conversation
before it starts a restart. If `end` would refuse, the hook sends nothing and
shows one notice naming the next step (User Story 1). The existing `hold` notice
gets its next step too (User Story 3). Then the sender changes how it delivers
text through `workmux send`, so the pane runs exactly the command sent (User
Story 2). The delivery is picked by a real-pane walkthrough during
implementation, and User Story 2 ships only if a delivery passes it.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: standard library; `typer` and `rich` in `cli.py` only. No new dependency.
**Storage**: the branch's `events.jsonl` in the wfctl state folder, read and appended as today
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `.github/scripts/check_imports.py` through `wfctl verify`, and the real-pane walkthroughs C8 and C9
**Target Platform**: Linux and macOS, with Claude Code in a workmux tmux pane
**Project Type**: CLI with managed hooks
**Performance Goals**: no added cost on a reply end under the threshold. Over it, one more event-log read on the begin branch only.
**Constraints**: `_restart.py` imports only the standard library, `wfctl.core`, `wfctl.evidence`, and modules inside `wfctl.session`, so a reply end never loads the CLI. Sends go through `workmux send` only. Minimal-complexity bias.
**Scale/Scope**: one decision kind, one predicate, two notice strings, and the sender's `workmux` arguments

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` and the accepted records instead, as Complexity Tracking notes.

- [x] Validation plan exists: the three commands in `AGENTS.md`'s definition of
      done, the cases in `test-plan.md`, and walkthroughs C8 and C9.
- [x] Complexity is justified: one callable, one predicate, and one decision
      kind. The record compares them with the no-new-structure baseline.
- [x] Ownership is stated: the event log stores the holder relation,
      `evidence.session_open_for` computes it, and `wfctl end` decides whether
      to refuse. The hook reads all three and computes nothing new, since it
      can't decide ownership without becoming a second authority beside `end`
      (`wfctl arch none --context session-continuity`, recorded).
- [x] Imports follow the Context Map: the new code lives in `wfctl.session`,
      and `cli.py` imports it through the package (`check_imports.py`).
- [x] Every change commits a release note: `changes/1107.fix.md`.
- [x] A failing test first for each new behavior (`testing-policy.md`).
- [x] Sends stay inside workmux (`a-client-attaches-to-a-runtime-it-never-owns.md`).

Re-checked after Phase 1: all pass. `data-model.md` adds no state beyond one
decision kind in the existing event log.

## Design records

- `docs/architecture/design/1107-restart-checks-end-refusal-first.md`: resolved
  and read. R1 and the data model follow it.

## Project Structure

### Documentation (this feature)

```text
<spec root>/1107-restart-send-misfire/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/restart-notices.md
├── test-plan.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/session/
├── _session.py         # adds end_refuses(holder)
├── __init__.py         # exports end_refuses through the lazy table
├── _restart.py         # find_holder in decide, HOLD_SESSION, the two notices, run_hook wiring
└── _restart_send.py    # the workmux arguments the C8 walkthrough picks
wfctl/cli.py            # end_cmd refuses through end_refuses
docs/reference.md       # the Stop hook row lists the new hold-session notice
tests/
├── test_restart_decide.py    # C1, C2, C3, C6, C11
├── test_restart_hook_cli.py  # C5
├── test_session_is_open.py   # C4
└── test_restart_send.py      # C7
changes/1107.fix.md
```

`end_cmd` keeps its early `session_started` check, so a branch with no `start`
still prints `_NO_SESSION` without building a report. After it builds the
report, it reads `report.session_holder` and refuses through
`end_refuses(report.session_holder)`, choosing `_HELD_ELSEWHERE` for `other`.
`_restart.py`'s module docstring, which lists what the module may import, gains
`wfctl.session._session`.

**Structure Decision**: everything stays in `wfctl/session/` beside the restart
code it changes, plus `end_cmd` in `cli.py`. The predicate goes in `_session.py`
rather than `_restart.py`, because `end_cmd` uses it and `_restart.py` is the
hook's fast-path module.

`wfctl/agents/skills/end-session/SKILL.md` says the hook "types
`/end-session restart`". That stays true under every R3 candidate, so the skill
changes only if C8 picks a delivery that the sentence no longer describes.

## Order of work

1. User Story 1: the predicate and `end_cmd` (C4), then `find_holder` and
   `hold-session` in `decide` (C1, C2, C3, C11), then `run_hook` (C5).
2. User Story 3: the `hold` notice (C6).
3. User Story 2: walkthrough C8 picks the delivery, then the sender (C7), then
   C9. If no delivery passes C8, User Story 2 stops there, and the PR
   references #1107 (spec Clarifications).

User Stories 1 and 3 don't depend on the walkthrough, so they land first, in
the order the handoff ranks them.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md`, not a constitution | This repository has no `.specify/memory/constitution.md` | Inventing gates with no source would be decorative |
