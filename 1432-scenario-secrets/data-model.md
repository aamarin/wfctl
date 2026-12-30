# Data model: live scenario results never save a secret (#1432)

## The temporary folder

One for each run, made with `tempfile.mkdtemp`, so only the maintainer's account can read it.

```text
<work>/
├── wfctl/                     # the tested install, as today
├── attempts/<name>-<n>/       # one attempt's repository, plus its home/
├── raw/<name>/<n>/            # what the attempt saves while its sessions run
├── clean/<name>/<n>/          # the clean copy
└── tmp/                       # every other temporary file (research R9)
```

`attempts/<name>-<n>`, `raw/<name>/<n>`, and `clean/<name>/<n>` are deleted when that attempt ends. The whole folder is deleted when the run ends.

## `run.json`

The keys it has today stay. One is added:

```json
"attempts": {
  "10-thanks/1": {"started": "2026-12-30T01:00:00+00:00"},
  "10-thanks/2": {"started": "2026-12-30T01:09:00+00:00", "reason": "secret in history", "cost": 0.41}
}
```

| Field | Rule |
| --- | --- |
| `started` | Written before the attempt's first session. If it can't be written, the run stops |
| `reason` | Only for an attempt that wasn't stored, and only from the list below |
| `cost` | The total of the sessions' costs, if each one is a finite number that isn't negative. Otherwise it's `null`, which reads as unknown |

A run saved before this change has no `attempts` key, and it reads as empty.

### Reasons

| Value | Meaning |
| --- | --- |
| `secret in history` | A secret is in a Git object, a branch name, or a file name |
| `search failed` | The search couldn't finish, or a file couldn't be opened |
| `secret left` | The second search found a secret in the clean copy |
| `not written` | The results couldn't be written to the state folder |
| `not set up` | The attempt's first session couldn't be set up |

### What the report says

| In `run.json` | Stored folder | The attempt reads as |
| --- | --- | --- |
| not in `attempts` | no | not run: it never started, as today |
| `started` only | no | not run: it started, and its evidence wasn't saved. Its cost is unknown |
| `started` and `reason` | no | not run: it started, and nothing was saved, with the reason and the cost |
| `started` | yes | the stored attempt's own result |

## `outcome.json`

One key is added: `removed`, a sorted list of the names of the secrets that were removed, such as `["GH_TOKEN"]`. An empty list means nothing was removed. An attempt saved before this change has no key, and it reads as empty.

## Known secret

| Field | Rule |
| --- | --- |
| `name` | The variable's or field's name, or gitleaks' rule for a value it found, in capitals with `-` and `_` only |
| `value` | 8 characters or more, unless gitleaks found it. It's never printed or saved |
| `forms` | Plain, JSON-escaped once and twice, `strace`'s escapes, URL-encoded, hexadecimal, and base64 at all three alignments in both alphabets |

A longer form is replaced before a shorter one, so one secret inside another leaves nothing behind. Each becomes `REMOVED-SECRET-<NAME>`.

## An attempt's states

```text
planned → started → collected → cleaned → searched → stored
              │          └──────────┴─────────┴→ not stored (reason, cost)
              └→ killed (started only)
```

## A finding that a removal changed

`_look` compares `found`, `chance`, `answers`, and `calls`. If one differs, or either look has `checker failed`, the saved step is:

| Field | Value |
| --- | --- |
| `found` | `needs a person` |
| `evidence` | A removed secret changed what this check finds |
| `chance`, `why` | Empty |
| `answers` | `pass`, `wrong` |
| `calls`, `read`, and the rest | From the look at the clean copy |

On a recheck and in `compare`, the step is compared with the check's first saved step, and a check with no saved step is treated as different. An attempt whose `removed` list is empty skips all of this.
