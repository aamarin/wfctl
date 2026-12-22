# Contract: the table `wfctl review findings` accepts

`wfctl review findings <group> --file <table.json>` reads a JSON list with one object per finding. A plan or testing review round takes the same objects, named by `id` instead of `slot` and `n`.

## A consequential row

```json
{"slot": "c1", "n": 2, "disposition": "deferred",
 "evidence": {"kind": "issue", "ref": "#1340"},
 "material": "no", "requirement": "AC4: name the checks left alone",
 "decides": "agent", "origin": "change",
 "investigation": {"read": ["README.md § Scope"],
                   "ran": ["uv run pytest tests/test_scope.py: passed"],
                   "correction": ["name the skipped checks in the report"]}}
```

`investigation` is optional on every row, and any of its four keys can be left out.

## A maintainer row

```json
{"slot": "c2", "n": 1, "disposition": "unverified",
 "evidence": {"kind": "none"},
 "material": "unknown", "requirement": "AC8: an edit made during the wait is refused",
 "decides": "maintainer", "decision": "fix-outside-scope",
 "decision_scope": "refuse a decided save with no --issue-text, on this branch only"}
```

A maintainer row takes any disposition the row's review accepts. `escalated` is accepted only in a testing review round, or in a code review group that runs `testing-review` on the trunk, and it needs evidence other than kind `none`, such as `{"kind": "issue", "ref": "#1340"}`.

## Rules every row still passes

The new checks run after the rules each row already passes, and they don't change those rules. This list follows `rule_problems` and `resolve_commits` in `wfctl/evidence/_findings.py`, which both write paths call:

1. A security finding gives no `summary`, `evidence.ref`, or `rule` unless the trunk's `wfctl.json` sets `file_security_findings` to true. In a plan or testing review round, a fix shown by a document's identity (`applied` or `accepted`, evidence kind `doc`, no commits) still gives its ref, since wfctl drops it from the record.
2. `escalated` is accepted only as the maintainer row above says.
3. A security finding can't be `deferred`. Use `unverified` with evidence kind `held` or `issue`.
4. Any other `deferred` row needs evidence kind `issue`.
5. Evidence kind `none` is only for `unverified`, and `held` only for an unverified security finding.
6. Every row gives `evidence.ref` unless its kind is `none` or the ref is withheld. As a result, a security row with filing on gives a ref, such as `{"kind": "issue", "ref": "#3"}` or `{"kind": "held", "ref": "private, until fixed"}`, and the same row with filing off gives none.
7. An `applied` or `accepted` row names at least one commit in `commits`, except for the document fix in rule 1.
8. Each commit in `commits` is a SHA of at least 7 characters, on this branch.

## A fixed row

```json
{"slot": "c1", "n": 1, "disposition": "applied",
 "evidence": {"kind": "test", "ref": "tests/test_scope.py::test_x"},
 "commits": ["a5c2ee9"]}
```

## A materiality-only row

In a plan or testing review round, a row may give only `material` for an open MAJOR or MINOR finding. The finding stays undecided, and the row records its materiality.

```json
{"id": "PR-007", "material": "no"}
```

1. A round that leaves an open MAJOR or MINOR finding with no materiality, from its row or carried from an earlier round for the same unchanged finding, is refused. A disposition doesn't stand in for materiality, so an `applied` or `accepted` row with no `material` and nothing to carry is refused too.
2. An open BLOCKER needs no materiality.
3. A code review table can't give this row, since every code review finding gets a disposition.
4. The row holds exactly `id` and `material`. A row with no disposition and any other key is refused as today, for its missing disposition.
5. An open BLOCKER, or a finding that isn't open, can't take this row.
6. `material_of` is wfctl's, and a table that gives it is refused as an unknown field.

When the round is recorded, the output names each undecided finding:

```text
✓ recorded 7 findings for plan-review round 002, 2 undecided
  PR-006 MAJOR material: yes
  PR-007 MINOR material: no
  <path>
```

## Refusals

Each refusal names the finding and exits 1, and nothing is written.

| Row | Message |
| --- | --- |
| consequential, missing a field | `<id> is <disposition>, so it needs material, requirement, and decides; missing: <fields>`, and on a withheld security finding `material and decides` only, or `material` alone in a plan or testing review round |
| a value outside its list | `<id> has an unknown <field>: <value>` |
| maintainer row, no `decision` | `<id>: decides is maintainer, so it needs decision` |
| `origin_commit` not on the branch | `<id>: origin_commit <sha> isn't on this branch` |
| `origin_commit` without `origin` `correction` | `<id>: origin_commit is only for origin correction` |
| an empty `investigation` | `<id> has an empty investigation` |
| an `investigation` key other than `read`, `ran`, `left`, or `correction` | `<id> has an unknown investigation key: <key>` |
| an `investigation` key whose value isn't a list of strings | `<id>: investigation <key> must be a list of text` |
| security row with `requirement`, `decision_scope`, or `investigation`, filing off | `<id> gives <field>, which a security finding can't carry unless the trunk's wfctl.json sets file_security_findings to true` |
| a round leaving an open MAJOR or MINOR with no materiality | `<review> round <NNN> leaves <ids> with no materiality; give each one material, alone or beside its disposition` |
| a materiality-only row in a code review table | `<id> gives material with no disposition, which only a plan or testing review round takes` |
| a materiality-only row for an open BLOCKER | `<id> is a BLOCKER, which is material by definition; give it a disposition or leave it out` |
| a materiality-only row for a finding that isn't open | `<id> is <status>, and only an open finding takes material with no disposition` |
