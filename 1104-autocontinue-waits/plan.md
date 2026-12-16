# Implementation Plan: An unanswered question stops an unattended run

**Branch**: `1104-autocontinue-waits` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

Under auto-approve, the agent's question to the user stops the run until the
user replies. The auto-continue Stop hook reads the agent's last message and
logs a `question` event. `wfctl status` reports the open question as an
`approval` hold in `attention`, and the hook already lets a stop through on any
`attention`. The prompt hook marks which prompts are replies, so a restart or a
subagent's report can't close the question.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: typer and rich, both already used. Nothing is added.  
**Storage**: the branch's `events.jsonl`, which is append-only  
**Testing**: pytest, ruff, and mypy through `uv run wfctl verify`  
**Target Platform**: Linux and macOS, as a Claude Code Stop and UserPromptSubmit hook  
**Project Type**: CLI  
**Performance Goals**: with auto-approve off, the Stop hook still runs no status
command and writes nothing. With it on, the hook reads the event log one more
time per stop.  
**Constraints**: every hook path exits 0, no model call, no new pipeline step,
no new command, and the status payload stays at version 1.5  
**Scale/Scope**: four Python files, two skills, `AGENTS.md`, and three test files

## Constitution Check

The repository has no `.specify/memory/constitution.md`, so these gates come from
the template and the accepted records.

- [x] Validation plan exists: `test-plan.md` names a case for each obligation,
      and `uv run wfctl verify` is the full check.
- [x] Complexity is justified: one event, two fields, and one reader are added.
      There's no new command, module, or dependency.
- [x] Ownership is stated: see Ownership below.
- [x] A failing test is committed before the code (`testing-policy`). Four tests
      are already committed, and three of them fail.
- [x] Imports follow the Context Map (`contexts-are-packages`). `session` imports
      `read_events` and the new names from the `evidence` package, which the map
      already allows.
- [x] One payload answers every view (`pipeline-state-is-one-payload`). The
      console line and the hook both read `attention`.

## Ownership

| Value | Computed by | Why the other side can't |
|---|---|---|
| Whether a message asks a question, and its text | the Stop hook | Only the Stop input carries the agent's last message |
| Whether a prompt is a reply | the prompt hook | Only its input carries the prompt's text, and the log shouldn't hold everything the user types |
| Whether a question is open | `open_question` in `wfctl/evidence/_events.py` | The agent's memory doesn't survive a restart, and the hook keeps no list of holds |
| Whether the run is held | `build_report`, as `attention` | Every view reads one payload |

## Design

### 1. Detecting the question: `wfctl/session/_auto_continue.py`

`asked_question(message: object) -> str | None` returns the question as one
line, or None.

1. A value that isn't a string returns None.
2. Replace each closed fenced code block, inline code span, Markdown link, and
   bare URL with underscores of the same length. The positions then still match
   the original message. A fence that never closes is left alone, so a stray
   fence can't hide a question. An inline code span has to open and close on one
   line, and a line with an unpaired run of backticks keeps all its text. This
   means a stray backtick can't hide a question either.
3. A bare URL ends at its last letter, digit, underscore, or slash. This means
   "Should I merge https://example.com/pull/5?" keeps its question mark.
4. Find the last question mark in the result. If there's none, return None.
5. Take the original text from the start of that sentence to the question mark.
   The sentence starts after the previous `.`, `!`, or `?` followed by a space,
   or after a blank line.
6. Replace every character that isn't printable with a space, collapse spaces,
   and drop leading list and emphasis marks. If the text is longer than 200
   characters, keep its last 199 and put an ellipsis first. The question mark is
   at the end, so cutting the start keeps the question.

### 2. Recording it: `_decide` in the same file

`_decide` records the question first, before the checks for running subagents,
the restart threshold, and who started the turn (FR-016). `run_hook` has
already returned by then if auto-approve is off (FR-011).

1. Call `asked_question(payload.get("last_assistant_message"))`.
2. Read `open_question(state_dir, branch)`. If the new text contains the open
   question, ignoring a leading ellipsis, the agent is repeating or quoting it,
   so write nothing. Otherwise append `question` with `session`, `branch`, and
   `text`.
3. At the `attention` check, print the hold only if this stop recorded a question
   and none was open before it (FR-006). Every other hold prints as it does now.

This means the hook shows one question at most until the user replies. If the
agent rewords its question or asks a second one, the log and `wfctl status` take
the newest text, and the hook stays quiet. The user still sees the new wording in
the agent's own message.

The message isn't part of `_malformed`. A wrongly typed message asks nothing,
and the rest of the hook carries on (FR-012).

A question hold is recognized by its `kind`, `approval`, and by its `detail`
starting with `WAITING`, a constant exported from `wfctl.evidence`. Every other
`approval` detail is a command, so none starts with that text.

### 3. Reading it: `wfctl/evidence/_events.py`

`open_question(agent_dir: Path, branch: str) -> str | None` reads the log in
order through `read_events`. A `question` event on the branch with string text
sets the answer, and a `prompt` event on the branch with `reply` true clears it.

Both events need a matching `branch`. Other readers let an event with no branch
match every branch, to keep old logs working. These two events are new, so an
event with no branch was written by an older wfctl and counts for nothing.

