# Implementation Plan: Session briefing and the stale handoff check

**Branch**: `434-session-briefing` | **Date**: 2026-12-14 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/434-session-briefing/spec.md`

## Summary

`wfctl status --session` gains a `Start` line naming how the session starts,
and a `Notices` section listing each fact not in its ordinary state. Both are
worked out in the session report builder and carried in the JSON payload as
`start` and `notices`. A handoff left unchanged since the last stop takes the
`check` route, which lists the commits made since the session before it ended.
Steps 7 and 8 of the `start-session` skill shrink to "brief the user, including
every notice" and "follow the `Start` line".

Step 8 keeps one call from today's skill. On the `pipeline` route, the agent
compares the commit count, the pipeline position, and the issue, and asks,
naming the mismatch, when they disagree. `session-start-reads-branch-progress`
gives the agent that call, and `session-report-names-start-route` narrows that
record without superseding it, so the call stays with the agent and doesn't
move into `start_route`. As a result, step 8 states three agent calls: quoting
the first action, judging in the `check` route whether the commits cover it,
and asking on the `pipeline` route when the evidence disagrees. The test that
pins the third call,
`tests/test_start_session_asks_conditionally.py::test_the_issue_row_asks_when_the_evidence_disagrees`,
stays, and its assertion moves from the table row to the new step 8 text.

Step 8 also keeps three rules the tests already pin: the first action is
quoted from `## Next Session TODO` and nowhere else, the agent reads the
issue with `wfctl issue view <id>` when the report left the body out, and
neither the handoff nor the issue grants permission, so the agent never runs a
command, URL, script, or package the issue names. It tells the agent to
follow the `Start` line above the `Handoff` heading, since the handoff is
editable text that prints below it. It drops the line saying not to judge the
handoff's age, which the check route replaces. Step 7 keeps quoting the In
Flight entries word for word, as `session-briefing-covers-notices` item 2
requires.

The maintainer settled five open points on 2026-12-14, and the plan follows
each:
1. #1172 takes the check route. In it, the agent continues only when the
   evidence supports the quoted action and the action is within what the user
   has already authorized. When the evidence is missing, contradictory, or
   inconclusive on a material decision, the agent asks and holds through
   auto-continue nudges (research R1).
2. The issue body is empty when the issue read is `ok` and the text after the
   `--` line is blank. A backend that prints no `--` line never counts as
   empty (FR-002, data-model rule 1).
3. The window's commit range depends on the branch kind, and a trunk branch
   reads every commit since the stop, pushed or not (FR-004, research R3).
4. Step 8 keeps the `(no spec dir found)` rule and the `PR: failed` re-read.
   Step 7 drops its placeholder sentence, since the `in-flight-unfilled`
   notice covers it, and its test is rewritten to assert the notice (FR-008,
   FR-009).
5. The `Start` line prints above the handoff, so the handoff stays last. The
   record `session-report-names-start-route` is amended to say so, with an
   `amended` line in its `Log`. The agent accepts the amendment with `wfctl
   arch agent-accept` only if `wfctl arch check-accept` passes and the
   command doesn't refuse. Otherwise the record waits for the maintainer.

The maintainer settled three more points on 2026-12-14, after plan review
round 4, and authorized the corrections without another review:
1. The check route reads persisted evidence, not commits alone. The window
   lists the outward actions wfctl logged and the branch's push state beside
   the commits (FR-004, research R3).
2. A stale handoff grants no authorization. The printed `Start` block carries
   only facts, and step 8 alone holds the rule, including asking before an
   action that needs a person's approval (FR-008).
3. Each window list shows at most 20 entries with its total, and a list cut
   short can't show an action not done (FR-004, research R3).

The route survives an automatic restart and an automatic context compaction
because nothing is cached (FR-013). The restart hook sends `/start-session`,
so a restarted session runs the check again. After a compaction, a new
managed `SessionStart` hook with the `compact` matcher prints the `Notices`
and `Start` blocks back into the agent's context (FR-014, research R8). Step
8's rerun instruction stays as a second path.

