# Data model

This file is the field reference, and it states each counting rule once. `plan.md` and `research.md` point here instead of restating a rule.

## `review-round` event (branch's `events.jsonl`)

`record_round` appends one line each time it saves a round.

| Field | Type | Meaning |
| --- | --- | --- |
| `ts` | UTC time | When the event was written, set by `append_event` |
| `event` | `"review-round"` | |
| `review` | `"plan-review"` or `"testing-review"` | The review the round belongs to |
| `round` | int ≥ 1 | The round number |
| `created` | bool | `true` when this save created the round, `false` on a re-record |
| `recorded_at` | UTC time | The round file's `recorded_at` after the save |
| `checksum` | 64 hex | SHA-256 of the round file this save wrote |

No other field is written, so the event never carries a summary, a path, or typed text.

## Records (`measurement-records.jsonl`)

1. An `event` record for `review-round` keeps the five fields above, with `review`, `round`, `created`, and `checksum` checked for type. If a line is missing one or has a wrong type, the record keeps none of them, so it confirms nothing. The checksum is required because wfctl always writes it, so a line without one is incomplete, and the accepted record says an incomplete entry never confirms a round. It's never compared with the file, since a round's identity is its `recorded_at` (research R3) and later saves rewrite the file.
2. A round's `finding-table` record gains `recorded_at`, the file's own value, or nothing when the file has none.
3. A `review-pass` record gains `wrote`, which is `true` when the reviewer's write of its review file is in the branch's logs and `false` when the pass comes only from a read of the skill. Collecting rebuilds every pass from the kept records, so every stored pass carries it, and the format stays `measure-records 2`. A pass without it reads as no write.

Every record is kept whatever its ownership, as FR-021 requires. Only the summary's confirmed totals leave anything out.

## Ownership marks

A mark is `{"mark": "confirmed"}` or `{"mark": "unknown", "reason": R}`. The reason codes are:

1. `no-own-write`: a plan or testing pass whose review file write isn't in the branch's logs. A reviewer that only read the review skill is one, since a read shows the branch started a reviewer, not that it wrote a review.
2. `shared-plan-results`: a field of a plan or testing pass in a shared folder that only timing could tie to the pass. That covers a plan pass's verdict and counts, and the `dispositions` of either kind of pass.
3. `no-round-event`: a round with no creating event.
4. `conflicting-round-events`: two or more creating events for one round.
5. `round-event-mismatch`: the event's `recorded_at` differs from the file's, or the file has none.
6. `unknown-ownership`: on `tokens`, for a review whose `review` mark is unknown.

A field whose value isn't known holds `{"availability": "unavailable", "reason": R}`. A pass's `dispositions` already uses this shape when no round is recorded, so no new shape is added.

In a branch with its own folder every mark is `confirmed`, and every field keeps the value it has today.

## Review entry (`measurement.json`, `reviews[]`)

Existing fields stay, and two are added:

| Field | Values | Rule |
| --- | --- | --- |
| `kind` | `run`, `pass` | `run` for a review group run from its run folder, `pass` for a plan or testing review |
| `ownership` | `{"review": M, "results": M}` | `M` is a mark |

1. A review group run, and a testing pass built from the branch's own writes, read `confirmed` for `review` and `results`. A testing pass built only from a read of the skill reads `no-own-write` for both.
2. A plan pass in a shared folder reads `review` `confirmed` when its `plan-review.md` write is in the branch's logs, and `no-own-write` for both marks otherwise. A pass with its write reads `results` `unknown` with `shared-plan-results`, since only timing pairs a pass with a scan section and with its neighbours.
3. When `results` is unknown, the entry's `findings`, `ended` verdict, `from_fixes`, `reason`, and `due` hold the unavailable shape with the `results` mark's reason, `shared-plan-results` or `no-own-write`. Its `dispositions` hold it with `shared-plan-results`, and `method` and `inputs` are left out. The pass keeps its `review` mark, its reviewer, and its tokens.
4. In a shared folder, a testing pass's `dispositions` holds the unavailable shape with `shared-plan-results`, while its `review` and `results` stay `confirmed`. That's because only time places a round beside a pass. The round's own entry in `rounds` carries what was decided.
5. If a pass's `review` mark is unknown, its `tokens` read unavailable with `unknown-ownership`. A confirmed pass keeps its tokens, measured or unavailable with its own reason. When one reviewer agent wrote several passes, its earliest confirmed pass holds its tokens, or its earliest pass when none is confirmed, and each other pass names that one. So a confirmed pass's tokens are never counted in an unknown one, and the iteration breakdown credits the same pass.
6. An unfinished pass, and one that ended with no round recorded, still gets an entry and a mark by the same rules. An incomplete review group run writes no run state (`docs/reference.md`), so it gets no entry.

