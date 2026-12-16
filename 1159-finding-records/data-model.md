# Data model: Finding records and install history (#1159, #1125)

This feature adds three stored shapes and two measurement record kinds. Each section says what the shape is, then its fields, then the rules wfctl checks.

## Finding table (input to `wfctl review findings`)

The finding table is the JSON file the reconciling agent writes after Step 5's disposition table. It's a list of entries, one per finding, and wfctl never stores it as given. wfctl validates it and writes `findings.json`.

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `slot` | string | yes | the reviewer's id, such as `c2` |
| `n` | integer ≥ 1 | yes | the finding's position among that report's severity lines |
| `disposition` | string | yes | `applied`, `accepted`, `rejected`, `unverified`, `deferred`, or `escalated` |
| `evidence` | object | yes | `{"kind": <kind>, "ref": <string>}` |
| `same_as` | string | no | the ID of the finding this one repeats or duplicates |
| `commits` | list of strings | for `applied` and `accepted` | the correcting commits, as full SHAs or abbreviations of 7 or more hex digits |
| `rule` | string | no | the `Corrects` rule name the fix carries |
| `summary` | string | no | one line saying what the finding is |
| `security` | boolean | no | marks a security finding in a group that isn't the security group. A `vulnerability` of `confirmed` or `weakness` marks it too |
| `vulnerability` | string | no | `confirmed`, `weakness`, or `not-security` |

The command refuses the whole table when any of these holds:

1. The run isn't complete, or a report it counted no longer counts.
2. A counted report holds a malformed finding line, or ends `Verdict: Request changes` with no recognized finding.
3. An entry names a slot with no counted report, or an `n` past that report's last finding.
4. A numbered finding has no entry, or has two.
5. A disposition, an evidence kind, or a `vulnerability` value is outside its list.
6. `escalated` appears outside a group whose skill is `testing-review`.
7. An `applied` or `accepted` entry names no commit, or a commit isn't on the branch.
8. `deferred` has an evidence kind other than `issue`, `none` has a disposition other than `unverified`, or `held` is on a finding that isn't a security finding with disposition `unverified`.
9. A non-security entry has no `ref` and an evidence kind other than `none`.
10. A security finding gives `summary`, `evidence.ref`, or `rule`, or has disposition `deferred`.
11. A `same_as` names a finding that isn't in this table or in an earlier run's `findings.json` of the same group, or the links form a loop.
12. An entry has a field not listed above.
13. A `rule` isn't a rule name: lower-case letters, digits, `/`, `.`, `_`, and `-`, at most 80 characters.
14. A `<slot>.before-format.md` copy exists, and `<slot>.md` differs from it in more than the format of the lines the format check flagged (research R14).
15. The run already has a `findings.json`, and a counted report's SHA-256 differs from the one it recorded, since the findings would be numbered again. A run recorded again keeps every security mark its earlier record held.

A security finding, for rule 10, is one in a security group named by the trunk, the branch, or the `skill` field that `review start` stores in the run's `run.json`, one with `security: true`, one whose `vulnerability` is `confirmed` or `weakness`, or one linked by `same_as` to any of these (research R5).

## `findings.json` (one per run folder)

The finding record file sits in `reviews/<group>/runs/<NNN>/`, beside `run.json` and the reports.

```json
{
  "format": "findings 1",
  "group": "code",
  "run": 1,
  "recorded_at": "2026-12-14T15:00:00Z",
  "reports": {"c1": "<sha256>", "c2": "<sha256>"},
  "entries": [
    {"id": "code/001/c2/1", "slot": "c2", "n": 1, "severity": "warning",
     "disposition": "applied", "evidence": {"kind": "test", "ref": "tests/test_x.py::test_y"},
     "commits": ["<full sha>"], "rule": "guard/notes-write", "summary": "..."},
    {"id": "security/002/s1/1", "slot": "s1", "n": 1, "severity": "high",
     "disposition": "applied", "evidence": {"kind": "test"}, "security": true,
     "vulnerability": "confirmed", "commit_count": 1,
     "withheld": ["summary", "evidence.ref", "rule", "commits"]}
  ]
}
```

The rules for the file:

1. `id` is `<group>/<NNN>/<slot>/<n>`, with the run zero-padded to three digits as the folder is named.
2. `severity` is the lower-case word the parser matched on the finding's line, so measure reads it without parsing the report again.
3. A field nobody gave is left out. It's never written as `null`, `0`, or an empty list.
4. In a repository whose trunk doesn't set `file_security_findings: true`, a security entry has `commit_count` and `withheld` in place of `commits`, and never has `summary`, `evidence.ref`, or `rule`, as the example shows. In a repository whose trunk sets it, a security entry is stored like any other entry, with no `withheld` list (research R8). `security` is written as `true` for every security finding, including one in the security group.
5. `reports` holds every counted report's SHA-256, including a clean one with no entries.

## Install event (one line in `events.jsonl`)

```json
{"ts": "2026-12-14T15:00:00Z", "event": "install", "layer": "base",
 "wfctl_version": "0.32.0", "content_hash": "<sha256>", "source_kind": "vcs",
 "source_commit": "<sha>"}
```

1. One event per layer written in that install, after the manifest is saved.
2. `source_kind` is `directory` for `--from`, or the running wfctl's origin kind: `vcs`, `directory`, `archive`, `index`, or `unreadable`.
3. `source_commit` appears for `vcs`, and for `directory` from `--from` or an editable install inside a git checkout. No field holds a path or a URL.
4. An install on a detached HEAD writes no event.

## Measurement records (in `measurement-records.jsonl`)

### `finding-table`

One per run that has a `findings.json`.

| Field | Meaning |
| --- | --- |
| `id` | `<group>/<run>` |
| `group`, `run` | the run |
| `availability` | `measured`, `partial`, or `unavailable` |
| `reason` | `unparsable`, `unknown-format`, or `report-changed`, when not `measured` |

### `finding`

One per entry, with these fields copied from the entry: `id`, `group`, `run`, `slot`, `severity`, `disposition`, `evidence_kind`, `same_as`, `security`, `vulnerability`, `rule`, `commits`, `commit_count`, and `withheld`. It never holds `summary` or `evidence.ref`. A field the entry left out is left out here too.

Both kinds carry `ts`, the table's `recorded_at`, so an older wfctl stores them rather than counting them as damaged. A newer read of a run replaces every stored record of that run's table wholesale.

## Derived values (in `measurement.json`, never stored elsewhere)

1. A finding's root: follow `same_as` until an entry with none.
2. `distinct`: roots, counted once per group.
3. `repeated`: entries whose `same_as` names an earlier run's finding.
4. Verification of a correcting commit: `verified`, `unverified`, or `withheld`, as research R11 defines.
5. A run's bundle: `method.bundle` from `run.json`, or the latest `install` event's `content_hash` before the run started.