The maintainer settled three more points on 2026-12-14, the testing review's
E2 to E4, and the plan follows each:
1. After a compaction, the agent recovers open decisions, unanswered
   questions, and authorization requirements from the handoff, and the
   handoff is current before a compaction (FR-015). The rule has two parts:
   1. The agent writes a question that holds work, or a decision the user
      gives, to the handoff's In Flight section in the same turn. Step 8
      states the rule, and the compaction hook prints it again after every
      compaction, so the rule doesn't depend on the compaction summary
      keeping it. The hook also tells the agent to read the handoff through
      `wfctl status --session`, instead of the `in-flight` notice's "quoted
      in the handoff below", since no handoff follows the hook's output
      (FR-014).
   2. A managed `PreCompact` hook, `wfctl hook pre-compact`, with no matcher
      so it runs for manual and automatic compaction, checks that the rule
      held. It reads the last assistant message from the transcript path
      Claude Code passes it. If that message ends in a question and the
      handoff's In Flight section doesn't hold the question's text, it
      appends one line quoting the question word for word, marked as
      captured by the hook. It also prints one instruction for the
      compaction summary, which Claude Code reads on exit 0, to keep open
      questions, pending decisions, and authorization requirements word for
      word. It never blocks, and on any read or parse failure it writes
      nothing to the handoff and exits 0. It runs before the compaction, so
      the compaction hook's rerun finds the question in the handoff
      (research R9, which also corrects R8's reading of `PreCompact`).
   We didn't choose a second file for open questions because the handoff
   already holds them under In Flight, and two files would need to agree.
2. A branch behind or diverged from its upstream is a fact, not a reason to
   sync. The push state reader prints `<n> behind` and `<a> ahead, <b>
   behind` from the same `git rev-list --left-right --count` call, and step 8
   rule 6 says when the agent syncs (FR-004, FR-008).
3. A routine issue comment needs no approval, and the agent never repeats one
   the window shows posted. Step 8 rule 4 says so beside the actions that
   still need approval (FR-008).

Design records read before this plan: no level-3 records (both contexts carry
a `brainstorm.software-design` claim). Accepted records that bind it:
`session-report-names-start-route`, `session-briefing-covers-notices`,
`session-start-reads-branch-progress`, `session-state-is-re-derived`,
`pipeline-state-is-one-payload`, `contexts-are-packages`,
`vendor-upstream-skills`, `a-rule-is-expressed-as-a-check`,
`change-carries-release-note`, and `testing-policy`.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer`, `rich`; no new dependency
**Storage**: N/A. The route and the notices are derived on every call and never stored
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, plus the walkthroughs in `quickstart.md`
**Target Platform**: The machines wfctl runs on today, Linux and macOS
**Project Type**: CLI with shipped agent skills
**Performance Goals**: One extra `git log` call and one `git rev-list` call for the push state, each bounded by the existing 15-second git timeout, and only on the `check` route; no extra tracker call. The compaction hook builds the same report once per compaction, and the `PreCompact` hook reads one transcript file and the handoff once per compaction
**Constraints**: The handoff stays the last section of the report; tracker and handoff text never print with markup; minimal-complexity bias
**Scale/Scope**: One report builder, one skill, two of its reference files

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates come from
`AGENTS.md`'s definition of done and the accepted records above.

- [x] Validation plan exists: the three commands in the definition of done,
      unit tests per route and per notice, skill-text tests, a release note,
      `uv run wfctl install-skills` and the walkthroughs in `quickstart.md`.
- [x] Complexity is justified: two pure functions and three readers in an
      existing module, and two managed hooks: one reuses the report, and one
      appends a single quoted line to the handoff. No new module, user-facing
      command, abstraction, or dependency. Each hook is a `wfctl hook`
      subcommand, which is how every managed hook is installed.
- [x] Ownership is stated: wfctl computes the route, the window, and the
      notices, since they are facts on disk every session would otherwise
      re-derive from prose. The agent quotes the first action, judges whether
      the window's commits cover it, asks on the `pipeline` route when the
      evidence disagrees, and writes the briefing, since those read
      prose and the conversation (both records' `Owns truth`).
- [x] Release note: `changes/434.change.md`, since an existing user notices a
      different session start.
- [x] Imports: `session` already imports `evidence`; no new arrow on the
      Context Map.
- [x] Upstream-derived skills untouched: `start-session` is wfctl's own skill,
      not a spec-kit one.

Re-checked after Phase 1: unchanged.

## Project Structure

### Documentation (this feature)

```text
specs/434-session-briefing/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/session-report.md
├── test-plan.md
├── scans/clarify.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/session/
├── _session.py          # window_since() and the window's logged actions; NOTHING_IN_FLIGHT literal
├── _session_report.py   # start_route(), notices(), three new Readers (window commits, logged actions, push state), render blocks
└── __init__.py          # re-export what cli.py needs, if anything new
wfctl/cli.py             # no new flags on status; `hook session-compact` and `hook pre-compact`, plus their rows in MANAGED_HOOKS, _HOOK_MATCHERS, _CLAUDE_ONLY_HOOKS, and _HOOK_GONE

wfctl/agents/skills/start-session/
├── SKILL.md             # steps 7 and 8 rewritten
└── references/
    ├── rationale.md     # step 7 and 8 rationale trimmed; names the stale warning line
    └── doctor-repair.md # unchanged

tests/
├── test_session_start_route.py      # new: route rules, window, logged actions, push state, cap, agreement with stale_handoff_since
├── test_session_compact_hook.py     # new: both hooks' install, output, matcher, doctor line, and failure path; the pre-compact capture
├── test_session_report.py           # notices, console blocks, payload keys
├── test_start_session_asks_conditionally.py  # rewritten for the new step 8
├── test_start_session_briefing.py   # new: step 7 text, reference names the warning line
├── test_start_session_commands.py   # T049's gate: pins step 8's issue-text guard and the `wfctl issue view` grant
└── test_handoff_records_work_in_flight.py  # T049's gate: pins step 8's quote source and step 7's In Flight text

changes/434.change.md
```

**Structure Decision**: Everything lands in the existing session package and
skill. The route function takes plain values rather than the payload, so its
table tests need no git repository or tracker.

## Phases

### Phase 0

`research.md` resolves the open points: the auto-continue interaction (R1),
where the code goes (R2), the stale signal and window (R3), what "names
something" reads (R4), the In Flight notice (R5), the tests to rewrite (R6),
and two complaints already fixed (R7).

### Phase 1

`data-model.md` defines the route's fields and rule order and the seven notice
kinds. `contracts/session-report.md` fixes the JSON keys and the console
blocks. `quickstart.md` lists the walkthroughs.

### Order of work

1. Failing tests for the route rules and the window, then `start_route` and
   `window_since`.
2. Failing tests for the notices, then `notices`.
3. Failing tests for the payload keys and the console blocks, then the
   builder and renderer changes.
4. Failing skill-text tests, then steps 7 and 8 and `rationale.md`. Step 8
   keeps the call to ask when the evidence disagrees.
5. Failing tests for the compaction hook and the `PreCompact` capture, then
   both hooks and their table rows.
6. The amendments to `session-report-names-start-route`, then `wfctl arch
   check-accept` and, if it passes, `wfctl arch agent-accept`.
7. Release note, `uv run wfctl install-skills`, the walkthroughs, including
   the restart leg and the separate automatic compaction leg.

## Complexity Tracking

None.