## Round entry (`measurement.json`, `rounds[]`)

The summary has a `rounds` list beside `reviews`, with one entry for each plan and testing round file the leave-out rule kept, in every folder.

| Field | Meaning |
| --- | --- |
| `review` | `plan-review` or `testing-review` |
| `round` | The round number |
| `ownership` | A mark, with a reason when unknown |
| counts, `by_evidence` | What `_round_dispositions` computes today |

A round is confirmed when the branch's events hold exactly one creating `review-round` event for that review and round, and its `recorded_at` equals the file's (research R3). In a branch with its own folder every round is confirmed. An unknown round keeps its counts in its entry, so the per-round evidence stays in the summary.

## Existing figures that count only confirmed records

Each figure below counts findings from confirmed rounds and from review group runs, and nothing else. In a branch with its own folder that is every finding, so the figures don't change.

1. `findings.groups`: each plan and testing group gains an `unknown` count, holding the findings in its unknown rounds. They stay visible without raising the confirmed figures.
2. `findings.effort`: lists fixed findings from confirmed rounds and runs only, so an unknown round's fix commits never count as this branch's rework.
3. `findings.security`: follows the same rule in both directions. A confirmed round's security finding still counts as raised, and counts as `confirmed` when its `vulnerability` is `confirmed`. That `confirmed` is the vulnerability classification and has nothing to do with ownership. `measurement.md` prints no security line today, and this change adds none. `docs/reference.md` says what `confirmed` means there.
4. In a shared folder, a confirmed round's dispositions aren't attached to a pass. They count once, in the ownership block and in `findings.groups`.

## Ownership block (`measurement.json`, `ownership`)

```json
{
  "shared": true,
  "confirmed": {"reviews": 2, "rounds": 2, "findings": 30,
                "by_disposition": {"applied": 20, "rejected": 10},
                "tokens": {"value": 18000, "complete": true}},
  "unknown": {"reviews": 3, "rounds": 2},
  "range": {"reviews": [2, 5], "rounds": [2, 4], "findings": [30, 41]}
}
```

1. `reviews` counts every entry in `reviews` by its `review` mark. That covers review group runs, which are always confirmed, and plan and testing passes, including an unfinished one and one that ended with no round recorded.
2. `rounds` counts the entries in `rounds`. A review group run's finding table isn't a round here.
3. `confirmed.findings` counts distinct findings once each, across confirmed rounds and review group runs. A confirmed plan pass's stated counts don't add to it.
4. `confirmed.by_disposition` counts dispositions in confirmed rounds and runs. It has no range (spec, Clarifications).
5. `confirmed.tokens.complete` is `false` when any confirmed review's tokens are unavailable. A pass whose tokens are `counted_in` an earlier pass doesn't make it `false`, since that pass's agent holds the tokens in the total.
6. Each range runs from the confirmed count to the confirmed count plus the unknown count.
7. A branch with its own folder has `shared: false`, no unknown, and ranges whose two ends are equal.

For example, a child branch with 2 `code` runs, 2 confirmed plan passes, and 3 unknown plan passes reports `reviews` 4 confirmed and 3 unknown, the range 4 - 7, and the compact line "reviews 4 confirmed, 3 unknown (code 2, plan 5)".

## Cost estimate (`round_cost` in `_cap_facts.py`)

For each group, the cost estimate takes the last entry with `kind` `run`, a confirmed `review` mark, and measured tokens. If a group's last run has unavailable tokens, it falls back to the run before it. If a group has no such entry, the whole cost is unknown rather than a partial sum. A schema 1 summary, or any review with no `kind` or `ownership`, also makes the cost unknown.

## Summary top level

The summary carries `schema` 2, `rules` one forward, the `rounds` list, and the `ownership` block. `uncertain` means only that a record may be another branch's (`mixed`). `inherited` stays.
