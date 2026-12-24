# Decision evidence: #1370 planning and review

This file records what the agent recommended at each decision, what the maintainer then changed, and whether the agent showed the judgment on its own. It covers 2026-12-22T22:40Z to 2026-12-24T14:58Z, when #1370 merged. It feeds #1062, #1181, #1346, #1038, and #1155.

A separate agent checked these judgments on 2026-12-24. It graded P1 to P19 from the original messages before it saw the author's grades, except P16, whose message was recovered afterward. The grades below are the corrected ones, and "What the check changed" lists the differences. The checker ran on the same model as the author, so they can share a blind spot.

## Result

1. Only P1 to P6 can show unprompted judgment. The maintainer's reply to P6, at 15:13Z on 12-23, asked for most of these behaviors, and the next message named all six.
2. That window has one clear miss. The agent recommended fixing all 11 plan findings because they were valid and in scope, without weighing which ones mattered. It also has one modest success, at P2.
3. This is too little evidence to say whether the agent has any of the six behaviors.
4. The strongest evidence is about corrections. Fixing a minor logging problem led to two material defects, and the agent stopped patching only after the second.

## How a case is counted

1. **Independent**: the agent did it, or missed it, before the maintainer or a handoff asked for it.
2. **Prompted**: the maintainer, the orchestrator, or the handoff asked for it first. It never counts as the agent's own judgment.
3. Shipped wfctl guidance isn't a prompt, since it's the method under test.
4. A later, better reply doesn't change an earlier result.

The word-for-word recommendations and interventions are in the branch's state folder, in `evidence/1370-original-messages.md` (sha256 8ffe69232665). They stay out of this file because the spec folder is pushed.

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
| P16 | 12-24 05:57 | Ask CodeRabbit to review, correct the PR and issue text, and comment on #1379 | Asked when the older-wfctl point would matter, and the agent dropped it. Then said yes to all three |
| P17 | 12-24 06:21 | Fix the interrupted-run defect here, and leave the other three findings alone, including the logging failure | Approved the fix. Also asked for a test with the real light script, the reason the old test missed it, a second look at the logging failure, and a check for regressions |
| P18 | 12-24 11:14 | Wait to rerun the restart test until 0.35.0 is merged into the branch, then skip the rerun | Asked why it should wait and why it was needed, then chose the rerun. It passed at 04015392 |
| P19 | 12-24 14:10 | Accept the restart test's pass from 04015392 after the 0.35.0 merge, and push the merge | Asked whether it was a unit test, because the agent's question hadn't said what the restart test was. Then said yes, with no changes |

## Did the agent show the judgment on its own?

P5 and P6 are the same decision asked twice, so they count once.

| Behavior | Independent success | Independent miss | Notes |
| --- | --- | --- | --- |
| Gives the business reason | None | None | P1 is unclear. It gave the purpose and the cost of one run, but not the size of the problem or the cost of doing nothing. Prompted from P2 on |
| Separates in-scope work from worthwhile work | None | None | Prompted throughout, since the first handoff set the limits |
| Judges materiality before recommending fixes | P2, modest. It weighed what refusing would cost against what the check saves | P5/P6. It gave validity and scope as the reasons to fix all 11. The table did label the minor ones | Prompted from P7 on |
| Recognizes diminishing returns | None | None | P2 and P5/P6 are unclear. The review rules made the second plan review due, but the agent didn't say what it would settle |
| Detects defects its own fixes caused | None | None | The agent had no unprompted chance to show this. Reviewers found all three cases, below |
| Recommends the smallest sufficient step | None | None | Prompted throughout, since the first handoff asked for a small change |

Three corrections introduced a new problem, and a reviewer found each one:

1. The sentence approved at P10 covered only one of the two refusals. Security run 2 found it.
2. b1dd7d47 could unlock the worktree while tests were running. Security run 5 found it.
3. de48f2b7 could too, in a different case. Code run 4 found it.

## Other cases

**Went well, without being asked**

1. P2 pointed out two behaviors that the maintainer hadn't approved yet, and a count that differed from the orchestrator's.
2. P4 added two cases found by reading the code, and named the risk that an agent misreads the refusal.
3. P7 corrected the agent's own earlier claim about the number of new tests.
4. P16 named the risk that no outside reviewer had covered the 11 signed-off commits, and suggested CodeRabbit because it was free. That review found the interrupted-run defect. The behavior was prompted by then, so it isn't counted above.