`WAITING = "waiting for a reply: "` sits beside it. Both are re-exported from
`wfctl/evidence/__init__.py` through its lazy table.

### 4. Reporting it: `_approval` in `wfctl/_pipeline.py`

`_approval` gains a fourth source, after the clarify scan and under the existing
`granted` check. It returns the current step's name and
`WAITING + '"<text>"'`. It has to run when `spec_dir` is None too, since a branch
can ask before it has a spec folder. The early return on a missing `spec_dir`
becomes a condition around the clarify scan.

`_derive_attention` doesn't change. A host refusal still ranks first (FR-013).
`_approval` takes `branch` as a new argument.

### 5. Showing it: `wfctl/cli.py`

1. Plain `wfctl status` prints the detail on its own line above `next:` when the
   hold is an open question. The text goes through `escape`, since an agent's
   message can hold rich markup, and prints with `soft_wrap=True`, so rich
   doesn't break a long question across lines. `wfctl status --session` prints
   the same block, so a restarted session sees it.
2. `_record_prompt` writes `reply` and `branch` on the `prompt` event.
   `_is_reply(prompt)` returns False when the first word is `/start-session` or
   `/end-session`, or when the text starts with `<task-notification>` or
   `[SYSTEM NOTIFICATION`. `_prompt_kind` and `kind` don't change.
3. `wfctl log` prints every event's fields, so `log_cmd` now passes them through
   `escape`. Without it, a question such as "Close the [/b] tag?" crashes the
   command.

### 6. Telling the agent: two skills and `AGENTS.md`

1. `speckit-orchestrate` gets two additions. Step 5 opens with the phrasing rule,
   which the agent reads on every run: phrase anything you need from the user as a
   question, since wfctl misses a request with no question mark. In the
   `attention` branch, if the detail starts with "waiting for a reply", the user
   hasn't answered, so repeat the question once and stop.
2. `start-session`, step 8: if the pipeline block shows "waiting for a reply",
   put that question to the user and hold, whichever route the `Start` line
   names. The list under "On every route" gets the same phrasing rule. The existing line about a hook telling the agent to continue stays,
   since it still applies to a request wfctl missed.
3. `AGENTS.md`, in the list of stops the hook lets through: item 2 says an
   unanswered question counts as one of those holds.
4. The module docstring of `_auto_continue.py` lists the new first step.

## Rollout

Nothing migrates. A log written by an older wfctl has no `question` events, so
nothing holds. If an older wfctl's prompt hook runs beside a newer Stop hook, its
`prompt` events carry no `reply`, so a question stays open until a prompt goes
through the newer hook. Both hooks run the same installed `wfctl`, so this only
lasts across an upgrade.

Reverting the change leaves extra lines in the log. Every older reader skips them
except `wfctl log`, which prints them, and a question with rich markup could then
crash it.

## Risks

1. **An unneeded stop.** An agent that ends each step with an offer, such as
   "Want me to continue?", stops the run. The maintainer accepted this.
2. **A changed report format.** If Claude Code changes how a subagent's report
   starts, the report would close a question. `_is_reply` is the one place to fix.
3. **A truncated message.** If `last_assistant_message` doesn't hold the whole
   message, a question could be missed. The live check compares its length with
   the transcript.
4. **Two conversations in one worktree.** Questions and replies are matched by
   branch, so a side conversation can open or close the run's question. Matching
   by session would lose the question at a restart, so we accept this limit.
5. **A prompt sent during compaction.** If Claude Code submits a prompt of its own
   then, it would count as a reply. The live check compacts a conversation with a
   question open and reads status afterwards.

## Project Structure

### Documentation (this feature)

```text
1104-autocontinue-waits/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/question-hold.md
├── test-plan.md
└── scans/
```

### Source Code (repository root)

```text
wfctl/
├── session/_auto_continue.py      # asked_question, recording, the quiet repeat
├── evidence/_events.py            # open_question, WAITING
├── evidence/__init__.py           # re-exports
├── _pipeline.py                   # the fourth approval source
├── cli.py                         # the status line, the prompt event, wfctl log
└── agents/skills/
    ├── speckit-orchestrate/SKILL.md
    └── start-session/SKILL.md
tests/
├── test_hook_auto_continue.py
├── test_hook_user_prompt.py
└── test_status_attention.py
changes/1104.change.md
AGENTS.md
```

**Structure Decision**: no new module. `asked_question` stays in
`_auto_continue.py` because the hook is its only caller, and `open_question` joins
the other readers of the event log.

## Order of Work

1. Commit the failing tests for the prompt event, the reader, the status hold,
   and the remaining hook cases.
2. `reply` and `branch` on the prompt event.
3. `open_question` and the fourth `approval` source, with the status line.
4. `asked_question` and the recording in `_decide`.
5. The skills, `AGENTS.md`, the docstring, and the release note.
6. The live check and the recorded-message check.

Steps 2 and 3 can ship without step 4 and change nothing a user sees, since
nothing writes a `question` event until then.

## Complexity Tracking

No gate is violated. The constitution is replaced by the template's gates and
the accepted records, as the template asks.
