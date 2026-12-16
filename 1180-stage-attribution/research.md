# Research: stage attribution in wfctl measure

Each entry gives the decision, why, and what else was weighed. The facts each one rests on were checked in the code at `7df9a5eb` and in the records files of the 1078, 354, and 1167 branches.

## R1. Which evidence the records already hold

- Decision: build the rules on calls (`session`, `subagent`, `role`, `slot`, and the `review`, `verify`, `commit`, and `writes` flags), review runs (`started`, `completed`), review reports (`severities`), review passes (`session`, `writer`), step events, sign-off events, and commits.
- Rationale: they're all in `measurement-records.jsonl` today, so a summary rebuilt from an older records file still gets most of the rules.
- Alternatives considered: reading the run folders or the event log at summary time. We didn't choose this because the summary is computed from the records alone (`1143-summary-derives-from-records`).

## R2. Evidence the collector drops

- Decision: keep the verify event's `seconds`, and add `corrects` to commit records. Leave the event `session` out.
- Rationale: the raw verify event carries `seconds`, and the allowlist lists `duration`, which no event writes. The `Corrects` trailer is on every fix commit since #1174 (`fix-commit-names-corrected-rule`). The windows tell agents apart by the calls' sessions, and position is branch-wide (FR-007), so no rule reads a session on an event.
- Alternatives considered: keeping `session` on events for a later rule. We didn't choose this because no rule in `classify 3` reads it, and an unused field is one more input for a record's ID to depend on. Adding `session` to `review-start` and `review-complete` when they're logged was also set aside, since it changes an event the calls already make unnecessary.

## R3. The `end` event's step

- Decision: keep the leading step name of any event's `step`, matched as lowercase letters and hyphens followed by whitespace or the end of the string, and drop the field when it doesn't start that way.
- Rationale: on #1167 the raw value was "implement 27/27 done  light pass needed at 2cdae44 — run `wfctl verify --light`". `measurement-evidence-kept-with-specs` says records never hold a command. The test `test_no_record_holds_a_command_or_a_reason_someone_typed` didn't cover `end`.
- Alternatives considered: an allowlist of step names. We didn't choose this because a repository can declare its own steps, and the step names appear in `wfctl status` anyway.

## R4. Reading the trailer

- Decision: `git log --first-parent --no-merges --format=%H%x1f%ct%x1f%(trailers:key=Corrects,valueonly,separator=%x1e)`, and `corrects` is true when the third field isn't empty.
- Rationale: git's parsed trailers ignore a `Corrects:` line quoted in the body, which is the case `_corrections.py`'s docstring says broke the old recipe. The format string is the one `_corrections.py` uses.
- Alternatives considered: importing `_corrections.Commit` parsing. We didn't choose this because it reads the whole history against the trunk with its own error handling, and the collector needs one boolean per commit it already lists.

## R5. Concurrency

- Decision: a coordinator session's span in a window runs from its first call in the window to its last. Two sessions are concurrent in a window when their spans overlap.
- Rationale: clarification Q1 in spec.md. On 1078 and 1167, a restart replaces the session, so spans follow one another.
- Alternatives considered: any two sessions with calls in the window. Rejected in the clarify scan, since every restart would count.

## R6. Matching a commit to its call

- Decision: a coordinator call with the `commit` flag matches the commit whose time is at or after the call's time and before the same session's next call, to the second. It counts only when exactly one commit matches and no other session's committing call matches that commit.
- Rationale: Claude Code times a call when the message is written, and the command runs after it. Git times the commit to the second.
- Alternatives considered: matching by the commit message in the tool call. We didn't choose this because the records keep no command text.

## R7. Measuring overhead

- Decision: a call is measuring overhead only when it runs a measurement (`MEASURE` matched on its own commands). `measuring_time` is the sum of those calls' shares.
- Rationale: the turn rule counted all 81 of this branch's calls as measuring after a checkpoint (spec US7).
- Alternatives considered: the measuring call and every later call in the turn. Rejected in the clarify scan.

## R8. Compatibility

- Decision: keep `breakdowns.stage` and its six bucket names, add `basis` to each row and `reasons` to the unattributed row, add `breakdowns.position` and `attribution`, and set `rules` to `classify 3`. Keep schema 1 and records format 2.
- Rationale: only `_render.py` reads the breakdowns in this repository, and #1038 and #1062 read `stage` by name. Every change adds a field, and `read_summary` refuses only a different schema number.
- Alternatives considered: renaming `stage` to `activity`. We didn't choose this because it breaks every consumer for a name, and the `rules` value already says the meaning changed.