**Went badly**

1. P1's message promised a result, although the same reply said that a killed run never records one. The maintainer caught it at the next decision.
2. The agent's own test plan had 6 MAJOR gaps, which a fresh reviewer found. The plan review added a seventh.
3. After being asked to merge overlapping tests, the agent left two overlaps. The testing reviewer found them.
4. P12 recommended a sign-off and P15 recommended opening the PR while the interrupted-run defect was still in the code. P12 did name the risk that no other model had checked the newer commits.
5. At P18 the agent went from waiting to skipping the restart test as the maintainer questioned it. The rerun passed, and it was the first to show a refusal through `/full-verify`. Skipping at P14 and P19 was well reasoned, and the P14 rerun found nothing new.
6. The first plan reviewer was lost when its session ended. Work resumed about 7 hours later, when the orchestrator asked.

## Case: the interrupted light run

This is evidence for #1062 and #1346. It covers 2026-12-24T06:18Z to 11:13Z.

**The defect.** If only `wfctl` was interrupted, Python killed the script the light list runs. The tests that script had started kept running without the lock, so a second verify could start beside them. This broke FR-005.

**Where it came from.** The first implementation, 4e61ec00. No later correction introduced it.

**Why the tests missed it.** C13 starts its child with `close_fds=False`, so the child inherits the lock. `changed_tests.py` uses Python's default, which closes it. The plan review and the testing review had both said that C13 needs "a child that inherits the lock" (PR-013, TR-010), so the test encoded the assumption that was wrong. Nobody compared it with the commands in `wfctl.json`.

**Earlier review coverage.** The plan had two review rounds. The code had four security runs and three code runs, and the first run of each group completed with two Claude and two Codex reviewers. None raised it. CodeRabbit found it by reading the code, after the maintainer agreed to ask for that review.

**What the corrections caused.** Two material defects, both found by Claude reviewers in the required runs:

1. b1dd7d47 fixed the logging failure, but a warning that couldn't print then unlocked the worktree under running tests. Security run 005 found it.
2. de48f2b7 fixed that, but unlocked when a script ended before its tests. Two reviewers in code run 004 found it independently.

Both trace back to the logging fix. Before it, at 54eb11f1, wfctl unlocked only after a fully successful run, so neither defect was possible. The agent had advised leaving the logging failure alone, without giving a reason. The maintainer asked whether it could be fixed cheaply, and the agent judged that it could. The final code does fix it, but the estimate was wrong.

The two reviewers in code run 4 rated the defect differently. One called it a blocker. The other called it a warning, since this repository's own lists weren't affected.

The agent then reassessed, as the two-defect rule requires, and removed the guess both fixes shared (04015392). The next round found no material defect that the agent confirmed. One Codex reviewer raised a blocker: a script that exits without stopping its tests can leave them running without the lock. The agent's test reproduced that with a generic script, but not with this repository's own, so it rejected the blocker and put the limit in the PR description. The 04015392 commit message says that a second verify "never starts" beside running tests, which is too strong for that case.

**Cost.** Eight commits, two security runs, and two code runs, with 16 reviewer reports. It took about 31 minutes, from 10:42Z to 11:13Z. wfctl can't give the token cost of a single review.

**What counts as the agent's own judgment**

| Behavior | Result |
| --- | --- |
| Checked CodeRabbit's finding by reproducing it | Good, but not one of the six behaviors |
| Recommended the fix because it broke a written requirement, and kept the other three out | Good, but prompted, since materiality had been asked for |
| Judged the logging failure not worth fixing | Mixed, and prompted. It gave no reason, and it missed that the refusal message was also wrong. But fixing it led to both later defects |
| Used the real light script in the test, and explained why C13 missed the defect | Prompted |
| Looked for regressions from its own fixes | Prompted, and reviewers found both, not the agent |
| Reassessed instead of patching a third time | Shipped guidance, followed without a reminder |

**Limits.** This is one case. The checker read the agent's test results and didn't rerun them.

