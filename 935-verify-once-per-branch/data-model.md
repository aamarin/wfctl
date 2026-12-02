# Data model: Run the full test suite once per branch

## The `verify_light` key in `wfctl.json`

The repository declares its light list beside `verify`, in the same shape:

```json
{
  "verify": [["pytest", "-q"], ["ruff", "check", "."]],
  "verify_light": [["pytest", "-q", "tests/test_fast.py"], ["ruff", "check", "."]]
}
```

| Value | Meaning |
| --- | --- |
| key missing | The repository hasn't chosen. Every round runs the full list, and `verify` and `check config` print the notice. |
| `[]` | The repository runs full only, on purpose. No notice prints, and `verify --light` runs the full list. |
| non-empty list | The light list. `implement` accepts a light pass, and `full-verify` asks for one full pass before the PR. |
| anything else | Malformed. `check config`, `verify`, and `verify --light` print its problems instead of the notice, `verify --light` refuses, and steps act as if no light list were declared. |

A `verify_light` declared with no `verify` list is a `check config` problem,
since no step reads its passes.

Each entry is a non-empty list of strings, the same rule `verify` has. A string
entry is refused, never split.

## Verify records in the branch's state dir

wfctl keeps two files with the same fields, `command`, `exit`, `failed`, `sha`,
`dirty`, `inconclusive`, and `at`, all unchanged from today.

| File | Written by | Read by |
| --- | --- | --- |
| `verify.json` | `wfctl verify`, and `wfctl verify --light` when `verify_light` is `[]` | `implement`, `full-verify`, the definition of done row, `check-body` |
| `verify-light.json` | `wfctl verify --light` with a non-empty list | `implement`, the definition of done row |

A record is stale in these cases:

1. Its `command` differs from the list it ran: `verify` for the full record and
   `verify_light` for the light one.
2. Its `sha` isn't HEAD.
3. It or the current tree is dirty.

A `verify.json` written before this change has the same fields and reads as a
full pass. A light record left over after a full run stays on disk, and nothing
that decides the PR reads it.

## The `verify` event in `events.jsonl`

The event gains one field, and the existing ones stay as they are:

```json
{"event": "verify", "kind": "light", "branch": "935-verify-once-per-branch",
 "exit": 0, "sha": "4f2c1a9…", "failed": [], "inconclusive": false,
 "seconds": 41.2, "commands": [{"command": "…", "exit": 0, "seconds": 38.0}]}
```

`kind` is `"light"` or `"full"`, and an event with no `kind` reads as full.

## `Evidence` fields in `wfctl/_evidence.py`

| Field | Type | Read when |
| --- | --- | --- |
| `verification` | `str \| None` | always. It now means a light or full pass at HEAD. |
| `light_declared` | `bool` | always. It's true when `verify` and `verify_light` are both valid non-empty lists. |
| `full_verification` | `str \| None` | once `review` reads done. It holds `full_verification_block`'s answer. |
| `light_at_head` | `str \| None` | once `review` reads done. It holds the short sha of a light pass at HEAD, or `None`. |
| `open_pr` | `bool` | once `review` reads done, `light_at_head` is set, and no full run happened at HEAD. It's false otherwise. |

## The `full-verify` substep

It sits under `review`, uses the command `/full-verify`, and is automatic. Every
reading carries its text in `display` and sets `reason` to `None`, so the pass
routes to `/full-verify` and a `done` reading raises no warning. While the
substep is in progress, the payload's `review` state rolls up to `in_progress`,
the same as `plan` does under `plan-review`.

| Condition, checked in order | State | Text, in `display` |
| --- | --- | --- |
| `review`'s own reading isn't done | `pending` | none |
| full pass at HEAD on a clean tree | `done` | `full pass at <sha>` |
| full record at HEAD failed or was inconclusive | `in_progress` | the record's own reason |
| light pass at HEAD and an open PR | `done` | `light pass at <sha>; CI runs the full suite on the open PR` |
| light pass at HEAD and no open PR | `in_progress` | `light pass at <sha>; the PR needs a full pass — run \`wfctl verify\`` |
| no usable light list | `full_verification_block`'s answer | the same |

## `verification_block` with a light list in use

Without a usable light list, it's today's function. A malformed `verify` and a
missing `verify` keep today's answers, and neither can have a light list in
use. With one, it returns the first of these that applies:

| Condition, checked in order | Returns |
| --- | --- |
| full pass at HEAD on a clean tree | `None` |
| light pass at HEAD on a clean tree | `None` |
| light record at HEAD failed | `light run failed — F of N at <sha>: <commands>` |
| light record at HEAD inconclusive | `light run inconclusive — re-run \`wfctl verify --light\`` |
| full record at HEAD failed | `full run failed — F of N at <sha>: <commands>` |
| full record at HEAD inconclusive | `full run inconclusive — re-run \`wfctl verify --light\`` |
| a record at HEAD, tree dirty | `stale — verified at <sha>, tree has uncommitted changes` |
| anything else | `light pass needed at <sha> — run \`wfctl verify --light\`` |

A record whose `command` differs from its list counts as absent.

## The definition of done row

Its owners are `wfctl.json` and the two records. It reads no step state and no
tracker answer.

| Situation | State | Detail |
| --- | --- | --- |
| no `verify` list | `n/a` | `no definition of done declared` |
| `verification_block` blocks | `unmet` | its reason |
| full pass at HEAD | `met` | `full pass at <sha>` |
| light pass at HEAD, no full pass | `met` | `light pass at <sha>; no full pass at HEAD` |
