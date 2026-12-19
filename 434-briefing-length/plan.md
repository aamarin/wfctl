# Implementation Plan: Session briefing says what matters

**Branch**: `434-briefing-length` | **Date**: 2026-12-18 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `434-briefing-length/spec.md` in the spec root

## Summary

The `/start-session` briefing stops copying the handoff's In Flight entries to
the user and asks an open question once. The change is mostly prose: steps 7
and 8 of the `start-session` skill, its `references/rationale.md`, and item 2 of
the record `session-briefing-covers-notices`. The only code change is one
string, the In Flight notice `wfctl status --session` prints, which drops the
word "quoted". Tests that assert the old sentences change first and fail, then
the text changes to make them pass. #1209's second acceptance criterion is
edited to match.

## Technical Context

**Language/Version**: Python 3.11+, and Markdown skill text under `wfctl/agents/`
**Primary Dependencies**: none added; `typer` and `rich` as today
**Storage**: N/A. The handoff stays the file `session-summary.md` in the state dir
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`,
plus live walkthroughs of `/start-session` from an installed tree
**Target Platform**: any host that runs the `start-session` skill. The walkthroughs run on Claude Code
**Project Type**: CLI with shipped agent skills
**Performance Goals**: steps 7 and 8 stay under 4424 bytes (FR-004), since every
session start reads them, and so does every automatic restart
**Constraints**: the five places that state the quoting rule change in one
branch, and minimal-complexity bias
**Scale/Scope**: one skill, one reference file, one record, one printed line,
four test files, one issue edit

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` and the accepted records in force, as Complexity Tracking
records.

- [x] Validation plan exists: the three definition-of-done commands, the unit
      tests in `test-plan.md` (C1 to C7, C10, C13), and the walkthroughs C8, C9,
      C11, and C12.
- [x] Complexity is justified: the change adds no abstraction, infrastructure,
      or dependency.
- [x] Ownership is stated: the change adds no state or derived value. wfctl
      still decides which facts are notices, and the agent still decides how to
      say them (`session-briefing-covers-notices.md`).
- [x] `testing-policy.md`: each changed test is committed failing before the
      text that makes it pass.
- [x] `vendor-upstream-skills.md`: `start-session` is wfctl's own skill, not one
      derived from upstream, so it's edited in place.
- [x] `change-carries-release-note.md`: the branch adds `changes/434.change.md`,
      since an existing user notices a shorter briefing.
- [x] `session-briefing-covers-notices.md`: amended on this branch, and the
      maintainer accepts the amendment before the PR opens.

## Design records

`design.md` lists no level-3 record, and its `## Software design decisions`
section says why in one line. The accepted records in force for
`session-continuity` and `agent-host` were read with `wfctl arch context`. The
ones this change touches are `session-briefing-covers-notices` (amended),
`session-report-names-start-route` (routes unchanged), and
`question-holds-unattended-run` (the hold on an open question unchanged).

## Changes

### 1. Tests first (commit, failing)

1. `tests/test_start_session_briefing.py`
   1. Replace `test_step_seven_quotes_in_flight_word_for_word` with
      `test_step_seven_summarizes_in_flight_instead_of_copying_it` (C1). It
      asserts the new sentence, that decisions, limits, and questions are named,
      and that step 7 holds no "word for word".
   2. Add `test_an_open_question_is_asked_once_on_every_route` (C3). It checks
      that step 7 ends on an open question once, that the "From the handoff"
      and "Check the handoff" items each say "unless it's an open question",
      and that the "Before you ask" bullet ends the briefing on the question
      with `waiting for a reply` named.
   3. Add `test_the_rationale_gives_the_reason_for_the_summary` (C4).
   4. Add `test_the_record_no_longer_asks_for_in_flight_word_for_word` (C5),
      reading item 2 of the record and its last `Log` line.
2. `tests/test_handoff_records_work_in_flight.py::test_start_session_reports_what_was_in_flight`
   asserts the new step 7 sentence (C2).
3. `tests/test_session_report.py`, the `in-flight` row of the notice
   parametrization, expects "In Flight has 2 entries from the last session, in
   the handoff below" (C6).

