# Contract: `wfctl review findings`

The command records the reconciling agent's disposition table for one completed review run.

```
wfctl review findings <group> --file <table.json> [--run N]
```

| Argument | Meaning |
| --- | --- |
| `<group>` | a review group name, checked against `PLAIN_NAME` as `review check` does |
| `--file` | the finding table, a JSON list as `data-model.md` defines |
| `--run` | the run number; defaults to the group's latest completed run |

## Exit codes and output

| Exit | When | Output |
| --- | --- | --- |
| 0 | the table is valid | `✓ recorded <k> findings for <group> run <NNN>` and the path of `findings.json` |
| 1 | the table, the run, or a report is refused | one `✗` line per problem, then a line saying what to do |

Every refusal writes nothing. An earlier `findings.json` stays as it was.

## Refusal lines

Each line names the finding ID, the report, or the field, so the agent can fix it without guessing. For example:

```
✗ code/001/c2/2 has no entry
✗ c1.md line 14 opens like a finding in a form wfctl can't number: **Medium — the cache key ...
✗ c3.md ends "Verdict: Request changes" with no finding wfctl can number
✗ security/002/s1/1 gives summary, which a security finding can't carry unless the trunk's wfctl.json sets file_security_findings to true
✗ code/002/c1/1: commit 3f2a9c1 isn't on this branch
✗ c1.md differs from c1.before-format.md at line 9, which wasn't a line to correct: BLOCKER — the guard ...
```

After a format refusal, the closing line says: `Ask the reviewer to rewrite only the format of the named report, then record again. Don't start a new review.`

After a coverage refusal, the closing line says: `Every finding wfctl numbered needs one entry. Run with the same --file after fixing it.`

## Stability

`findings 1` is the format #696 reads. A new field in `findings.json` needs a format bump agreed on #1159. The command's flags may gain options, and existing ones keep their meaning.
