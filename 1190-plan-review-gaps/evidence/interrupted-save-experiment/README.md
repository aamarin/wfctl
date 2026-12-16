# Interrupted save experiment, 2026-12-16

A save that's stopped at any step no longer leaves a round that wfctl hasn't listed, and no count came out too low. At 9a5d2eb7, the same test found 55 unregistered rounds and 192 counts that were too low.

The test stops wfctl's own save at each step it takes: creating a folder, creating the temporary file, writing it, setting its permissions, and renaming it, for every file the save writes. It covers six kinds of save, 89 steps in all at 352f2f80. Each step is stopped three ways: the process is killed before it, killed after it (or halfway through a write), and the step fails with "No space left on device". That makes 267 stops.

After each stop, the test does nothing, runs the same save again, saves with no decisions, or records the next review. Then it deletes, cuts short, edits, or puts back an older copy of each round, records the report again with every decision left out, and records another review. It compares each count with the fixes made, and runs `wfctl corrections --plan`.

| | 9a5d2eb7 | 352f2f80 |
| --- | --- | --- |
| Unregistered rounds | 55 | 0 |
| Known counts that were too low | 192 | 0 |
| Counts that were unknown | 10,538 | 15,167 |
| Commands with the wrong exit code or message | 0 | 0 |

75 of the 267 stops came before the save wrote anything, so the files were unchanged and the test went no further with them.

## A save that wfctl refuses

`test_x_refused.py` damages each round of a plan with 1 to 3 rounds, with and without rounds from before the list. It tries a save, moves the damaged file out, saves again, and counts. At 8ce31c27, 6 counts were too low. At 352f2f80, none were. When the file is moved out before any save is tried, 8 counts are still too low, all for a plan whose only round is from before the list. The record names that limit.

## Damaged rounds

The damage experiment in `../checksum-experiment` ran again at 352f2f80 with 60 histories. Every damaged, missing, and incomplete round gave an unknown or correct count, outside the limits the record lists. All 142 undamaged histories gave a known count, all 37,773 unknown or refused counts exited 1, and all 552 checks of rounds saved before the list read as unknown.

## What this doesn't show

1. A stop before the save writes anything leaves the files unchanged, so the count leaves out the fix until the agent records it again.
2. The test kills the process. It doesn't cut the power, so it doesn't show that the disk keeps the writes in order.
3. An unknown count makes the command exit 1. wfctl doesn't stop an agent that ignores it.

The two tests are beside this file, `results.txt` and `results-damage.txt` hold their output, and `design.diff` is the version the maintainer's three checks first ran against. Put the tests in `tests/` to run them.