The record's item 2 and `Log` line were committed during brainstorm (0065529),
so C5 passes when it lands. Its row in `Implementation` says so, and why: the
record is the design decision, and brainstorm commits records before the code.

### 2. Skill text and code (commit, passing)

1. `wfctl/agents/skills/start-session/SKILL.md`. The wording below was drafted
   and measured before tasks: steps 7 and 8 go from 4423 to 4419 bytes, under
   FR-004's limit of 4424.
   1. Step 7 (FR-001, FR-002): "When a notice says In Flight has entries, quote
      them word for word." becomes "Summarize In Flight, keeping its decisions,
      limits, and questions. End on an open question, once."
   2. Step 8, "From the handoff" (FR-003): "Quote its first action and start on
      it." gains ", unless it's an open question".
   3. Step 8, "Check the handoff" (FR-003): "Quote its first action" gains ",
      unless it's an open question".
   4. Step 8, "On every route" (FR-002, and which message carries the
      question): the bullet "If the report shows `waiting for a reply`, repeat
      the question once and hold." is removed, and the "Before you ask" bullet
      ends "End the briefing on it, `waiting for a reply` too." So the agent
      runs `wfctl ask` first, then sends the briefing that ends on the
      question, and no later message in the turn repeats it. The "After you
      ask, hold" bullet keeps the hold.
   5. Two cuts pay for the rest, and neither drops a rule:
      1. "Ask only for what you need, with a `?`." in the "Before you ask"
         bullet, about 45 bytes. The same bullet sends the agent to
         `references/asking-the-user.md`, which states it in full.
      2. "which `git log` shows" in item 1 of "To check a handoff", about 29
         bytes. It names a tool, and the rule beside it stays.

   The "Ask" route keeps its text. When the default it offers is an open
   question, step 7's "End on an open question, once" applies, as the
   2026-12-18 clarification says.

   The record `session-report-names-start-route` says a stale handoff's action
   is offered "with the quoted action as the default". Its routes and ownership
   don't change, and the quoted action there is one that isn't a question, so
   the record isn't amended.
2. `wfctl/agents/skills/start-session/references/rationale.md`: the paragraph
   "In Flight is quoted word for word" becomes "In Flight is summarized, not
   copied", giving the 2026-12-16 regression as the reason and saying the agent
   still reads every entry and gives the detail when asked. A paragraph is
   added beside "A hook doesn't end the wait for an answer", saying why an open
   question is asked once.
3. `wfctl/session/_session_report.py`: the `in-flight` notice text drops
   "quoted".

### 3. Outside the code

1. `changes/434.change.md`, through `uv run towncrier create`.
2. #1209's second acceptance criterion, edited with `wfctl issue edit`, to ask
   that the restarted session state the decision and hold on it (FR-008). The
   edit runs after the PR opens, so #1209 never describes a rule the skill
   doesn't ship, and the PR body quotes the criterion's old text. The host's
   permission layer may ask the user first. If the PR is abandoned, the old text
   goes back from the PR body.
3. `uv run wfctl install-skills --agent claude`, then the walkthroughs in
   `quickstart.md`, after the user approves their cost.

## Project Structure

### Documentation (this feature)

```text
434-briefing-length/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── in-flight-notice.md
├── test-plan.md
├── agreed-scope.md
├── exceptions/
├── scans/
└── tasks.md             # written by /speckit.tasks
```

### Source Code (repository root)

```text
docs/architecture/
└── session-briefing-covers-notices.md      # item 2 and Log, done in 0065529

wfctl/
├── agents/skills/start-session/
│   ├── SKILL.md                            # steps 7 and 8
│   └── references/rationale.md
└── session/_session_report.py              # the in-flight notice text

tests/
├── test_start_session_briefing.py
├── test_handoff_records_work_in_flight.py
└── test_session_report.py

changes/
└── 434.change.md
```

**Structure Decision**: the change stays in the files that state the rule
today, and adds none.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and the accepted records, not a constitution | The repository has no constitution | A gate with no source is decorative, as the template says |
