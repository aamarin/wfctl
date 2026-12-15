# Contract: recording a round

## Command

```
wfctl review findings --report plan-review --file table.json
wfctl review findings --report testing-review --file table.json
```

It reads `plan-review.md` or `testing-review.md` in the folder `wfctl feature-paths` prints. On success it exits 0:

```
✓ recorded 8 findings for plan-review round 002, 3 undecided
  <path>
```

On a refusal it exits 1, prints one `✗` line per problem and one line saying what to do, and writes nothing.

## Table

A JSON list. It holds only the findings the agent decided, so `[]` is valid.

```json
[
  {"id": "PR-001", "disposition": "applied",
   "evidence": {"kind": "doc", "ref": "plan.md 9f2c1e0d4b6a8c2e1f3a5b7d9e0c2a4f6b8d0e1c"}},
  {"id": "PR-002", "disposition": "deferred", "evidence": {"kind": "issue", "ref": "#1234"}},
  {"id": "PR-009", "disposition": "rejected", "evidence": {"kind": "code", "ref": "wfctl/cli.py:88"},
   "same_as": "PR-004"}
]
```

`id`, `disposition`, and `evidence` are required. `same_as`, `commits`, `rule`, `summary`, `security`, and `vulnerability` are optional and mean what they mean for a code review.

## Evidence for a document fix

For `applied` or `accepted` with no `commits`, the evidence is kind `doc`, and its `ref` is a file in the spec folder, a space, and its 40-character identity:

1. `test-plan.md` is identified by its planned part. Every other file is identified by `cat <file> | git hash-object --stdin`.
2. The identity is the file's current one, or the one already stored for that finding in this round.
3. It isn't the identity the review read. For `test-plan.md`, that's the planned-part row of `testing-review.md`, for both reviews, and a plan review finding also needs a file that differs from the `test-plan.md` row of `plan-review.md`. With no row for `test-plan.md`, or none for `plan.md` in a plan review, the fix is refused. A `test-plan.md` the plan review listed as `absent` needs only rule 2, and so does any other file no row names.
4. While a security finding's details are withheld, wfctl checks the identity and stores only the kind `doc`.

`same_as` takes a bare ID. If an earlier round has that ID, the link names the latest such round. Otherwise, it names this round.

## What readers can rely on

#1187, #1189, and #1198 read this file. Its format is the one in `data-model.md`. A missing `disposition` on an open finding means undecided, and a missing file means unrecorded. Neither means resolved.

## Measurement

Each plan and testing pass under `reviews[]` gets:

```json
"dispositions": {
  "availability": "measured", "round": 2,
  "raised": 5, "distinct": 2, "repeated": 3, "duplicates": 0, "fixed": 3, "undecided": 3,
  "by_disposition": {"applied": 1, "deferred": 1}, "by_evidence": {"doc": 1, "issue": 1}
}
```

A pass with no round reads `{"availability": "unavailable", "reason": "not-recorded"}`. A file that doesn't parse reads `unavailable` with `unparsable`, `unknown-format`, or `invalid-entry`. The top-level `findings.groups` gains `plan-review.md` and `testing-review.md`. There, `raised`, `distinct`, `repeated`, `duplicates`, and `by_disposition` add up the rounds. `fixed` and `undecided` count each ID once, by its latest recorded round.

## Status

A fifth entry at the end of `facts`:

| Value | Detail |
| --- | --- |
| `unmet` | `2 open MAJOR findings have no disposition: PR-002, PR-007` |
| `met` | `every open MAJOR finding has a disposition` |
| `n/a` | `no plan review report` |
| `unmet` | `can't read plan-review.md: <first problem>`, or the round file's name |
