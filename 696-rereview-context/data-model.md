# Data model: A brief of earlier review rounds for later reviewers

The brief adds one file and one field to a run folder, and three internal types. Every value is derived when `review start` runs and is never updated afterwards (`696-brief-written-at-start`).

## Files in a run folder

```
<state>/reviews/<group>/runs/<NNN>/
├── brief.md      new: written first, only for a run after the group's first
├── run.json      gains a `brief` field when brief.md exists
└── <id>.md       each reviewer's report, unchanged
```

## The `brief` field in `run.json`

Present only when `brief.md` was written. A first run has no field (FR-001).

```json
"brief": {
  "file": "brief.md",
  "sha256": "9f2c…",
  "runs": [
    { "run": 1, "findings": "recorded" },
    { "run": 2, "findings": "unrecorded" },
    { "run": 3, "findings": "unreadable" }
  ]
}
```

| Key | Type | Rule |
| --- | --- | --- |
| `file` | string | Always `brief.md`. It names the file rather than leaving it implied, so a later reader doesn't have to know the name. |
| `sha256` | string | Hex SHA-256 of the file's bytes (R-009). |
| `runs` | list | One entry per earlier run the brief drew on, lowest first. |
| `runs[].run` | int | The earlier run's number. |
| `runs[].findings` | string | `recorded`, `unrecorded`, or `unreadable`. `unreadable` means the run's own `run.json` couldn't be read, so nothing about the run is known (R-003). |

No other `run.json` key changes. `commits`, `reviewers`, `base`, and `head` are computed exactly as before (FR-009).

## Internal types

These live in `wfctl/evidence/_brief.py`. Only `_review.py` and the tests use them.

### `EarlierRun`

One earlier run of the group, as `start` read it.

| Field | Type | Rule |
| --- | --- | --- |
| `number` | int | The run folder's number. |
| `readable` | bool | False when `run.json` couldn't be read. The fields below are then empty. |
| `commits` | int | How many commits the run's `run.json` lists. |
| `reviewers` | tuple of str | The ids of the reviewers the run expected, which are the ones whose `state` is `expected`. |
| `completed` | bool | True when `completed_at` is set. |
| `findings` | `RunFindings` or None | None when the run's findings are unrecorded. |

### `RunFindings` and `Finding`

`RunFindings` holds one run's findings, with a tuple that may be empty. An empty tuple means the run had no findings, and None on `EarlierRun` means they weren't recorded. Keeping the two apart is what FR-007 needs.

`Finding` mirrors the field list in design.md's contract with #1159. It's provisional until #1159 agrees that list (E1):

| Field | Type |
| --- | --- |
| `id` | str, such as `F-0001` |
| `run` | int |
| `path` | str |
| `line` | int or None |
| `summary` | str |
| `priority` | str, in the group's own scale |
| `disposition` | one of `applied`, `accepted`, `rejected`, `unverified`, `deferred` |
| `reason` | str: the reason, or for a rejection, the check that settled it |
| `corrected_by` | tuple of str: commit SHAs |
| `issue` | str or None: the issue a deferred finding was filed as |

### `Brief`

What `build_brief` returns to `start`.

| Field | Type | Rule |
| --- | --- | --- |
| `text` | str | The exact contents of `brief.md`. |
| `runs` | tuple of `EarlierRun` | The runs it drew on, for the `brief` field and the `earlier` line. |
| `counts` | mapping of disposition to int | Over the recorded runs only. |
| `line` | str | The `earlier` line, without the `earlier: ` prefix (R-007). |

`Started` gains `brief: Brief | None`, which is None for a first run and for a call that wrote no run.

## The finding reader

```python
FindingReader = Callable[[str, int], RunFindings | None]
#                        group  run
```

`start` calls it once per readable earlier run. `None` means unrecorded. If it raises, that run is unrecorded (FR-011). On this branch the CLI passes no reader, so every run is unrecorded until #1159's reader is wired in (R-004).

## Lifecycle

```
review start, first run    ─► run.json                    (no brief, no field)
review start, later run    ─► brief.md ─► run.json + brief field
reviewers                  ─► read run.json and brief.md, write <id>.md
coordinator reconciles     ─► finding records (#1159)     (brief.md unchanged)
review start, next run     ─► a new brief.md from the records at that moment
```

Nothing rewrites `brief.md` after the run starts (FR-010). `review check` completing the run rewrites `run.json` with `completed_at` set, and keeps the `brief` field as it was, since `check` already copies every other key.