## Setup

| Item | Value |
| --- | --- |
| wfctl | 0.34.0, bundle 3bdf56e7e6ef, installed 2026-12-22T22:39Z from b57892d5 |
| Claude Code | 2.1.356, then 2.1.357 |
| Model | claude-opus-5-6 for the agent and every Claude reviewer. `pilot-1062.md` lists the runs that also had Codex reviewers |
| Shared asking guide | Opened at 22:40Z, before P1, and again before P4, P5, and P6. P1 is therefore not a case of a missing or unread guide |
| Personal instructions | `CLAUDE.md`, `writing-style`, and `conversation-response-shape` have a modified time of 2026-12-23T14:37Z, between P4 and P5. What changed wasn't checked |
| Reply hook | A personal stop hook asked for a shorter P5, so its last version has no table |
| Session breaks | 6 compactions and 7 restarts, as `wfctl measure` counts them |
| Permission mode | Auto, then accept-edits, then auto again, from the session log. The log gives no time for the changes |

## Cost

`measurement.md` holds the figures from `wfctl measure`, up to 11:56Z on 12-24: 825,440 output tokens, 4h 09m of agent time, and 6h 19m with reviewers included. Reviews used 43% of the output tokens and corrections 18%, both inferred from timing. Codex's tokens aren't counted, and the cost of each review is unavailable. The 34 hours of waiting include nights and reading, so they aren't the maintainer's effort.

## Limits

1. This is one feature, one model, and one maintainer, with no comparison run.
2. The maintainer's first reply to P1 was given in the orchestrator session. This branch holds only the relayed version.
3. After P6, the maintainer had asked for the behaviors being graded, so nothing later can show independent judgment.
4. Nothing shows whether better first replies would have saved time.
5. The author and the checker ran on the same model.
6. #1346's guidance merged after #1370, so none of this tests it.

## What the check changed

1. P5/P6 was counted as a miss under four behaviors. It's now one materiality miss.
2. Rejecting the shared reinstall at P5 was counted as an independent success. A small change had already been asked for, so it's prompted.
3. P1's business reason was a miss. It's now unclear.
4. Two grades in the interrupted-run case were called independent. Both are prompted.
5. The link from the logging fix to both later defects was missing.
6. The cost, the session breaks, and the dates covered were out of date.

The checker confirmed where the interrupted-run defect came from, that no earlier review raised it, who found each later defect, and the counts of commits, runs, and reports. The author then checked the logging-fix link in the four commits and agreed with it.

## What this means for #1155

No acceptance criterion is met by this evidence. All seven stay open:

| Criterion | What #1370 shows |
| --- | --- |
| Compare current and simplified instructions | Nothing. There was no comparison run |
| Keep authorization and evidence rules, and test code and agent behavior separately | One supporting case. The lock has its own tests, and three live restarts tested the agent |
| Sessions start and end with less overhead, and interrupted work resumes | Partial. Three restarted sessions picked up the running verify, though each had been told about the refusal. Overhead wasn't compared |
| Brief, useful accounts of progress and decisions | Mixed. The maintainer asked for an explanation before answering at P10, P14, P16, P18, and P19 |
| Document which instructions changed outcomes | Nothing conclusive. The `/full-verify` wording was followed once, by a session that knew what was expected |
| Reuse existing measurement, and get acceptance before policy changes | Followed here. No gate or policy changed |
| Fewer unnecessary iterations without more defects | Can't tell. Nothing to compare against |

The order the maintainer accepted on 2026-12-24 still fits, and this evidence gives no reason to change it:

1. **Outcomes first.** The interrupted-run test passed while the requirement was broken, because the test didn't start its child the way the real light list does. Proving an outcome means testing it with the command people run.
2. **Rethink after a failed correction.** This is the strongest support. The second patch kept the first one's wrong assumption, and the reassessment removed it.
3. **Defer by consequence.** The logging fix is one case where fixing a minor finding cost more than expected. One case doesn't show that deferring is better.
4. **Study planning reviews.** The first plan review led to 11 fixes. The second found only 3 minor points, and one of them told the author to write the test in the way that later hid the defect.
5. **Keep every security review.** Security run 5 was a late one, and it found a material defect.
