# Data model: live scenario evidence stays private (#1432)

## The private folder

```text
$XDG_STATE_HOME/wfctl-private/.live-scenarios/<project>/<run>/
├── record.json                # fixed fields, and the only file that syncs
├── run.json                   # the plan, any build error's text, and the summary's path
├── .written-by/               # which checkout wrote it, as measurements have
├── .lock                      # held while a runner or a recheck writes
└── <name>/<n>/                # one attempt's evidence, as today
```

The temporary folder still holds the tested install, the attempt's repository, and the session's home with the login. It's deleted when the run ends or the runner dies.

## `record.json`

One function writes it, field by field. It never copies an object from the evidence.

For the run:

| Field | Rule |
| --- | --- |
| Format, scenario, attempts planned | A whole number |
| Variant | A name from the list in `_record.py` |
| wfctl commit, runner commit | 40 hexadecimal characters |
| Model asked for | `claude-` and then small letters, digits, and hyphens, up to 64 characters in all |
| Effort | A name from a list |
| Claude Code version | Three numbers, read before the first session, or none when `claude --version` doesn't give them |
| Why a variant can't run | A name from a list, with no detail |

For each attempt:

| Field | Rule | Empty until it ends |
| --- | --- | --- |
| Attempt | A whole number | No |
| Started | A time from the runner's clock | No |
| Starting repository, prompts, allowed tools | A SHA-256 the runner computed | No |
| Installed instructions | A SHA-256 that `install-skills` recorded, read before any session starts, or none when it can't be read. The attempt ends as `not set up` if it can't be read, or if the repository gives another one when the attempt starts | No |
| Permission mode | A name from a list | No |
| Ended | A time from the runner's clock | Yes |
| Evidence digest | A SHA-256 the runner computed | Yes |
| Model shown | `same`, `other`, or `not shown`, and a valid date if the name shown is the one asked for with a date added | Yes |
| Finished, locked out | Yes or no | Yes |
| Why it stopped, why it doesn't count, why evidence is missing | A name from a list, with no detail | Yes |
| Cost of each session | From $0 to $1,000 with 4 decimals, or unknown | Yes |

For each time a check looked and found something new:

| Field | Rule |
| --- | --- |
| Check | A name from the list in `_record.py` |
| Number, place in the report | A whole number |
| ID, version of the checks | A SHA-256 the runner computed |
| Runner commit | 40 hexadecimal characters |
| Looked at | A time from the runner's clock |
| What it found, the agent's chance, the answers it takes | A name from a list |
| Looks for finished work | Yes or no |
| Known failure | None, or a whole number up to 999,999 |

These are all the values that `judge`, `result_of`, and `compare` in `_results.py` read, apart from text. "Looks for finished work" matters when an attempt's last command was refused. Such an attempt passes only if each check that looks for work passed.

The fields that are empty until an attempt ends are all empty or all filled. The one exception is an attempt that ended with a reason from "Why an attempt has no full evidence". It has its start and end times, its reason, and its costs, and no results. With `bad field` it also has its evidence digest. With the other three, the digest is there when the evidence can be read. A reader refuses any other mix.

A variant or a check is written only if its name is on the list in `_record.py`. A reader also takes a name that isn't on the list, if it's made of small letters, digits, and hyphens, starts with a letter, and has up to 40 characters. A recheck keeps the results of such a check exactly as they were.

A reader also refuses a record that isn't written exactly the way wfctl writes it, since a field given twice, or a number with extra digits, could hold data.

A cost is rounded because a program in a session can write to Claude Code's output, and a cost with 17 digits could hold data.

A reader refuses a record with a field that isn't listed, a missing field, or a value that breaks its rule. It names the field and never the value. A variant or check it doesn't know is the one exception, as `plan.md` § Part 3 says.

These stay with the evidence: a check's rule and quoted evidence, refused commands, error text, file names, warnings, recommendations with their notes, and the path of the summary.

## The digest

A SHA-256 over each file's path and SHA-256, in order of path. It covers what the session left, and leaves out `steps/` and `recommendations.jsonl`, which later commands add to. Nothing depends on those two for a result.

## Why an attempt has no full evidence

| Value | Meaning |
| --- | --- |
| `not set up` | The attempt's first session couldn't be set up |
| `broke off` | Part of the attempt's evidence was lost while the session ran |
| `not written` | The disk was full, or the evidence couldn't be written |
| `bad field` | A value broke its rule, so the record leaves out the attempt's results |

An attempt with one of the first three doesn't count, in a report or after a recheck, because a check could read missing evidence as something the agent didn't do. The files that were saved stay. With `bad field`, the evidence is whole, and this machine can still report on it.

## Labels

| The attempt | Evidence here | Digest | Label |
| --- | --- | --- | --- |
| Ended | Yes | Matches | Checked again here |
| Ended | No | | Recorded |
| Ended | Yes | Doesn't match | Evidence changed. The recorded result shows, and a recheck is refused |
| Never ended, and the lock is held | Yes | | Still going. A recheck of the run is refused |
| Never ended, and nothing holds the lock | Any | | Started and never ended. It reads as not run, its cost is unknown, and a recheck leaves it as it is |

## In the private repository

`live-scenarios/<project>/<run>/record.json`. A run's name has its time and commit. The sync replaces a copy only if this machine's has every start, every result, and every known cost in it. A run that's still going isn't sent.
