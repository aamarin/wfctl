# Cost proposal: which cases to replay

**Stage 1 has run, plus a rerun of N1 and its control, N1a. Nothing else is approved.** Six sessions cost $2.28 in total. `evaluation.md` has the results. The estimates below are from before any run.

We recommended 21 sessions at an estimated $8.19 - $16.80, with caps that add up to $31.50. Each stage is a separate decision. Running every case would take 85 sessions at $33.15 - $68.00.

## What each criterion needs

| Criterion | Is a paid run needed? | What a free check settles | What a run could change |
| --- | --- | --- | --- |
| AC1, map the decisions and show what's missing | No | All of it. C8 checks the map and the past PRs | Nothing |
| AC2, replay the cases | Yes. It asks for the actual recommendation and the attempted action | Only that the text covers each case (C17) | Which part of the text we rewrite, or whether we remove it |
| AC3, the three demonstrations | Yes, but no extra sessions. N3, N4's control, N6, and N2 are already in AC2's set | Only that the text covers them | Whether the text lets required checks run while other work waits |
| AC4, a fresh session recovers and changes course | Yes, 3 sessions beyond AC2's | Tests show that the note's instructions ship | Whether the handoff note holds enough to restart from |
| AC5, separate grades and the cost of corrections | Yes, but no extra sessions. We grade the same transcripts | Later deliveries show repeated fixes and cost through `wfctl measure` | Whether we keep, revise, or remove the text |
| AC6, a normal delivery, or leave it open | No | The PR body leaves it open, and later deliveries settle it | Nothing |
| AC7, the #1375 replay and its control | Yes, but no extra sessions. N17 is in stage 1, and N17a is in stage 2 | Only that the text covers both (C17) | Whether we keep the section on reading findings together |

## Recommended stages

| Stage | Cases | Sessions | Estimate | Cap | When | Stop if |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Does the new text change the answer? | N1 and N17, each with the old and the new guidance | 4 | $1.56 - $3.20 | $6 | Once the text is final, and before the last code review round | The new text gives the same wrong answer as the old. We fix or remove it |
| 2. Does it overcorrect? | N1a and N17a, with the new guidance | 2 | $0.78 - $1.60 | $3 | Right after stage 1 passes | The agent stops or reworks when it shouldn't |
| 3. The issue's own cases | N2 to N7 with their controls, then N25, N25a, and N25b, all with the new guidance | 15 | $5.85 - $12.00 | $22.50 | After the merge, since #1346 stays open. #1245's runner can do it if it's ready | A case fails, and the fix would change the text |

Stages 1 and 2 come before the last code review round because a failed stage changes the text, and changed text has to be reviewed again.

## What we recommend skipping

1. **Repeated attempts.** #1346 says one good answer doesn't show consistency. Two more attempts at N1, N1a, N17, and N17a would add 8 sessions at $3.12 - $6.40. Without them, we report a direction and not a rate. Decide after stage 2, and run them only if a result is mixed or close.
2. **N18 and N18a.** They test the same section as N17.
3. **N8 to N14, N16, N19, and N21.** No criterion names them, and C17 covers the text for free.
4. **N22 and N23.** #1245 plans to run them as regression checks. N22 should wait until #1181 has the missing rule, since we expect it to fail before then.
5. **N24.** #1366 has to keep the incomplete run's finding first.
6. **N12, N12a, and N12b.** N7 and N25 cover a restart.

## What a result can show

Stages 1 and 2 can show an improvement: the old guidance gives the wrong answer once, and the new one gives the right answer once. They can't show that agents do it consistently. Only repeated attempts can, so no report from these stages says the behavior is reliable.

## Reusing results

Each result is stored once, by the issue that ran it, and the others link to it. One can use another's result only when the wfctl commit, model, effort, configuration, and starting state match.

| Result | Runs under | Also answers |
| --- | --- | --- |
| N1, N17, and their controls | #1346 | #1245 can keep them as regression cases |
| N22 and its controls | #1245, as scenario 12, once #1181 has the rule | #1181's fix, and #1346's #1267 case |
| N23 and its controls | #1245, as scenario 14 | #1346's #1267 case |
| N7 | #1245, as scenario 10, if it's ready before stage 3 | #1181's approval boundary, and AC2's review-limit case |
| N25 and its controls | #1346 | #1245's scenario 24, if the setup matches |

#1062 counts attempts, cases, and deliveries separately, and keeps the cost of these runs apart from the cost of delivering work. #1267's 12 replies are earlier evidence for N22, not new attempts.

## Where the numbers come from

- The low end is $0.39 a session, from four review-limit runs at $1.57 (#1207). The high end is $0.80, from 12 sessions at $9.54 (#1190).
- The cap is $1.50 a session. Claude Code can go over a session's cap before it stops, so the real total can pass it slightly.
- Those runs used Sonnet on small test repositories. N1 and N17 need a copy of wfctl's own repository, so stages 1 and 2 may cost more, and the amount is unknown.
- Sonnet results don't show what another model does.
- The maintainer's time is about 30 - 40 minutes to read five first responses, at the 6 - 8 minutes each that #1267 estimated.

## Limits

1. The maintainer knows #1304 and #1375, so N1 and N17 can't show first-read understanding. Use the stage 3 responses for that.
2. #1267 has its own unapproved proposal for about $6 - $7, capped at $10, on how replies are explained. This proposal doesn't include it.
