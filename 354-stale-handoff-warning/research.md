# Research: stale handoff warning

## Where the warning fires

- Decision: `wfctl start`, beside `_report_unfilled_in_flight`.
- Rationale: `end` runs at step 3 of `/end-session` and the agent rewrites the
  handoff at step 4, so only a reader after step 4 can see whether step 4 ran.
  Start-session reports every `⚠` that `wfctl start` prints.
- Alternatives considered: `wfctl end` (fires on almost every session); a
  self-check at the end of `/end-session` (misses a bare `end` and a cut-off
  run); `wfctl status --session` (answered in clarify: it would print the
  warning twice).

## What is compared

- Decision: a SHA-256 of the handoff's text, with the restart's section and
  the trailing newlines before it stripped, against the same digest recorded
  on the `end` event.
- Rationale: `amend_summary_for_late_events` rewrites the file after the stop
  as `body.rstrip("\n") + "\n" + "\n## Recorded After This Summary Was
  Written\n..."`. So the amend changes trailing newlines as well as appending.
  Stripping from the heading line and then `rstrip("\n")` gives the same
  digest before and after an amend.
- Alternatives considered: modification time (the amend moves it, so every
  restarted session reads as refreshed); a hash of the raw bytes (the amend
  changes them).

## Reading the file

- Decision: `read_text(encoding="utf-8")` in a `try` that catches `OSError`
  and `ValueError`. Either error means no digest.
- Rationale: invalid UTF-8 raises `UnicodeDecodeError`, a `ValueError`, which
  is the pair `_report_unfilled_in_flight` and `end`'s `--continued` read
  already catch. A digest of text decoded with `errors="replace"` would
  compare two different unreadable files as equal.

## Which stop counts

- Decision: the last `end` line in `events.jsonl` whose `branch` is this
  branch or absent, skipping lines that don't parse, the same scan
  `last_stop` uses.
- Rationale: `last_stop` already answers "which stop is last" for the
  routing. Reading through one function keeps the two answers the same.

## Field names

- Decision: `summary_sha256` (hex string) and `summary_written` (bool).
- Rationale: the file is `session-summary.md`, and the event's other keys are
  plain names. `summary_sha256` is left off when there's no digest, so an old
  event and an unreadable file read the same way: unknown.
