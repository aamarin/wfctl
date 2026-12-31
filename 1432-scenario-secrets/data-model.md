# Data model: live scenario evidence stays private (#1432)

## The private folder

```text
$XDG_STATE_HOME/wfctl-private/.live-scenarios/<project>/<run>/
├── record.json                # fixed fields, and the only file that syncs
├── run.json                   # the plan, any build error's text, and the summary's path
├── .written-by/               # which checkout wrote it, as measurements have
└── <name>/<n>/                # one attempt's evidence, as today
```

The temporary folder still holds the tested install, the attempt's repository, and the session's home with the login. It's deleted when the run ends or the runner dies.

## `record.json`

One function writes it, field by field. It never copies an object from the evidence.

| Field | Rule |
| --- | --- |
| Format, scenario, attempt, attempts planned | A whole number |
| Variant, check | A name in the runner's code |
| wfctl commit, runner commit | 40 hexadecimal characters |
| Starting repository, prompts, allowed tools, installed instructions, checks, step, evidence digest | A SHA-256 the runner computed |
| Model asked for | A full Claude model ID, up to 64 characters |
| Model shown | `same`, `other`, or `not shown`, and a valid date if the name shown is the one asked for with a date added |
| Effort, permission mode | A name from a list |
| Claude Code version | Three numbers, read before the session starts |
| Started, recorded, or checked at | A time from the runner's clock |
| Finished, locked out | Yes or no |
| Why it stopped, why it doesn't count, why it can't run, why evidence is missing | A name from a list, with no detail |
| Cost of each session | From $0 to $1,000 with 4 decimals, or unknown |
| What a check found, the agent's chance, the answers it takes | A name from a list |
| Known failure | An issue number from the runner's code |

A cost is rounded because a program in a session can write to Claude Code's output, and a cost with 17 digits could hold data.

A reader refuses a record with a field that isn't listed, a missing field, or a value that breaks its rule. It names the field and never the value.

These stay with the evidence: a check's quoted evidence, refused commands, error text, file names, warnings, recommendations with their notes, and the path of the summary.

## The digest

A SHA-256 over each file's path and SHA-256, in order of path. It covers what the session left, and leaves out `steps/` and `recommendations.jsonl`, which later commands add to.

## Why an attempt has no full evidence

| Value | Meaning |
| --- | --- |
| `not set up` | The attempt's first session couldn't be set up |
| `broke off` | Part of the attempt's evidence was lost while the session ran |
| `not written` | The disk was full, or the evidence couldn't be written |
| `bad field` | A value broke its rule, so the record leaves out the attempt's results |

An attempt with one of the first three doesn't count, because a check could read missing evidence as something the agent didn't do. The files that were saved stay. With `bad field`, the evidence is whole, and this machine can still report on it.

## Labels

| Evidence here | Digest | Label |
| --- | --- | --- |
| Yes | Matches | Checked again here |
| No | | Recorded |
| Yes | Doesn't match | Evidence changed. The recorded result shows, and a recheck is refused |

## In the private repository

`live-scenarios/<project>/<run>/record.json`. A run's name has its time and commit. The sync replaces a copy only if every start, result, and cost in that copy is also in this machine's.
