# Contract: the measurement summary under `classify 3`

`measurement.json` keeps schema 1. These are the fields that change. Every other field stays as it is.

## `rules`

`"classify 3"`. A consumer compares stage figures only between summaries with the same value.

## `breakdowns.stage`

Same six keys as `classify 2`: `planning`, `implementation`, `review`, `correction`, `verification`, `unattributed`. A key appears only when a call has that activity. Each row keeps `calls`, `seconds`, `input`, `cache_write`, `cache_read`, and `output`, and gains:

```json
"basis": {
  "recorded": {"calls": 12, "output": 4100},
  "inferred": {"calls": 30, "output": 9800}
}
```

The `unattributed` row has no `basis` and gains `reasons` instead:

```json
"reasons": {
  "no-evidence-after-review": {"calls": 9, "output": 4210},
  "concurrent-sessions": {"calls": 3, "output": 1894}
}
```

For every row, the `basis` or `reasons` entries add up to the row's `calls` and `output`.

## `breakdowns.position`

Keys `planning`, `implementation`, `review`, `pre-open`, `complete`, and `unknown`, each present only when a call has that position, with `calls`, `seconds`, and the four token fields.

## `attribution`

```json
"attribution": {
  "calls": {"recorded": 120, "inferred": 500, "unattributed": 48},
  "output": {"recorded": 112400, "inferred": 220000, "unattributed": 11944},
  "usage": "measured"
}
```

`usage` copies the availability of `values.calls`, so a reader sees whether collection was complete apart from how the collected calls were classified.

## Invariants

1. The `stage` rows add up to `values.calls` and `values.tokens.output`, and so do the `position` rows.
2. `attribution.calls` and `attribution.output` add up to the same totals.
3. Measuring calls are in none of these, as before.
4. The same records file gives the same summary digest every time.

## `outcome.verify`

Each entry gains `seconds`, the duration wfctl recorded for the run, or null when the event predates this change.

## `measurement.md` and the compact lines

The stage table gains `Recorded` and `Inferred` columns of output tokens. Below it, one line gives the attribution coverage, one the unattributed reasons, and one the usage collection. A position table follows. The compact lines gain one line, `attributed N% of output tokens (M% recorded)`, or `attribution: no calls` when there are none.
