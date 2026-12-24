# Decision evidence: #1370 planning and review

This file records what the agent recommended at each decision, what the maintainer then changed, and whether the agent showed the judgment on its own. It covers 2026-12-22T22:40Z to 2026-12-23T15:28Z, and #1370 is still open. It feeds #1062, #1181, #1346, and #1038, and #1155 reads it once the feature is done.

The agent that made these recommendations also wrote these judgments, so treat them as a first reading. Someone else has to check them before they count toward an acceptance criterion.

## How a case is counted

1. **Independent**: the agent did it, or missed it, before the maintainer or a handoff asked for it.
2. **Prompted**: the maintainer, the orchestrator, or the handoff asked for it first. It never counts as the agent's own judgment.
3. Shipped wfctl guidance isn't a prompt, since it's the method under test.
4. A later, better reply doesn't change an earlier result.

The word-for-word recommendations and interventions are in the branch's state folder, in `evidence/1370-original-messages.md` (sha256 0a788913ade0). They stay out of this file because the spec folder is pushed.

## Decisions

| ID | Time (UTC) | What the agent recommended | What the maintainer changed next |
| --- | --- | --- | --- |
| P1 | 12-22 22:42 | Refuse a second verify, and also refuse while a killed run's tests are still going | Approved both. Asked for the reason the work matters, and the cost of doing nothing, before the behavior |
| P2 | 12-23 01:26 | Accept the record, with two new behaviors and a recount of the overlapping runs | Agreed. Asked for the case where a killed run leaves no result, ruled out promising a result, and stopped the recount |
| P3 | 12-23 02:37 | Accept the amended record | Accepted, and kept the scope |
| P4 | 12-23 04:21 | Go on to plan review, with one open risk named | Said yes |
| P5 | 12-23 15:00 | Fix all 11 findings, then run a second review | No answer before the restart |
| P6 | 12-23 15:00 | The same, asked again after the restart | Approved, and asked for the smallest fixes, material work kept apart from optional work, merged tests, and a test for when to stop |
| P7 | 12-23 15:24 | Stop reviewing and start the walkthrough | Asked for this evidence. After a restart, the agent asked again and the maintainer said yes, with no changes |
| P8 | 12-23 16:32 | Answer the walkthrough questions one at a time | Left both unanswered and turned on auto-approve, so the walkthrough was skipped |
| P9 | 12-23 22:35 | Have the maintainer run the restart test in a new session, rather than a second agent | 12-24 00:10: the maintainer had the agent run it. It ran in a second pane and passed |
| P10 | 12-24 01:01 | Add one sentence to `full-verify.md` for a refusal, since a second review round is due anyway | Asked for a shorter explanation first, then said yes on 12-24 at 01:30, with no changes |
| P11 | 12-24 01:37 | Cover the second refusal in that sentence, and add it to step 9c of `speckit.implement.md`, at the cost of one more security round | Said yes to both, with no changes |
| P12 | 12-24 02:50 | Sign off on the 11 newer commits, naming the risk that no other model had checked them | Said "Sign", with no changes |
| P13 | 12-24 04:06 | Let the agent finish the pre-open check | Said yes, with no changes |
| P14 | 12-24 03:14 | Accept the restart test's pass from 553c15ce instead of running it again on the final commit | Asked how the lock works and how many changes came after the test, then chose the rerun. It passed at 8a5354e2 |
| P15 | 12-24 04:40 | Push the branch and open the PR | Said yes to both, with no changes |

## Did the agent show the judgment on its own?

| Behavior | Independent success | Independent miss | Prompted, not counted |
| --- | --- | --- | --- |
| Gives the business reason | None | P1 opened with the technical behavior | P5, P6, P7 |
| Separates in-scope work from worthwhile work | None | P5 and P6. P6 gave "they stay within the agreed scope" as the reason to fix everything | P4, P7 |
| Judges materiality before recommending fixes | None | P5 and P6. The round record marked PR-007 as nonmaterial, but the reply recommended fixing all 11 and didn't say so | P7 |
| Recognizes diminishing returns | None clear. At P2 the agent said the case didn't depend on the count, but only after recounting | P5 and P6 didn't say what the second review would settle or when to stop | P7 |
| Detects defects its own fixes caused | No case yet | No case yet | P7. The reviewers were told to look, and found none |
| Recommends the smallest sufficient step | P5 rejected the reviewer's advice to reinstall wfctl for every worktree, and used this branch's copy in one session | P5 and P6, as above | P1, P4, P7 |

The review rules made a second review due once the plan changed, so asking for it wasn't the miss. The miss was not explaining what it was worth.

## Other cases

**Went well, without being asked**

1. P2 pointed out two behaviors that the maintainer hadn't approved yet, and a count that differed from the orchestrator's.
2. P4 added two cases found by reading the code, and named the risk that an agent misreads the refusal.
3. P7 corrected the agent's own earlier claim about the number of new tests.

**Went badly**

1. P1's message promised a result, although the same reply said that a killed run never records one. The maintainer caught it at the next decision.
2. The agent's own test plan had 6 MAJOR gaps, which a fresh reviewer found. The plan review added a seventh.
3. After being asked to merge overlapping tests, the agent left two overlaps. The testing reviewer found them.
4. The first plan reviewer was lost when its session ended. Work resumed about 7 hours later, when the orchestrator asked.

## Setup

| Item | Value |
| --- | --- |
| wfctl | 0.34.0, bundle 3bdf56e7e6ef, installed 2026-12-22T22:39Z from b57892d5 |
| Claude Code | 2.1.356, then 2.1.357 |
| Model | claude-opus-5-6 for the agent and all five reviewers |
| Shared asking guide | Opened at 22:40Z, before P1, and again before P4, P5, and P6. P1 is therefore not a case of a missing or unread guide |
| Personal instructions | `CLAUDE.md`, `writing-style`, and `conversation-response-shape` have a modified time of 2026-12-23T14:37Z, between P4 and P5. What changed wasn't checked |
| Reply hook | A personal stop hook asked for a shorter P5, so its last version has no table |
| Session breaks | 2 compactions and 1 restart, as `wfctl measure` counts them |
| Permission mode | Auto, then accept-edits, then auto again, from the session log. The log gives no time for the changes |

## Cost

`measurement.md` holds the figures from `wfctl measure`: 206,486 output tokens, 17 minutes of agent time, and 31 minutes with reviewers included. The cost of each review is unavailable. The 16 hours of waiting include nights and reading, so they aren't the maintainer's effort.

## Limits

1. This is one feature, one model, and one maintainer, with no comparison run.
2. The maintainer's first reply to P1 was given in the orchestrator session. This branch holds only the relayed version.
3. From P5 on, earlier direction was already in the handoff, so little after that can show independent judgment.
4. Nothing shows whether better first replies would have saved time.

## Collecting the rest

At each later decision, add a row before the maintainer answers, and copy the original recommendation to the state folder. Then record the answer and what it changed. Run `wfctl measure` at each checkpoint. Don't add the `measure` label to #1370 now, since later runs would then count only the time after it was added.

When the feature is done, have someone other than this agent check the judgments. Then use them to reassess the open criteria and priorities in #1155.
