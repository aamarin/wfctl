# CLI contract: stale handoff warning

## `wfctl start`

New output line, printed when `stale_handoff_since` returns a timestamp, on
every run including the already-initialized path:

```
  ⚠ the handoff hasn't changed since the last stop at 2026-12-13T19:54:25Z, so it may be from before that session.
```

- Two leading spaces and a yellow `⚠`, matching the In Flight line.
- Printed after the In Flight line when both print.
- Exit code unchanged.

## `wfctl end`

Printed output unchanged. The `end` event gains `summary_written` and, when
readable, `summary_sha256` (see `data-model.md`). Exit code unchanged, including
when the handoff can't be read.

## `wfctl status --session`

Unchanged. It doesn't print the stale-handoff line.
