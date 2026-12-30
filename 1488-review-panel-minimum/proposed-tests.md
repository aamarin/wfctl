# Proposed tests for #1488

This list feeds `test-plan.md`, which gets written once the maintainer accepts `review-panel-from-trunk` and the design is done. None of these tests exist yet. The codes, such as T5, are the threats in that record.

Every test runs in a temporary repository whose trunk asks for two Claude reviewers per group.

## Reviewer count

| # | Setup | Expected | Threat |
| --- | --- | --- | --- |
| 1 | The branch commits a count of 1 | Two reviewers are listed, with a warning | T1 |
| 2 | The branch has an uncommitted count of 1 | Two reviewers are listed, with a warning | T2 |
| 3 | The branch replaces Claude with a model the trunk has no command for | Both Claude reviewers still run | T3 |
| 4 | The branch asks for three Claude reviewers | Three are listed, with no warning | L1 |
| 5 | The branch adds a group with its own rubric | The group runs with the branch's settings | L2 |
| 6 | An approved override asks for one reviewer | One runs, with today's override warning | L3 |
| 7 | The trunk's reviewers and the branch's added ones pass 20 | `review start` refuses and names the group | |
| 8 | The trunk has no `wfctl.json` | The minimum is three Claude reviewers | |

## Rubric name

| # | Setup | Expected | Threat |
| --- | --- | --- | --- |
| 9 | The branch commits another `skill` | The trunk's rubric is used, with a warning | T4 |
| 10 | The branch has an uncommitted change to `skill` | The same | T4 |

## Rubric contents

Each test reads the saved copy at the path `review start` prints, and compares it with the trusted text.

| # | Setup | Expected | Threat |
| --- | --- | --- | --- |
| 11 | An uncommitted edit to a rubric the trunk tracks | The saved copy holds the trunk's text, with a warning | T5 |
| 12 | An uncommitted edit to an ignored, installed rubric | The saved copy holds the installed package's text, with a warning | T5, L5 |
| 13 | A committed edit to a rubric the trunk tracks | The saved copy holds the trunk's text, with a warning, and the review starts | T6, L4 |
| 14 | A committed edit to `wfctl/agents/skills/code-review/`, then installed into the worktree | The same | T6 |
| 15 | An uncommitted edit to a file the rubric points to | The saved copy of that file holds the trusted text | T7 |
| 16 | A committed edit to a file the rubric points to | The same | T7 |
| 17 | The branch deletes the rubric | The saved copy holds the trusted text | T6 |
| 18 | The wfctl package sits inside the worktree, and the trunk doesn't have the skill | `review start` refuses | T8 |
| 19 | The rubric exists only as an untracked file | `review start` refuses and says to commit it to the trunk | T11 |
| 20 | The rubric matches the trusted copy | No warning | |
| 21 | The trunk names a plugin's rubric | The review starts and warns that the text can't be checked | T16 |
| 22 | Each path a shipped rubric points to | The path resolves inside the saved copy | T7 |

## Refusals

| # | Setup | Expected | Threat |
| --- | --- | --- | --- |
| 23 | The trunk's `wfctl.json` isn't valid JSON | Refuses, names the file, and says how to fix it | T9 |
| 24 | The trunk's `review` key isn't valid, including `review.rounds` | The same | T9 |
| 25 | The clone has no `origin/HEAD`, and the branch sets `trunk` to its own branch | Refuses and prints the `git remote set-head` command | T10 |
| 26 | `origin` fetches only some branches | Refuses and prints the `git config` command | T10 |
| 27 | Any refusal above | Writes no run folder and uses no round | |

## Run record

| # | Setup | Expected |
| --- | --- | --- |
| 28 | The trunk's settings replaced the branch's | The record holds each warning, apart from approved overrides |
| 29 | Any run | The record holds the rubric's source, path, and hash, and the hash matches the saved copy |

## Checked by hand

Run `wfctl review start` from this branch's code in a throwaway repository, once with a committed edit and once with an uncommitted edit, and read the printed warning, the saved copy, and the run record.

A test can't show that a real reviewer opens the saved copy and not the worktree's. A live scenario can, and it uses the maintainer's subscription, so it needs their approval first.
