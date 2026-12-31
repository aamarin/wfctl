# Contract: what the command prints

The commands and their arguments don't change. The exit codes keep their meanings, and a run that stops before a session gives 2.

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

## After a run or a recheck

| What happened | The line |
| --- | --- |
| Sent | `Sent <n> records to the private repository` |
| Nothing new | `The private repository is up to date` |
| Not sent | `The record stays on this machine: <reason>. The next run or recheck sends it` |
| The other copy has more | `The private repository's copy of <run> has results this machine doesn't, so it stays` |
| A field broke its rule | `<name>: \`<field>\` isn't a value the record can hold, so only its cost was recorded. The evidence is in <folder>` |

None of these changes the exit code.

## Reports

Each result has `checked again here`, `recorded <date>, checks <commit>`, or `evidence changed, recorded <date>`. A report that has only the record says that the quoted evidence isn't on this machine.
