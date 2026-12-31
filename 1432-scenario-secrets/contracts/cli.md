# Contract: what the command prints

The commands and their arguments don't change. A run that stops before a session gives 2. The exit codes keep their meanings, except that a comparison now gives 1 when a failure stands in either run, as a report does.

## The plan

| What | The line |
| --- | --- |
| Always | `Evidence stays on this machine, in <folder>` |
| A repository is named, and it passes | `Results and costs go to the private repository at <path>, live-scenarios/<project>/` |
| None is named | `Results and costs stay on this machine. To keep a copy, name a private repository with \`wfctl measurement-repo\`` |
| It's refused | `Results and costs stay on this machine: <wfctl's reason>` |
| `CLAUDE_CODE_OAUTH_TOKEN` is set | `warning: CLAUDE_CODE_OAUTH_TOKEN has no known end, and it can stay in the evidence` |

A repository that's missing or refused doesn't stop a run.

## Problems that stop a run

| Problem | The message says |
| --- | --- |
| The private folder is refused | wfctl's reason and its hint |
| No Claude token, or less than an hour left | To sign in again |
| Claude's login file can't be read | The file's path, and none of its text |
| `strace` or `pkill` is missing | How to install it |
| `--model` isn't a full Claude model ID, or `--effort` isn't a known level | What it takes |
| A run with this name exists | That a run never replaces another one |

## After a run or a recheck

| What happened | The line |
| --- | --- |
| Sent | `Sent <n> records to the private repository` |
| Nothing new | `The private repository is up to date` |
| Not sent | `The record stays on this machine: <reason>. The next run or recheck sends it` |
| The other copy has more | `The private repository's copy of <run> has results this machine doesn't, so it stays` |
| A record isn't one wfctl could have written | `The record of <run> wasn't sent, since <reason>`. The reason never quotes the record |
| A field broke its rule | `<name>: \`<field>\` isn't a value the record can hold, so only its cost was recorded. The evidence is in <folder>` |

None of these changes the exit code.

If a recheck finds a value that breaks its rule, it prints `<attempt>: \`<field>\` isn't a value the record can hold, so its earlier results stay as they were`, and gives the exit code 2.

| What happened | The line |
| --- | --- |
| The record couldn't be written | `The record of <name> couldn't be written, so no later attempt starts. This attempt cost <cost>` |
| A recheck of a run that's still going | `<run> is still going. Check it again once it ends` |

Both give the exit code 2.

## Reports

A report runs today's checks on evidence that's here and saves nothing. An attempt that never ended reads `it started and never ended`. When the record has checks this version doesn't know, the report says how many it left out.

Each result has one of these labels:

1. `checked again here`
2. `recorded <date>, checks <commit>`, with the first 12 characters of the commit
3. `evidence changed, recorded <date>`

| What happened | The line |
| --- | --- |
| Only the record is left | `the quoted evidence isn't on this machine`, in place of each quote |
| The run is still going | `<run> is still going, so some of its results are missing.` An attempt with no result yet reads `it's still going` |
| The record has checks this version doesn't know | `this version doesn't know <n> of its checks, so the report leaves it out`. The attempt can't pass, and no name is printed |
| The record has variants this version doesn't know | `Variants this version doesn't know, which this report leaves out: <n>`, and the exit code isn't 0 |
| A variant has no checks in this version | Its results have the label `recorded <date>, checks <commit>`. A recheck says `<attempt>: this version has no checks for it, so its earlier results stay as they were`, and the exit code isn't 0 |
| A recheck of changed or missing evidence | `<attempt> couldn't be checked again: its evidence changed since the run`, or `its evidence isn't on this machine` |

## Comparisons

Each variant is compared by itself. A comparison uses today's checks for a variant that still has checks when both runs have its evidence here, unchanged. Otherwise, it uses a version of the checks that both records have for that variant: the one with results for the most attempts, and the newest of those. It saves nothing. If a run's variants have different labels, each scenario shows its own label for each run.

A failure that a report of either run shows is always counted or named in the comparison. The exit codes are:

1. 0: the counts can be relied on, and no failure stands in either run.
2. 1: the counts can be relied on, and a failure stands.
3. 2: the counts can't be relied on. A variant couldn't be compared, a check broke, this version doesn't know a variant, or the counts leave out a failure.

A known failure and a cleared one don't change the exit code. If a variant can't be compared, the other variants are still compared. That includes a variant with no result in one of the runs. Each run's own results for it come from one version of the checks.

| What happened | The line |
| --- | --- |
| The setups differ | `These runs can't be compared, since these differ:` and each difference |
| No version in common for any variant | `Nothing was compared, since no version of the checks gave results in both runs.` and each run's own results |
| No version in common for some variants | `No version of the checks gave results in both runs for <variants>, so it wasn't compared.` and each run's own results |
| What to do next, if a run has no result for the variant | `<run> has no result of <variant> in its record, so there's nothing to compare.` |
| What to do next, if all of a run's evidence for the variant changed | `The evidence of <run> changed, so it can't be checked again.` |
| What to do next, if the variant has no checks in this version | `This version has no checks for <variant>, so check both runs again with one that does.` and, for evidence that isn't here, `The evidence of <run> isn't on this machine, so check it on the machine that has it.` |
| What to do next otherwise, for each run without today's checks | `To compare them, check <run> again on this machine.` or `To compare them, check <run> again on the machine that has its evidence, with this version of the checks.` |
| An attempt has no result from the shared version | `<run>/<attempt> has no result from the checks that both runs have`. It counts as not run, with "no result" as the reason. If it failed with other checks, the line ends with `, and it failed with other checks`. For a variant that isn't compared, the line ends its first part with `the checks that its counts use` |
| A report shows another result than the counts do | `<run>/<attempt> <check>: the counts leave out its newest result, <result>, since other checks gave it`. If that result is a pass and the counts show a failure, the line adds `It cleared the failure that they show` |
| The counts leave out a failure that still stands | `The counts leave out a failure, so this comparison isn't reliable.` |
| The evidence of an attempt that counts is gone or changed | `The commands refused in only one run aren't listed, since that needs the evidence of both runs.` |
| Only the Claude Code versions differ | `Warning: the Claude Code versions differ: <version>, and <version>` |
