# Contracts

## `wfctl review findings --report plan-review|testing-review`

1. On a save, the output is unchanged, and the branch's event log gains one `review-round` event (data-model.md).
2. If the event can't be written, the command still prints its `✓ recorded …` lines, then `⚠ round NNN is saved, but wfctl couldn't log it to this branch, so its ownership will read as unknown`, and exits 0.
3. A refused save writes no event.

## `measurement.md`

1. Some confirmed and some unknown: "Unknown ownership: 3 review passes and 2 rounds in the shared spec folder have no evidence tying them to this branch, and the confirmed figures leave them out. Counting them, reviews would be 5 instead of 2, and findings 41 instead of 30. Their token use is unknown."
2. None confirmed: "Unknown ownership: none of the 5 review passes and 4 rounds in the shared spec folder can be tied to this branch, so the records can't establish its review total. It is between 0 and 5 reviews, and findings are between 30 and 41. Their token use is unknown." The findings range is left out when the unknown reviews don't widen it, and one unknown pass with no round reads "That pass's token use".
   Only rounds unknown, with every review confirmed: "Unknown ownership: 2 rounds in the shared spec folder have no evidence tying them to this branch, and the confirmed figures leave them out. Counting them, findings would be 5 instead of 0." The last sentence is left out when the unknown rounds hold no findings.
3. Review table names: "plan 3 (unknown ownership)", and "plan 2 (results unknown)" for a confirmed plan pass with unknown results. The "Review rounds" table reads the `rounds` list, so it lists every round in a shared folder and marks each unknown one "(unknown ownership)", such as "plan-review 2 (unknown ownership)".
   With unknown passes and no unknown round, "and 0 rounds" is left out, and so is the findings clause when counting the unknown passes leaves the findings total the same.
4. Compact line: "reviews 2 confirmed, 3 unknown (plan 5)". With only rounds unknown: "reviews 5, 2 rounds of unknown ownership (plan 5)". With nothing unknown it's unchanged.
5. The "Left out" line stays. The `UNCERTAIN` line prints only when `uncertain` is true.
6. No line calls a finding a defect, a bug, or a released or production failure.

## Cost estimate at the round cap

1. "Cost of another round, from each group's last measured round: code: 900 output tokens, 4 min." reads only `kind` `run` entries with confirmed review ownership and measured tokens. A group whose last run has unavailable tokens takes the run before it.
2. "Cost of another round: unknown." for a group with no such entry. For schema 1 or a missing mark, the line goes on: "Cost of another round: unknown. measurement.json has no ownership marks, so wfctl can't tell which of its reviews are this branch's. The next `wfctl measure` rebuilds it."
