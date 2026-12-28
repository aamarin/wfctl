# Data model: Measurements stay private by default

## Measurement folder

`$XDG_STATE_HOME/wfctl-private/<project>/<branch>/measurement/`

| File | Holds |
| --- | --- |
| `measurement-records.jsonl` | every record, unchanged in format |
| `measurement.json` | the summary, with the records file's digest |
| `measurement.md` | the report |
| `.written-by/<checkout>` | which checkout wrote here, and never sent |

A folder is saved when the summary parses and its digest matches the records file.

## Setting

`measurement_repo` in the main checkout's `.wf-skills-manifest.json`: the path of a local checkout. A missing key means none.

## Copy in the private repository

`measurements/<project>/<branch>/` holds the first three files. Each sync replaces them, and Git keeps the earlier versions.

## Sync result

| State | Meaning | `store measurements` exits |
| --- | --- | --- |
| `unset` | no path set | 0 |
| `refused` | the path can't be used, with the reason | 1 |
| `sent` | something was pushed | 0 |
| `current` | nothing to push | 0 |
| `failed` | the copy, commit, or push failed, with the reason | 1 |

Every state also carries the folders that were skipped because another checkout wrote to them.

## Store outcome

`holds_measurement`: the store committed the spec files and pushed nothing, because an unpushed commit holds a measurement. It carries those commits and exits 1.