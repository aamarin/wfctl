# Checksum experiment, 2026-12-16

A checksum list kept outside the rounds folder detects every damaged, incomplete, and missing round we tried. It can't detect three kinds of loss, listed below. The other two checksum designs miss a deleted latest round and an older copy of the latest round.

The script plays 60 generated review histories forward with wfctl's own recorder, damages the files, and counts with wfctl's own counter. It checks each case right away, and again after the later reviews are recorded. The true count is the one wfctl gives for the same history with no damage. The designs are patched in by the script, so no wfctl source changed. The head was 3c420be8.

| Design | Known counts that were too low, outside the three limits |
| --- | --- |
| The code at 3c420be8 | 1,777 |
| A checksum in each round file | 934 |
| A checksum in each round file, covering the round before it | 744 |
| A checksum list in the spec folder | 0 of 10,667 |

Every design gave a known count for all 142 undamaged histories, so none of them raised a false alarm. In 2 of the 10,667 cases the list design gave a known count that was right, because cutting the list short removed only its last line break.

## What the list can't detect

1. The whole spec folder goes back to an earlier copy.
2. A plan has one saved round, and that round and the list are lost together.
3. Someone edits a round and writes a matching checksum.

## Unknown counts

The script ran `wfctl corrections --plan` for every finding in every case. With the list design, all 38,203 unknown or refused counts exited 1, and none printed a `✓`. This shows what the command does. It doesn't show that an agent obeys it.

## Rounds saved before the list

Reviews recorded by the current code and continued with the list read as unknown for every finding in all 552 checks. That includes rounds where a decision was added after the change.

Run it from a worktree with `PYTHONPATH=. uv run python checksum_experiment.py 60`. It takes about 6 minutes on 16 cores.

## The same experiment on the shipped code

At 9f4710dc, wfctl's own code gave 0 counts that were too low outside the three limits, and a known count for all 142 undamaged histories. All 37,773 unknown or refused counts exited 1, and all 552 checks of rounds saved before the list read as unknown. After 9a5d2eb7 changed how a save updates the list, a smaller run of the same script again gave no low count outside the three limits. `checksum_shipped.py` is the script, and `results-shipped.txt` is its output.
