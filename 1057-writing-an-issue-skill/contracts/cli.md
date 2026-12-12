# Contract: commands

Four command surfaces change. Each section gives the usage, the output, and the exit status, and the tests in `test-plan.md` assert these exactly.

## `wfctl issue search`

```
wfctl issue search "<words>" [--limit N]
```

`N` defaults to 10 and must be a whole number of 1 or more.

Output on stdout, one match per line as the backend printed it, then one last line:

| Outcome | Last line | Exit |
| --- | --- | --- |
| matches | `search: matches (<n>) for "<words>"` | 0 |
| none | `search: none for "<words>"` | 0 |
| incomplete | `search: incomplete (<n> shown) for "<words>"` | 0 |
| no-tracker | `search: no-tracker — this repository has no tracker configured` | 1 |
| unsupported | `search: unsupported — tracker '<name>' has no search verb; run wfctl install-skills --tracker <name>` | 1 |
| bad-config | `search: bad-config — <detail>; run wfctl tracker-check <name>` | 1 |
| failed | `search: failed — <first line of the backend's stderr>` | 1 |
| timeout | `search: timeout — the backend gave no answer in 15 seconds` | 1 |

Usage errors print `✗ 'search' needs the words to search for` or `✗ --limit must be a whole number of 1 or more`, run nothing, and exit 2.

A search writes nothing to the event log and records no outward action.

## `wfctl issue create|comment|edit --security`

```
wfctl issue create --title T --body TEXT [--security]
wfctl issue comment ID --body TEXT [--security]
wfctl issue edit ID [--title T] [--body TEXT] [--security]
```

These are the three verbs that publish text the skill wrote, so a security finding can reach the tracker through any of them: a new issue, a comment on the issue a search found, or a `## Changes since filing` entry in that issue's body. The gate covers all three because the skill's duplicate branch comments where its new-issue branch creates.

Without `--security`, each verb behaves as it does today.

With `--security`, wfctl reads `file_security_findings` from the trunk before any tracker call, and the refusal names the verb (`not filed`, `not commented`, or `not edited`):

| Trunk | Output | Exit | Backend runs |
| --- | --- | --- | --- |
| `true` | the backend's output, as today | the backend's | yes |
| `false` or missing | `✗ not filed: file_security_findings isn't true on <ref>` | 1 | no |
| any other value | `✗ not filed: file_security_findings on <ref> must be true or false` | 1 | no |
| `wfctl.json` unreadable | `✗ not filed: can't read wfctl.json on <ref> (<reason>)` | 1 | no |
| no default branch on `origin` | `✗ not filed: no default branch on origin to read the setting from; run git remote set-head origin --auto` | 1 | no |
| git fails or times out | `✗ not filed: <reason>` | 1 | no |

Every refusal line is followed by `  Security findings are filed only where the trunk's wfctl.json sets "file_security_findings": true.`

The table shows `create`'s wording, and `comment` and `edit` print the same lines with their own verb. On `edit`, one `--security` check covers both fields, and a refusal writes neither.

`--security` on any other verb is a usage error and exits 2. `close --comment` publishes text too, but the skill never closes an issue, so it stays out of the gate until a caller needs it.

## `wfctl install-skills --security-findings`

```
wfctl install-skills [--security-findings on|off] ...
```

| Situation | Effect |
| --- | --- |
| `--security-findings on` or `off` | writes `true` or `false` into `wfctl.json` |
| no flag, terminal, no `--yes`, key absent | asks `File security findings in this repository's tracker? Only say yes if the tracker is private. [y/N]` and writes the answer |
| no flag, otherwise | writes nothing, asks nothing |
| `wfctl.json` doesn't parse, or the key holds a non-boolean | writes nothing, prints `⚠ left wfctl.json alone: <reason>`, and the install carries on |

After a write it prints `✓ wfctl.json: file_security_findings is <value>. It takes effect once this change merges into the trunk.`

A value other than `on` or `off` is a usage error and exits before anything is installed.

## `wfctl check config`

A `file_security_findings` that isn't `true` or `false` adds the problem `file_security_findings must be true or false` under the `✗ wfctl.json:` heading, and the command exits 1. A missing key adds nothing.

## `wfctl tracker-check`

A `search` template may use `{query}`, `{limit}`, and `{me}`. A template that uses anything else, or leaves out `{query}`, is reported with the same wording as the other verbs.
