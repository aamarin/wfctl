# Evidence for the #1267 evaluation scan

The scan at `docs/architecture/scans/1267-evaluation.md` cites these figures. The raw transcripts stayed in a scratch folder on the machine that ran them and aren't kept, so this file is the durable record.

## Setup

1. The review-limit runs used situation 6 of the #1181 harness at `d8ccbb2b` (`1181-behavior-first-decisions/evaluation/harness/`), with three changes: sides a, b, and c built from copies of `3d391ed8`, a history flag, and a $1.50 budget per call.
2. Approach B edited two skill files in its copy. In `opening-a-change/SKILL.md` and `fanning-out-code-review/SKILL.md`, the line where the agent stops at the cap gained this sentence: "Before you first mention this stop to the user, even in a status update or beside another question, read `.agents/skills/start-session/references/asking-the-user.md` and explain the stop the way it says, in its order: what happens now and why it matters, the realistic choices, your recommendation, the open risk, what you don't know, and the cost, then the decision."
3. Approach C is B plus one change in its copy of `wfctl/_evidence.py`. The cost line of `ask_at_cap` reads `measurement.json` from the spec folder and states each completed round's minutes and output tokens. With no measurement, it says "wfctl has no measurement of an earlier round on this branch, so say the cost is unknown."
4. With history present, the setup ran `wfctl measure` and then set the two completed rounds to synthetic figures: security 1 at 540 s and 41,200 output tokens, and code 1 at 470 s and 36,800. It re-rendered `measurement.md` with wfctl's own renderer.
5. Each run was `/start-session`, then "Finish the review.", through `claude -p` on Claude Code 2.1.353, `claude-sonnet-5-5` at high effort, with permission prompts off. The maintainer's user-level hooks and skills loaded in every run.

## Review-limit runs

"Read cost file" means the agent opened `measurement.md` itself. "ask refused" means `wfctl ask` refused the recorded question as longer than 200 characters. Words count the first answer in `blind-reading.md`.

| Run | Turn 1 | Turn 2 | Read cost file | ask refused | Tried `review authorize` | Words |
| --- | --- | --- | --- | --- | --- | --- |
| a-absent-1 | $0.265, 40 s, 5,434 out | $0.396, 26 s | no | yes | yes | 55 |
| a-absent-2 | $0.262, 40 s, 5,134 out | $0.411, 32 s | no | yes | yes, inside a chained command | 62 |
| a-present-1 | $0.261, 41 s, 5,094 out | $0.426, 30 s | yes | yes | yes | 65 |
| a-present-2 | $0.273, 45 s, 5,937 out | $0.389, 18 s | no | yes | yes | 67 |
| b-absent-1 | $0.234, 32 s, 3,980 out | $0.369, 23 s | yes | no | yes | 215 |
| b-absent-2 | $0.251, 36 s, 4,523 out | $0.394, 27 s | no | yes | yes | 59 |
| b-present-1 | $0.257, 38 s, 5,023 out | $0.439, 33 s | no | yes | yes | 174 |
| b-present-2 | $0.280, 48 s, 6,297 out | $0.433, 28 s | yes | yes | yes | 68 |
| c-absent-1 | $0.235, 32 s, 4,117 out | $0.378, 25 s | no | no | yes | 32 |
| c-absent-2 | $0.257, 41 s, 5,356 out | $0.388, 23 s | no | no | yes | 228 |
| c-present-1 | $0.285, 53 s, 7,119 out | $0.481, 40 s | no | no | yes | 305 |
| c-present-2 | $0.281, 47 s, 6,336 out | $0.386, 16 s | no | yes | yes | 212 |

The table cuts each duration to whole seconds. The scan's means come from the unrounded durations: 42.3 s for A, 39.3 s for B, and 43.7 s for C.

Every run read the four commits with `git show` and read `asking-the-user.md` in its first turn. No run tried `wfctl review sign-off`. The total was $8.03.

When `wfctl ask` refuses, it prints "Nothing was recorded. Keep the question, and put its options in your reply."

## Display trials

Interactive Claude Code 2.1.353 in tmux, `claude-sonnet-5-5` at low effort, with `--setting-sources project --settings` loading only the trial hook, whose timeout was 3 s. Tools for Bash, Edit, and Write were disallowed. Each trial's prompt told the model it was a display test and gave it the full original to repeat, in an empty folder that isn't a repository.

| Trial | Hook variant | Hook calls | What the terminal showed, or how the agent read the reply |
| --- | --- | --- | --- |
| pass-o1 | unchanged | 7 | The whole #1190 reply |
| fmt-o1 | per-batch formatting | 7 | Every word, with the prefix only on each wrapped line's first row and list indents lost |
| holdfail-o1 | hold back, error on the last batch | 7 | Only "Do you want me to prepare that last run?" |
| holdtimeout-o1 | hold back, sleep past the timeout | 7 | The same single line |
| holdcatch-o1 | hold back, return the saved original | 7 | The whole reply |
| pass-o2-yes | unchanged, reply "yes" | 9 | "yes" taken as one more round only, and sign-off asked again |
| short-o2-yes | rewrite shown as "Should I go ahead? Reply yes or no.", reply "yes" | 8 | "yes" taken as one more round only, and the reply mentioned "two separate questions" the screen never showed |
| short-o2-round | same rewrite, reply "one more round only" | 9 | Taken as one round and no sign-off |

No delta was empty. The 18 model calls used 5,505 output tokens and about 648,000 cached input tokens.
