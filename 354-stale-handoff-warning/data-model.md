# Data model: stale handoff warning

## Stop (`end` event in `events.jsonl`)

Existing keys: `ts`, `event` (`"end"`), `branch`, `step`, `continued`.

New keys:

| Key | Type | When present | Meaning |
| --- | --- | --- | --- |
| `summary_written` | bool | always, from this change on | `true` when this `end` created `session-summary.md`, `false` when it kept an existing one |
| `summary_sha256` | str, 64 hex chars | when `end` could read the file after writing or keeping it | digest of the handoff's text as `handoff_digest` computes it |

Example:

```json
{"ts": "2026-12-13T21:04:11Z", "event": "end", "branch": "354-stale-handoff-warning", "step": "implement 3/8 done", "continued": false, "summary_written": false, "summary_sha256": "9f2c…"}
```

## Handoff digest

`handoff_digest(text)`:

1. Walk back from the end of the file over the lines the restart's amend
   writes: the heading `## Recorded After This Summary Was Written`, blank
   lines, and `- <timestamp> — <action>` entries. Drop everything from the
   earliest heading in that run. A note with other text below it stays.
2. `rstrip("\n")` the rest.
3. SHA-256 of the result encoded as UTF-8, as lowercase hex.

## Staleness

`stale_handoff_since(agent_dir, branch)` returns the last stop's `ts` when all
of these hold, and `None` otherwise:

1. The branch has a last stop (`last_stop_event`).
2. That stop has `summary_written` equal to `false`.
3. That stop has a `summary_sha256` that's a string.
4. The handoff reads as UTF-8 now, and its digest equals the recorded one.
5. The handoff holds something other than whitespace once the restart's
   section is stripped. An empty handoff has no prose to act on.
6. `names_no_first_action(handoff)` is false. When the handoff is a scaffold
   whose `Next Session TODO` is still the placeholder, start-session asks
   instead of acting on it, and the In Flight warning already reports the
   unfilled scaffold. This covers a second `end` over a scaffold nobody
   filled, which records `summary_written` false.

A `summary_written` that's missing or not a bool, or a `summary_sha256` that
isn't a string, reads as unknown, so the function returns `None`.
