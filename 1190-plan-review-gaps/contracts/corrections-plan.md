# Contract: `wfctl corrections --plan <finding>`

Counts how many times a plan review finding's rule has already been corrected. It writes nothing.

## Output

A known count exits 0:

```
✓ PR-003: 1 earlier correction of this rule
  round 001  PR-001  applied
```

At 2 or more, it still exits 0 and adds the instruction:

```
⚠ PR-003: 2 earlier corrections of this rule
  round 001  PR-001  applied
  round 002  PR-002  applied
  reassess before the next fix: references/reassessment.md in resolving-engineering-findings
```

At 2 or more, the last line gives the baseline to copy into the reassessment, naming the latest saved round and the corrections already made in it:

```
  the reassessment carries: - Round: 002, after PR-002
```

After a reassessment, the count covers only the corrections made since, and the first line keeps the total:

```
✓ PR-004: 1 earlier correction of this rule since the round 002 reassessment, 3 in all
  round 002  PR-003  applied
```

A correction that shows only as a later `fixed` status prints `fixed` in place of the disposition. If history from before the reassessment is missing, the total reads `at least <n> in all`.

An unknown count exits 1, with one line for each reason. It prints the `Round` line too, for the reassessment the agent writes once the maintainer answers:

```
✗ PR-003: the count is unknown, at least 1. Don't read it as zero.
  round 001  PR-001  applied
  the review at 2026-12-15T04:19Z has no saved round
  recover the round, or ask the maintainer before another fix
  once they answer, the reassessment carries: - Round: 002
```

If a round file is lost, every count in the plan is unknown, even after a reassessment, since that round may have held a link between any two findings. The number counts from the baseline, and the `Round` line names only corrections of the named finding's own rule:

```
✗ PR-001: the count is unknown, at least 0 since the round 003 reassessment. Don't read it as zero.
  round 002 is lost: its file is missing
  reuse the maintainer's answer if it covers this, or ask before another fix
  once they answer, the reassessment carries: - Round: 003
```

The other reasons of this kind read:

| Reason | Line |
| --- | --- |
| The file can't be read | `round 002 is lost: its file can't be read` |
| `plan.md` has a `Lost round` line, which is printed as written | ``a round is lost: plan.md says `- Lost round: 002` `` |
| The report leaves out a finding a saved round lists | `the report leaves out PR-004, so a link may be lost` |
| The latest round contradicts its report | `round 002 is damaged: it leaves out PR-002, which its report lists`, or `round 002 is damaged: it says PR-002 is open, and its report says fixed` |
| Another file names an entry the round doesn't have | `round 002 is damaged: it leaves out PR-002, which round 003 links to`. The end can also read `which rounds 001 and 003 list` or `which its section in scans/plan-review.md names` |
| A link names a finding no saved round lists | `no saved round lists PR-004, which PR-005 repeats, so a link may be lost` |

If the current report has no saved round, it exits 1 and gives no count:

```
✗ PR-003: the current plan-review.md has no saved round
  record it first, with every decision already made on it: wfctl review findings --report plan-review --file <table>
```

## Exit codes

| Exit | Meaning |
| --- | --- |
| 0 | The count is known |
| 1 | The count is unknown, or the current report isn't recorded |
| 2 | A usage error: both a rule and `--plan`, neither, `--plan` with `--name` or `--counted`, or an ID that isn't `PR-<number>` |

`wfctl corrections <rule>` keeps its arguments, output, and exit codes.
