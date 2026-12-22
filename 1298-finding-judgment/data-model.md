# Data model: the finding record's judgment fields

Each row of the table the agent gives `wfctl review findings` describes one finding. These fields are new, and every one is optional on an `applied` or `accepted` row.

| Field | Values | Required when | Stored on a withheld security finding |
| --- | --- | --- | --- |
| `material` | `yes`, `no`, `unknown` | the disposition is `rejected`, `unverified`, `deferred`, or `escalated`; and in a plan or testing review round, for every open MAJOR or MINOR finding, from its row or carried (rules 12 - 14) | yes |
| `requirement` | text naming the requirement, invariant, or accepted decision affected | same as `material`, except on a withheld security finding | no, refused |
| `decides` | `agent`, `maintainer` | same as `material`, except on a withheld security finding in a plan or testing review round | yes in a code review's private record; no, refused, in a plan or testing review round |
| `decision` | `waive-obligation`, `accept-risk`, `add-requirement`, `fix-outside-scope`, `rule-on-expected-result` | `decides` is `maintainer` | yes in a code review's private record; no, refused, in a plan or testing review round |
| `decision_scope` | text saying which requirement, risk, and commits a yes covers | never; recommended with `decision` | no, refused |
| `origin` | `change`, `correction`, `base`, `unknown` | never | yes in a code review's private record; no, refused, in a plan or testing review round |
| `origin_commit` | a SHA of at least 7 characters, on the branch | never; only when `origin` is `correction` | checked, then left out, and counted in `withheld` |
| `investigation` | an object with any of `read`, `ran`, `left`, and `correction`, each a list of short strings | never; `references/finding-judgment.md` asks for it on a consequential finding | no, refused |

The `investigation` keys hold:

| Key | Holds |
| --- | --- |
| `read` | The sources the agent opened, such as `spec.md § FR-006` or `wfctl/evidence/_rounds.py:339` |
| `ran` | Each check the agent ran, with its result |
| `left` | Each check the agent left alone, with the reason its evidence still holds |
| `correction` | The smallest correction that is enough, or why none is needed |

## Rules

1. A row that is `rejected`, `unverified`, `deferred`, or `escalated` and leaves off `material`, `requirement`, or `decides` is refused, naming each missing field. On a security finding whose details are withheld, `requirement` isn't required, since rule 5 refuses it, and the row still needs `material` and `decides`. In a plan or testing review round, rule 5 refuses `decides` too, so the row needs only `material`.
2. A value outside its list is refused, naming the field and the value.
3. A row with `decides` `maintainer` and no `decision` is refused.
4. An `origin_commit` that isn't a commit on the branch is refused. One on a row whose `origin` isn't `correction` is refused. The check reads the branch's commits even when no row gives `commits`.
5. On a security finding in a repository whose trunk doesn't set `file_security_findings`, a row giving `requirement`, `decision_scope`, or `investigation` is refused, as a summary is today. `origin_commit` is checked and not stored, since `decision_fields` leaves out every withheld name. The entry's `withheld` list names all four alongside the four it names today. A setting turned on only in the branch's `wfctl.json`, or one wfctl can't read from the trunk, counts as off. A plan or testing review round is kept in the spec folder, which the spec store publishes, so there a security finding's row giving `origin`, `decision`, or `decides` is refused too, the entry's `withheld` list names eleven fields, and the row needs only `material` (maintainer, 2026-12-22; `decides` added after security run 003).
6. An `investigation` that is empty, has a key other than the four, or holds anything other than a list of strings under a key is refused. A row with no `investigation` is accepted.
7. When a later table makes an earlier run's or round's finding a security finding, `withhold` strips the earlier entry of every name in `WITHHELD`, the four new ones included. An earlier round's entry also loses `origin`, `decision`, and `decides`, even one withheld under the eight names. The same happens to an entry a round recorded again carries forward from its earlier record.
8. An unknown field is still refused.
9. A record written before this change has none of the fields and stays valid.
10. Each row still passes the disposition rules it passes today, which `contracts/finding-table.md` § Rules every row still passes lists. A security finding can't be `deferred`, and `escalated` is accepted only on a testing review finding.
11. A row is a security finding when any source on plan.md § Where each new field goes's Classify rows makes it one, not only when it carries its own `security` mark.

12. In a plan or testing review round, a row may give only `material` for an open MAJOR or MINOR finding. The entry stores `material` with no disposition, and every reader of undecided findings still reads it as undecided. A code review table can't give this row.
13. A round that leaves an open MAJOR or MINOR finding with no materiality is refused, naming each one. An open BLOCKER needs none.
14. A finding's `material` carries to a later round only from the same finding id in the same review, and only while the finding's block of lines in the report hashes to the stored `material_of`. Nothing carries for a security finding, and no `material_of` is stored for one.

`material_of` is stored by wfctl beside `material` on a plan or testing review entry, and holds the identity of the finding's block in the report when `material` was recorded. It isn't in `DECISION_FIELDS`, so a table can't give it, and `_stored_decision_problems` doesn't read it.

## Relationships

`WITHHELD` grows from four names to eight. `_measure/_sources.py` validates a stored `withheld` list against that constant, so an older list of four still reads, and `wfctl measure` drops the new fields until #1340 teaches it to read them. `_rounds.py` `round_problem` and `_findings.py` `_recorded` validate `withheld` against the same constant. An older wfctl, whose constant has four names, refuses a round or treats a run as unrecorded when an entry's `withheld` names a new field. `plan.md` § Risks says why that's acceptable.

`wfctl status --json`'s `checks` list isn't part of the finding record. `contracts/status-checks.md` gives its fields, and it reads the existing verify, walkthrough, plan review, test plan, scan, and review records without writing to any of them.
