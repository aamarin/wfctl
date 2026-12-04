# CLI contract

## `wfctl review agent-sign-off --head <sha>`

Signs off on the branch's tip as auto-approve. `--head` is required.

The command runs in this order. Every refusal prints one `✗` line, a line saying what happens next, and exits 1 with nothing written. "Stop" below means the next line `The run stops here. Ask the user to sign off with wfctl review sign-off --head <tip>.`

| # | Step | On failure |
| --- | --- | --- |
| 0 | `_refuse_unprotected("wfctl review agent-sign-off")` | its own lines, as `arch agent-accept` prints |
| 1 | auto-approve is on | stop |
| 2 | the newest mode event is a grant | stop, also naming `wfctl auto-approve on` |
| 3 | `--head` is the tip | `Run it again with --head <tip>.` |
| R | repair: `reviews/agent-sign-off.json` names this tip and the current person's sign-off, and the tip's note lacks the line | write the note and send, then exit 0, skipping 4 to 11 |
| 4 | the trunk's `review.rounds` is 1 or more | `review.rounds is 0, so every change needs the user's sign-off.` then stop |
| 5 | something is owed at the tip, counted without the agent's tip | `nothing unreviewed; no sign-off needed`, exit 0 |
| 6 | no agent sign-off since the latest person's sign-off | stop |
| 7 | no first group owes its review | `Run wfctl review start <first>, then ask again.` |
| 8 | each owing group has started the cap's rounds since the latest person's sign-off | `Run wfctl review start <group> for its next round, then ask again.` |
| 9 | each owing group's latest run completed | stop |
| 10 | no blocker in the latest completed run since the latest person's sign-off of any required group | `<group> run NNN: <id> reports a blocker.` then stop |
| 11 | the notes recount over the local notes, with the tip as candidate, would count it | `The review notes show <group> reviewed on N of <cap> commits since <short>, so the review check on GitHub wouldn't count this sign-off.` then stop |

On success it writes `reviews/agent-sign-off.json`, appends the `review-agent-sign-off` event, prints:

```
✓ signed off through <short> as auto-approve
  Name this sign-off and <short> in the PR body, with the issues filed for unfixed findings.
```

then writes the note line and sends the notes, with the same failure lines `review sign-off` prints, naming this command to run again. Running it again takes the repair row.

## `wfctl review sign-off`

Computes what it covers without the agent's tip, so a person can sign off on the agent's commit and get `signed off by a person` there.

## `wfctl review start` at the cap

With auto-approve on and a grant behind it, the second line of the cap refusal is:

```
  Auto-approve is on: file the unfixed findings, then run wfctl review agent-sign-off --head <tip>.
```

Otherwise it's unchanged.

## `wfctl check reviews`

Unchanged exit codes. When a counted agent sign-off covers commits, the pass line is followed by:

```
  Commits through <short> are covered by auto-approve's sign-off, not a person's.
```

## `wfctl check-body`

A new finding when the branch has an agent sign-off on it and the body doesn't carry its short sha:

```
agent sign-off: the body doesn't name auto-approve's sign-off at <short>. Add a line naming it and the issues filed.
```
