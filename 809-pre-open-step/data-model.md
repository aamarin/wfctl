# Data model: Pre-open checks step

## Pre-open result (`<state dir>/pre-open.json`)

Written atomically by `wfctl pre-open` after every run. A run in which a
check couldn't finish writes `checks: []`, `problems: []`, and an `error`
string; any other run has no `error` key. A newer run replaces it. Unreadable, unparseable, or missing a field reads as
no pre-open result.

```json
{
  "sha": "e4f5a6b…",
  "dirty": false,
  "at": "2026-11-30T14:02:11Z",
  "checks": ["record-contradiction", "record-unaccepted"],
  "problems": [
    {
      "check": "record-unaccepted",
      "kind": "person",
      "subject": "pre-open-is-pipeline-step",
      "lines": ["pre-open-is-pipeline-step (proposed)"]
    }
  ]
}
```

| Field | Rule |
| --- | --- |
| `sha` | full HEAD at the run, from `git rev-parse HEAD` |
| `dirty` | `git status --porcelain` printed anything |
| `at` | UTC, ISO 8601 |
| `checks` | the name of every check that ran, in `CHECKS` order |
| `problems` | every problem, in check order; may be empty |
| `problems[].kind` | `fix` or `person` |
| `problems[].subject` | what `check-body` looks for in the PR body; a record slug for both shipped checks |

## Problem

`NamedTuple(check, kind, subject, lines)`. A contradiction is `fix` with the
record's slug as subject and the `rm` line in `lines`. An unaccepted record is
`person` with the slug as subject.

## Step states

| Condition, checked in this order | State | Reason | Display |
| --- | --- | --- | --- |
| `review` not done | pending | | |
| no pre-open result | in_progress | | `not run on <sha7>` |
| result carries `error` | in_progress | `the pre-open checks couldn't finish: <error>` | |
| result's sha ≠ HEAD | in_progress | | `stale — checked at <a>, HEAD is <b>` |
| tree dirty | in_progress | | `stale — checked at <a>, tree has uncommitted changes; commit first` |
| result dirty, tree clean | in_progress | | `stale — checked at <a> on a tree with uncommitted changes` |
| a shipped check missing from `checks` | in_progress | | `stale — <name> didn't run` |
| any `fix` problem | in_progress | | `<n> to fix: <subject>, …` |
| any `person` problem, auto-approve off | in_progress | `waiting on you: <subject> …` | |
| any `person` problem, auto-approve on | done | | `<n> for the PR body` |
| otherwise | done | | |

The `error` row and the attended `person` row carry a reason, so they are the
rows that block a run. Every other in-progress row routes back to `/pre-open`.
The `error` row comes before the staleness rows only when its sha is HEAD;
an error at an older commit reads stale like any other result.
