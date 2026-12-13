# Contract: commands and output

## `wfctl measure [branch]`

| Option | Effect |
| --- | --- |
| none | Collect the current branch's enrolled intervals and write the three files. A branch with no `label` interval gets one open `recovery` interval (`start` and `end` null), so every later run by hand reads the whole branch up to its own cutoff. A closed `--recover` range doesn't change this |
| `branch` | Measure that branch |
| `--recover START END` | Add a recovery interval (ISO 8601, UTC) |
| `--json` | Print the summary instead of the compact lines |

Exit 0 when files were written. Exit 1 with a message when they couldn't be. A run by hand collects whether or not the issue has the `measure` label (FR-020); only the automatic collections need it.

If the label history can't be read, or the backend has no `label-events` verb, a run by hand uses the intervals already stored, applies the same rule for the open `recovery` interval, prints one warning, and exits 0:

```text
⚠ couldn't read #1143's label history; using the intervals already stored
```

```text
✓ measured 1143-measurement-capability (1 interval, open)
  tokens out 10,869 · agent time 14m 02s · waiting 1h 10m
  reviews 3 (code 2, security 1) · from earlier fixes: 2
  unavailable 2: active effort, outside reviewer usage
  <spec folder>/measurement.md
```

## `wfctl review start <group>`

| Option | Effect |
| --- | --- |
| `--reason VALUE` | One of `first`, `correction`, `changed-input`, `asked`, `other`. Anything else exits 1 and names these |
| `--from-fixes N` | How many of the previous run's findings earlier fixes caused. A negative number, or a value that isn't a whole number, is refused with a non-zero exit |

Both are optional, and both are saved in `run.json`. A refused value writes no run and uses no round.

## Automatic collection

`wfctl review check` (when the run completes), `wfctl end`, and `wfctl pre-open` collect when the issue has the `measure` label now. Removing the label stops these three collections. Records already collected stay, and a run by hand still works. Success prints nothing. A failure prints one line and doesn't change the command's exit code:

```text
⚠ measurement skipped: couldn't read #1143's label history
```

## Tracker verb `label-events`

Parameters `{id}` and `{label}`. Prints one line per change, oldest first: `labeled<TAB>2026-12-10T01:31:55Z` or `unlabeled<TAB>…`. Optional in a backend.

## Sample `measurement.md`

```markdown
# Measurement: 1143-measurement-capability

## Why each verification ran

| Run | Reason | What made it due |
| --- | --- | --- |
| code 1 | first | first run |
| code 2 | correction | new commits |

## What it accomplished

| Run | Findings | Caused by earlier fixes | Ended |
| --- | --- | --- | --- |
| code 1 | 1 major, 2 minor | 0 | completed |
| code 2 | 1 minor | unavailable | completed |

## What it cost

| Run | Output tokens | Elapsed |
| --- | --- | --- |
| code 1 | 4,120 | 6m 10s |
| code 2 | 2,904 | 3m 41s |

## Unavailable

- Active effort: no log records it.
```

## Sample value

```json
"output_tokens.delivery": {"value": 10869, "unit": "tokens", "availability": "measured", "attribution": "inferred", "source": "agent"}
```
