# Implementation Plan: The next session says when the handoff wasn't refreshed

**Branch**: `354-stale-handoff-warning` | **Date**: 2026-12-13 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/354-stale-handoff-warning/spec.md`

## Summary

`wfctl end` records a hash of the handoff on its `end` event, and whether it
created the file. `wfctl start` compares the handoff against the branch's last
`end` event and prints one `⚠` line when `end` kept the file and the content
hasn't changed since. The section the session restart appends after a stop is
left out of both hashes. Nothing else changes: `end`'s output, start-session's
routing, and the restart's behavior stay as they are.

## Design records read

- `docs/architecture/design/354-end-records-the-handoff-hash.md`: present,
  `proposed`. The plan follows its Decision. The hash is of the handoff's
  text, with the restart's section stripped, and `wfctl start` is the reader.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: standard library `hashlib` and `json`; `typer` and
`rich` for output, as `start` uses today. No new dependency.  
**Storage**: `events.jsonl` and `session-summary.md` in the branch's state
folder (`wfctl state-dir`). Two new keys on the `end` event.  
**Testing**: `uv run pytest -q`, with a new test file
`tests/test_stale_handoff.py` using the CLI runner the existing session tests
use, and `NO_COLOR` pinned.  
**Target Platform**: Linux and macOS, wherever wfctl runs.  
**Project Type**: CLI.  
**Performance Goals**: One extra read and hash of a file of a few KB in `end`
and in `start`. No measurable cost.  
**Constraints**: `start` and `end` never fail because of the check. A
read error, a decode error, or a malformed event means no warning and no hash.
Minimal-complexity bias.  
**Scale/Scope**: One branch's state folder.

## Constitution Check

The repository has no `.specify/memory/constitution.md`. The gates come from
`AGENTS.md` and the accepted testing policy instead, which Complexity Tracking
records.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/
      tests/`, `uv run mypy`, the release note check, the import check, and
      the walkthrough in `quickstart.md`.
- [x] Complexity is justified: one helper module-level function set in
      `wfctl/session/_session.py`, one reader in `wfctl/evidence/_events.py`,
      and one report function in `wfctl/cli.py`. No new abstraction.
- [x] Ownership is stated: `wfctl end` computes the hash at the stop, since
      only it runs then. `wfctl start` decides staleness, since the agent
      shouldn't judge its own handoff. See `design.md` § Boundaries and
      Ownership.
- [x] Testing policy: each new behavior commits a failing test before its
      code (`docs/architecture/testing-policy.md`).
- [x] Import map: `session` already imports `wfctl.evidence`, and `cli.py` is
      wiring. No new arrow, no baseline line.
- [x] Release note: `changes/354.addition.md`.

## Project Structure

### Documentation (this feature)

```text
specs/354-stale-handoff-warning/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── cli.md
├── test-plan.md
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── session/
│   ├── _session.py      # RESTART_NOTE_HEADING, handoff_digest, read_handoff_digest,
│   │                    #   stale_handoff_since; end() records the two fields
│   ├── _restart.py      # amend_summary_for_late_events uses RESTART_NOTE_HEADING
│   └── __init__.py      # exports stale_handoff_since
├── evidence/
│   ├── _events.py       # last_stop_event; last_stop reads through it
│   └── __init__.py      # exports last_stop_event
└── cli.py               # _report_stale_handoff, called in start_cmd beside
                         #   _report_unfilled_in_flight
tests/
└── test_stale_handoff.py
changes/
└── 354.addition.md
```

**Structure Decision**: The hash helpers sit in `_session.py` beside
`in_flight_unfilled` and `names_no_first_action`, because the code that writes
the handoff is the code that knows its shape. The reader of the last stop sits
in `_events.py` beside `last_stop`, which already reads the same line for
`continued`. `last_stop` is rewritten to call `last_stop_event`, so the two
can't disagree about which line is the last stop (failure family P4). The
restart's heading moves to a constant in `_session.py`, and `_restart.py`
imports it, so the hash and the amend can't drift apart. The import goes
inside `amend_summary_for_late_events`, beside its existing local import of
`write_atomic`, because `_restart.py` runs on every reply end through the
restart hook, and a module-level import would load `_session` and
`wfctl.evidence` on each run.

`stale_handoff_since` returns `None` for an empty handoff and for one where
`names_no_first_action` is true (`data-model.md` § Staleness, conditions 5
and 6). In both, the next session has no first action to quote, so there's
no stale prose to act on. Condition 6 also covers a second `end` over a
scaffold nobody filled, which records `summary_written` false.

## Assumptions checked

1. Only `end` and `amend_summary_for_late_events` write `session-summary.md`
   inside wfctl. Checked by grepping `wfctl/` for the file name: the only
   other hits read it (`_session_report.py`, `cli.py`'s In Flight check).
2. Start-session reports the new line without a skill change. Its step 7
   reports "everything `doctor --session` or `wfctl start` printed that was
   not a ✓", `⚠` lines included. The walkthrough runs `/start-session` over a
   stale handoff to confirm it.
3. A refresh at step 4 changes the file's bytes, since step 4's template
   writes a new `End time` line. The walkthrough compares the two hashes.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution; gates from `AGENTS.md` and `testing-policy.md` | The template asks for gates with a source | Borrowed gates from another project would be false |
