# Contract: finding records, for the branches that read them

#696 (PR 1185) and #1180 (PR 1188) read the finding records this branch writes. This file states what they can rely on. It holds as of the `1159-finding-records` head named in PR 1193, and changes to it are made here first.

There are two layers. A branch that reads a run's folder reads `findings.json`. A branch that reads `wfctl measure`'s output reads the `finding` and `finding-table` records. Prefer the measurement records, since they are validated again on every read and never hold typed text.

## 1. `findings.json`, one per run folder

Path: `reviews/<group>/runs/<NNN>/findings.json` in the branch's state directory, beside `run.json` and the reports. Its writer is `wfctl review findings`, and no other code writes it. The full field list and the refusal rules are in `data-model.md` § `findings.json` in this folder.

The fields a reader can use:

| Field | Always present | Values |
| --- | --- | --- |
| `format` | yes | `findings 1`. Any other value means the reader must treat the file as unknown, never guess |
| `group`, `run`, `recorded_at` | yes | the group name, the run number, a UTC time |
| `reports` | yes | each counted report's slot and SHA-256, including a clean report with no entries |
| `entries[].id` | yes | `<group>/<NNN>/<slot>/<n>`, stable for the life of the report |
| `entries[].slot`, `n`, `severity`, `disposition` | yes | `severity` is lower case; `disposition` is one of `applied`, `accepted`, `rejected`, `unverified`, `deferred`, `escalated` |
| `entries[].evidence.kind` | yes | `test`, `check`, `code`, `issue`, `held`, `doc`, `none` |
| `entries[].evidence.ref` | no | free text. Withheld for a security finding unless the trunk opts in |
| `entries[].commits` | for `applied` and `accepted` | full SHAs on the branch. Withheld for a security finding unless the trunk opts in |
| `entries[].commit_count` | only when `commits` is withheld | an integer |
| `entries[].same_as` | no | the `id` of the finding this one repeats, in this run or an earlier run of the same group |
| `entries[].rule`, `summary` | no | free text. Withheld for a security finding unless the trunk opts in |
| `entries[].security` | only for a security finding | `true`, also in the security group |
| `entries[].vulnerability` | no | `confirmed`, `weakness`, `not-security` |
| `entries[].withheld` | only when something was withheld | a list drawn from `summary`, `evidence.ref`, `rule`, `commits` |

## 2. Unknown, withheld, and absent are three different answers

1. **Absent.** A field nobody gave is left out, never written as `null`, `0`, or an empty list. A reader must not read a missing field as zero or false.
2. **Withheld.** A field listed in `withheld` exists but isn't stored. In measurement output it reads as the string `withheld`. A reader must not count a withheld commit list as empty, and must not try to recover the value from git or the reports.
3. **Unknown.** A run with no `findings.json`, or one that doesn't parse, has no findings data at all. Measurement marks its table `unavailable` with a reason: `not-recorded`, `unparsable`, or `unknown-format`. A table with any entry measurement can't read is `unavailable` with reason `invalid-entry`, and the run's earlier stored findings are kept. A reader reports it as unavailable, never as a run with zero findings.
4. **Partial.** A table whose reports changed after recording is `partial` with reason `report-changed`. Its counts are kept, but it is not evidence. In particular, it can't show that a later run didn't raise a defect again, so it doesn't make a fix read `verified`.
5. **Verified.** A fix reads `verified` only with evidence after it. Either a later completed run of the group, whose table is `measured`, covered the fixing commit and didn't raise the defect again. Or a full verify passed after the commit, was conclusive, and ran on the fixing commit or a later first-parent commit on the branch, merges of the trunk included. Anything less reads `unverified`. Commit records carry `parent`, the first parent, and `merges`, the merge commits made on top of the commit, so a reader can follow the chain without git.

## 3. Measurement records, from `wfctl measure`

`measurement-records.jsonl` holds one `finding-table` record per run and one `finding` record per entry.

- `finding-table`: `id` (`<group>/<run>`), `ts`, `group`, `run`, `availability` (`measured`, `partial`, or `unavailable`), `reason` when not measured, and `slots`, holding only reviewer ids.
- `finding`: `id`, `ts`, `group`, `run`, and any of `slot`, `severity`, `disposition`, `same_as`, `security`, `vulnerability`, `rule`, `commits`, `commit_count`, `withheld`, `evidence_kind`. Each field is checked again against the values above, and one that fails is dropped rather than copied.
- Never copied: `summary` and `evidence.ref`, for any finding, since both are typed text and the records are pushed with the specs.

The summary shape built on these is in `measure-findings.md` in this folder.

## 4. What each dependent branch should and shouldn't do

- **#696** reads earlier rounds' findings so a later round can skip rebuilding context. It should key on `id` and follow `same_as`. It shouldn't read `summary` from a security entry, since that is absent unless the trunk opts in.
- **#1180** attributes tokens to findings. `effort[].tokens` reads `{"availability": "unavailable", "reason": "not-attributable"}` today, and #1180 replaces that value. It shouldn't change `verification` or the `availability` rules above, which this branch owns.
- **Both** can rely on IDs staying put. `wfctl review findings` refuses to record a run again once one of its reports has changed, and a run recorded again keeps its earlier security marks.
- **Neither** should write `findings.json` or add fields to it. A new field goes through this branch's record, `finding-records-beside-reports`, first.

## 5. Out of scope here

Plan review and testing review findings (#1182), the text report (#1187), and the storage policy for security findings (#1175) aren't part of this contract. #1175 is expected to replace the withholding rule, and it keeps the record format.
