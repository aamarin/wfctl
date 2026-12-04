# Data model: The pre-open step runs the import check

The change adds no stored type. It adds two producers of the existing
`Problem` and two names to the existing pre-open result.

## Problem (existing, `wfctl/evidence/_pre_open.py`)

| Field | `import-rules` | `import-approval` |
| --- | --- | --- |
| `check` | `"import-rules"` | `"import-approval"` |
| `kind` | `"fix"` | `"person"` |
| `subject` | `"import-rules"` | `"approve-imports"` |
| `lines` | `"import check: an import breaks the Context Map"`, then each line the script printed, indented two spaces | the header, each addition indented two spaces, and the keep and drop lines (research R5) |

Each check returns at most one problem. The rule check's output can name
several imports, and they stay one problem because the agent fixes them in
one pass and the script prints them as one report.

## Pre-open result (existing, `pre-open.json`)

`checks` lists every check that ran, in `CHECKS` order:

```json
["record-contradiction", "record-unaccepted", "import-rules", "import-approval"]
```

A result written by an older wfctl lists only the first two, so `assess()`
reads it as `stale — import-rules, import-approval didn't run`. No code
changes for that, since `assess()` already compares against the shipped
names.

## State transitions

None new. The step moves between `in_progress` and `done` through the
existing `assess()`:

1. An `import-rules` problem keeps the step `in_progress` with `1 to fix:
   import-rules`.
2. An `import-approval` problem holds an attended run with `waiting on you:
   approve-imports`, and leaves an auto-approve run `done` with `1 for the PR
   body`.
3. An error at HEAD holds the step with its reason.
