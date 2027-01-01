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

A comparison takes the results that a report of each run shows, and works out none of its own. It decides only whether they can be compared, and adds them up. It saves nothing.

Each variant is compared by itself, when one version of the checks gave every result that counts in both runs. If a run's variants have different labels, each scenario shows its own label for each run. If a variant can't be compared, the other variants still are, and each run's own results for it have a line for each version of the checks.

The exit codes are:

1. 0: the counts can be relied on, and no failure stands in either run.
2. 1: the counts can be relied on, and a failure stands.
3. 2: the counts can't be relied on. A variant couldn't be compared, no check of a variant has a result in both runs, a check broke, an attempt's files can't be read, or this version doesn't know a variant or a check.

A check has a result when it passed, failed, or gave a known failure in an attempt that counts. A check whose condition never came up, or that waits for the maintainer, has none. A removed check is never counted, and its failure still gives the exit code 1. Beside a check with a result in both runs, an open one doesn't change the exit code, and neither does a known failure or a cleared one.

A report also gives 2 when an attempt has a check this version doesn't know beside a known failure.

| What happened | The line |
| --- | --- |
| The setups differ | `These runs can't be compared, since these differ:` and each difference |
| No variant can be compared | `Nothing was compared, since that takes results from one version of the checks in both runs. Each run's own results:` and those results |
| Some variants can't be compared | `<variants> was not compared, since that takes results from one version of the checks in both runs. Each run's own results:` and those results. Each step below then starts with `<variant>: ` if there's more than one |
| What to do next, if a run has no result for the variant | `<run> has no result of <variant> that counts, so there's nothing to compare.` An invalid attempt's results don't count |
| What to do next, if an attempt's evidence changed and other checks gave its result | `The evidence of <run> changed, so it can't be checked again.` and `Compare them from a checkout of wfctl at <commit>, since its checks gave the recorded results.` For a run whose evidence is elsewhere, `To compare them, check <run> again on the machine that has its evidence, from a checkout of wfctl at <commit>.` comes between them |
| What to do next, if changed attempts have results from different checks | `The results left came from different versions of the checks, so nothing can make these runs comparable.` |
| What to do next, if the variant has no checks in this version | `This version has no checks for <variant>, so compare them with one that does.` If the recorded results came from different checks, `To compare them, check <run> again on the machine that has its evidence, with the same version.` follows for each run |
| What to do next, for each run whose evidence isn't here | `To compare them, check <run> again on the machine that has its evidence, with this version of the checks.` |
| One version of the checks gave every recorded result | `You can also compare them from a checkout of wfctl at <commit>, since its checks gave the recorded results.`, without `also` if the variant has no checks here |
| An attempt has more to say than one result of each check: an earlier failure, whether or not it was cleared, a reason it stopped or doesn't count, or a check this version doesn't know | `The counts can't show all of these attempts. A report says:` and what a report says of the attempt, in the same words and without the recommendations |
| No check has a result in one of the runs | `<run> has no attempt at <variant> that shows a result, so its counts compare nothing` |
| Each run has a result, and no check has one in both | `No check of <variant> has a result in both runs, so its counts compare nothing` |
| A check has a limit, such as what it can't see | The limit, once, under the check's counts |
| A check waits for the maintainer | `Some of these wait for the maintainer. To see what to read, run:` and a `recheck` command, or a `report` command if the evidence isn't here |
| A check broke | `Checker failures. These are the runner's own, and not the agent's:` and each one |
| The evidence of an attempt that counts is gone or changed | `The commands refused in only one run aren't listed, since that needs the evidence of both runs.` |
| Only the Claude Code versions differ | `Warning: the Claude Code versions differ: <version>, and <version>` |

## An edited record

If a result in the record isn't the one the check gave, and the evidence or the saved quote is here, a report, a recheck, and a comparison use what the check gave. Under the check, they print `the record gives another result for step <n>, so it was edited, and that result doesn't count`.
