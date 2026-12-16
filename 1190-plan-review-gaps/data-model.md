# Data model: close the gaps #1195 left in plan review

Nothing here is stored. wfctl computes the count on every call, from files that other steps write.

## Inputs

| Input | Fields read | Written by |
| --- | --- | --- |
| `findings/plan-review/<n>.json` | `run`, `recorded_at`, `reports`, and each entry's `finding`, `status`, `disposition`, and `same_as` | `wfctl review findings --report plan-review` (#1182) |
| `plan-review.md` | each finding's ID and its `Repeats` line, and the file's digest | the reviewer |
| `scans/plan-review.md` | each `## Review <timestamp>` heading and its `Review type` and `Reviewed` lines | `/plan-review` |
| `plan.md` | each `### <ID>` under `## Reassessment` and its `- Round: <n>, after <IDs>` line, and each `- Lost round: <n>` line directly under `## Reassessment` | the agent that reassesses, or that moves a round file out |

## PlanCorrection

One fix of one finding in one round: the round number, the finding ID, and the recorded disposition. The disposition is empty when the fix shows only as a later `fixed` status.

## PlanCount

1. `finding`: the ID the agent asked about.
2. `corrections`: every `PlanCorrection` after the baseline, by round and then by ID.
3. `baseline`: the round and the finding IDs the latest reassessment names, or nothing.
4. `total`: how many corrections the rule has had, including those before the baseline.
5. `missing`: each reason the count is unknown. An empty list means the count is known.
6. `due`: true when the count is known and is 2 or more.

## Rules

1. The family is every finding reached from the named one through `Repeats` or `same_as`, in either direction.
2. A finding is corrected in a round where it's `open` and either its disposition is `applied` or `accepted`, or the next round that lists it says `fixed`. It counts once for that round.
3. A finding whose first entry in any saved round is `fixed` is corrected once, in that round.
4. With a baseline, corrections in earlier rounds don't count, and neither do the ones in its own round that it names. Rule 3 still reads every saved round, so a finding already `fixed` before the baseline adds nothing. If an earlier round is lost, rule 5 makes the count unknown, and its "at least" number can include a fix from before the baseline. That only costs an extra reassessment. A correction in that round that the line leaves out still counts.
5. The count is known only when the history that matters is complete. That history runs from a starting round to the latest round. Nothing before the starting round can make the count unknown, except a lost round (item 2) or a link that may be lost (item 6).
   1. **Starting round.** With a baseline, it's the baseline's round. Without one, it's the latest readable round that lists none of the family and comes before the first round that lists any of it. If there's no such starting round, the history starts at the first review.
   2. **Rounds.** Every round from the first to the latest has a file that can be read, and `plan.md` has no `Lost round` line. If a round is lost, the count is unknown for every finding in the plan, even with a baseline, because that round may have held a link between any two of them. wfctl doesn't rebuild it. It names the round and prints "at least n", counted from the baseline. When a round file is moved out of the folder, the agent adds `- Lost round: <n>` in the same step, since #1182's recorder can give the number to the next round. wfctl prints a `Lost round` line as written and reads no number from it, so the line counts however it's written, and only restoring the file removes it. A file can't be read if it isn't valid, if its `recorded_at` isn't a time, or if its `entries` isn't a list.
   3. **Reviews.** Every review after the starting round has its own saved round, every round after the starting round has its own section in `scans/plan-review.md`, dated after the starting round's section, and each of those headings has a time that can be read. A heading with an unreadable time is ignored only if a later section in the file is from no later than the starting round. If the starting round is the latest one, the scan file isn't read, since the command already checked that the latest round was recorded from the current report. A section dated after the latest round is ignored for the same reason.
   4. **Findings.** A saved round lists the named finding.
   5. **The `Round` line.** The line names only corrections of the named finding's own rule, made in that round. If it names a finding with no such correction, the count is unknown. An older line in the family that names a lost round adds no reason of its own. A line whose round can't be parsed makes the count unknown, since it could be the latest, and the output names it so the agent can correct it. A reassessment with no `Round` line changes nothing.
   6. **Lost links.** The count is also unknown for every finding, even with a baseline, in two cases. wfctl names the finding and prints "at least n", as it does for a lost round:
      1. A saved round lists a finding that the current report leaves out, so its `Repeats` line is gone.
      2. A link names a finding that no saved round lists. For example, PR-004 repeated PR-001 and was raised only in a review nobody recorded. PR-005 repeats PR-004, so a fix of PR-005 no longer counts toward PR-001.
6. A section whose `Reviewed` line is the same as the one before it is the same review, since the scan mode writes it from the same report.
7. Times are compared as times, to the minute, since a scan heading has no seconds and `recorded_at` does.

## Rules that always hold

The property tests check these on generated histories:

1. With a complete history, the count is the number of fixes made since the baseline, and the total is the number of fixes ever made, whichever finding in the family is named.
2. One more recorded fix adds one to its own family's count and nothing to any other.
3. A known count is never lower than the number of fixes made since the baseline, apart from the histories under "Limits".
4. A lost round makes the count unknown wherever it is. An unrecorded review, or a scan section that's missing or has an unreadable time, makes it unknown only from the starting round on. A heading with an unreadable time in the starting round's own section counts as damage after it.
5. If the latest round is readable and was recorded from the current report, copying the printed `Round` line into a reassessment gives a known count of 0. If a round or a link may be lost, the count stays unknown for that reason only, with at least 0, and the agent reuses the maintainer's recorded answer. Either way, the maintainer isn't asked the same question again.

## Limits

In these five histories the files hold no trace of what's missing, so a known count can be too low. No rule here covers them:

1. A finding is raised only in a review that nobody recorded, the next report leaves it out, and no link names it.
2. An unrecorded review raises and fixes a finding, the next report leaves it out, and a later one lists it again. The accepted record ignores a review from before the rule's first saved finding.
3. The latest round file disappears without anyone noticing, and the next review reuses its number. The agent writes a `Lost round` line only for a loss it knows about.
4. A review is never recorded, and the next saved round's section is also missing. wfctl then matches that round to the unrecorded review's section.
5. The current report still lists a finding but has lost its `Repeats` line.
