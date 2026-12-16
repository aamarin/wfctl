# Contract: the authorize commands

## `wfctl review authorize delivery <number> --reason <text>`

Opens the next delivery.

```text
✓ opened delivery 2 of #1079; each group has 4 rounds
  delivery 1 used: security 8, code 8
  No commit is marked as reviewed.
```

## `wfctl review authorize rounds <count> --delivery <number> --reason <text>`

Adds rounds to the open delivery.

```text
✓ added 2 rounds to delivery 2 of #1079
  security 4 of 6, code 4 of 6
  No commit is marked as reviewed.
```

## Approval

Under Claude Code, its prompt is the approval. At a terminal, the command asks the
person to type the delivery number, and anything else writes nothing. Anywhere else,
it refuses. Both forms call the same check as `wfctl review sign-off`.

## Refusals

Each one exits 1 and writes nothing.

| Condition | Message |
|---|---|
| No prompt and no terminal | `✗ wfctl review authorize needs a person at an interactive terminal` |
| Branch names no issue | `✗ 'main' names no issue, so it has no delivery` |
| `WFCTL_STATE_DIR` is set | `✗ WFCTL_STATE_DIR is set, so issues may share this state folder (#1212)` |
| Cap is 0 | `✗ review.rounds is 0, so no review runs. Change it on the trunk first` |
| Not the next delivery | `✗ delivery 1 of #1079 is open, so the next one is 2` |
| Not the open delivery | `✗ delivery 2 of #1079 is open, so rounds can't go to delivery 1` |
| Invalid count | `✗ the number of rounds is a whole number of 1 or more` |
| No reason, or a placeholder | `✗ --reason has to say why` |
| Record missing or unreadable | The `review start` message below |

The command checks these before it asks, and again once it holds the issue's lock.

The review note is written before the rounds are saved, so a note that can't be
written authorizes nothing. One that can't be sent still applies here:

| Failure | Message |
|---|---|
| The note can't be written | `✗ couldn't write the review note: <cause>. Nothing was authorized`, then `  Run the command again once that's fixed`, and exit 1 |
| The note can't be sent | The warning a sign-off prints today, which names `wfctl store reviews` |

## `wfctl review start`

The first line of a run names the delivery:

```text
security run 001 · delivery 2 · round 1 of 4 · 3 commits since a1b2c3d · head d4e5f6a
```

At the cap, with auto-approve off:

```text
✗ security has used 4 of 4 rounds in delivery 1 of #1079, and 0 of them ran on this branch
  Ask the user which they want, then run it once they say to:
  More review of this work: wfctl review authorize rounds <count> --delivery 1 --reason "<why>"
  A new delivery: wfctl review authorize delivery 2 --reason "<why>"
  Accept the commits unreviewed: wfctl review sign-off --head d4e5f6a
```

When some of the rounds ran under an earlier name, the first line is followed by:

```text
  4 of them ran while this branch was named 626-review-round-cap
```

`wfctl review agent-sign-off` refuses on such a branch until a person signs off:

```text
✗ this branch ran reviews as 626-review-round-cap, so a person has to sign off
```

Under auto-approve, the line that names the agent's sign-off stays as it is, except on a
branch with such runs, where the refusal asks for the user instead. A group
marked to run first offers only its own sign-off, as it does today.

With a lost record:

```text
✗ can't count the rounds of #1079: <path>/deliveries.json is missing, and 3 rounds name a delivery
  Ask the user to restore it from the review-authorize events in this issue's event logs
```

An unreadable record gives its own cause and the same second line. When the tally is below
the delivery's start, the second line asks the user to restore the group's tally folder.
