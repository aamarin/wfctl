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

A comparison takes the results that a report of each run shows, and works out none of its own. It saves nothing. First, it checks that the setups match and that every attempt in both runs qualifies. Then it counts the results.

The exit codes are:

1. 0: the comparison is valid, and no failure stands in either run.
2. 1: the comparison is valid, and a failure stands.
3. 2: wfctl can't establish that the comparison is valid. It prints the reasons to the error output, and no counts.

A failure that today's checks found decides an attempt even if another check is open. The open check then counts as `not run`, with its reason. However, a known failure doesn't decide an attempt that also waits for the maintainer, so that pair stops the comparison. A report also gives 2 when an attempt has a check this version doesn't know beside a known failure.

| What stops it | The line |
| --- | --- |
| The setups differ | `These runs can't be compared, since these differ:` and each difference |
| An attempt doesn't qualify | `These runs can't be compared, since every attempt needs a result that today's checks gave from its complete evidence:`, then `<run>/<variant>/<attempt>: <reason>` for each one, and what to do |
| The reason, for missing or changed evidence | `its evidence isn't on this machine`, `its evidence changed since the run`, or `its run has no record, so nothing shows whether its evidence changed` |
| The reason, for an attempt that isn't complete | What a report gives after `not run:`, such as `it started and never ended`, `invalid setup`, or `this version doesn't know <n> of its checks` |
| The reason, for a value the record refused | `a value in its evidence broke one of the record's rules` |
| The reason, for a model nobody can confirm | `its sessions never named the model they used` |
| The reason, for the checks | `this version has no checks for its variant`, `it failed a check that no longer exists: <checks>`, `only an earlier check found a failure: <checks>`, or `the runner's own check broke: <checks>` |
| The reason, for an undecided attempt | `it's undecided: <check> (<why it's open>)` |
| A variant this version doesn't know | `<run>: this version doesn't know every variant in it` |

Scenarios 2, 5, 8, 10, 11, and 12 need the maintainer's judgment, and the runner can't record it. Run them separately from scenarios you want to compare, since one undecided attempt stops the comparison of its whole run. The maintainer accepted this limit on 2027-01-01, and it stays until somebody needs the capability.

| In a valid comparison | The line |
| --- | --- |
| A check has a limit, such as what it can't see | The limit, once, under the check's counts |
| An earlier failure was cleared, and the check doesn't fail now | `<n> failed in an earlier step`, after the counts. Only a report lists the earlier failures of a check that fails now or was removed |
| A command was refused in only one run | `Refused only in <run>:` and the commands |
| Only the Claude Code versions differ | `Warning: the Claude Code versions differ: <version>, and <version>`. If neither run recorded its version, there's no warning |

## An edited record

If a result in the record, or the version of the checks that gave it, isn't what the saved step has, and the evidence or the saved quote is here, a report, a recheck, and a comparison use the saved one. Under the check, a report and a recheck print `the record gives another result for step <n>, so it was edited, and that result doesn't count`.
