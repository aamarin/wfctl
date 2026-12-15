# Retrospective: when review rounds stopped converging

Checked 2026-12-15, for the maintainer's amendment to #1183. It covers #1181, #1121, #1104, #1182, and #1212, and a second pass the same day added #1175 and #1190 (see "Would the skills reach these decisions alone"). None of them had merged, so defects found after delivery are unknown.

Review rounds found real gaps in all five deliveries. The shared findings skill handled each finding, and usually reassessed a rule after repeated corrections. However, no step asked whether the delivery as a whole was converging. On #1181 and #1121, the maintainer asked that question instead of the agent.

## What each plan review round cost and found

Tokens are summed over every call in the reviewers' transcripts. "All tokens" adds input, cache writes, and cache reads to the output. Open findings are BLOCKER and MAJOR only.

| Delivery | Round | Output tokens | All tokens | Open after |
| --- | --- | --- | --- | --- |
| #1181 | 1 | 35,069 | 2.34M | 16 |
| #1181 | 2 | 24,589 | 1.71M | 15 |
| #1181 | 3 | 41,558 | 2.92M | 8 |
| #1181 | 4, targeted | 46,593 | 4.03M | 7 |
| #1181 | 5, limited to the simplified approach | 57,290 | 6.29M | 6 |
| #1121 | 1 | 44,449 | 2.25M | 9 |
| #1121 | 2 | 42,410 | 2.33M | 5 |
| #1121 | 3 | 45,483 | 2.65M | 4 |
| #1121 | 4, focused on five named risks | 56,381 | 2.68M | 2 |
| #1121 | 5, targeted | 71,194 | 3.72M | 2 |
| #1121 | 6, limited to the fixes from round 5 | 38,527 | 2.28M | 1 |
| #1175 | 1 to 3, sharing reviewers | 134,140 | 12.74M | 18, then 7, then 5 |
| #1175 | 4 | 58,748 | 3.22M | 10 |
| #1175 | 5, testing half only | 24,501 | 1.33M | 7 |
| #1104 | 1 | 41,304 | 2.72M | 11 |
| #1104 | 2 | 27,661 | 3.16M | 2 |
| #1104 | 3, confirmed named fixes | 13,434 | 1.44M | 0 |
| #1212 | 1 | 56,609 | 4.21M | 19 |
| #1212 | 2 | 58,769 | 6.42M | 4 |

#1181's round 3 leaves out a duplicate reviewer (10,530 output tokens) and one that stopped early. #1212's round 2 leaves out one that stopped early. #1182's three rounds left 17, 3, and 0 open. Two reviewers ran across all three, so its cost for each round is unknown.

The token total a subagent reports when it finishes is its final context size, not its usage, as #1038 found on 2026-12-10. #1181's comment that round 4 cost 28% more than round 3 used that total. The transcripts show 12% more output and 38% more tokens in all. The conclusion holds, but the figure doesn't.

## What the rounds show

**Measured**

1. Most targeted rounds weren't cheaper. Round 5 used 63% more output than round 1 on #1181, and 60% more on #1121. #1121's round 6, limited to named fixes, used 13% less output than round 1 and about the same tokens in all.
2. A round that only confirmed named fixes was cheaper. #1104's round 3 used 33% of round 1's output and closed both open findings.
3. #1039's targeted round used about 10% less output than the full round before it (#1038, 2026-12-14). Targeting can go either way.
4. #1182's three code rounds recorded 18, 11, and 17 findings, with no blocker. Counts include duplicates between reviewers. The agent applied 15 of the 22 nits, deferred 5, and rejected 2.

**Judged by the reviewers**

1. Corrections caused 7 of 10 new findings in #1181's round 3, 6 of 7 in its round 4, and 6 of 9 open findings in #1212's round 2.
2. The revision before #1121's round 5 caused every new finding in that round.

**Inferred by wfctl from timing**

Review and correction together took 87% of #1181's output tokens, 90% of #1182's, and 58% of #1104's. These shares are rough, since wfctl recorded none of the stages directly.

**Unknown**

1. Whether the reviewers' growing cost came from longer files, a wider search, or both.
2. Whether a skipped round would have let a defect through. #1212 skipped its third round, and its code has no review yet.
3. The maintainer's reading time, and the current totals for #1121 and #1212, since both were last measured when their design was done.

## Where the skills didn't apply the method

| Delivery | What happened | What was missing |
| --- | --- | --- |
| #1181 | After round 4, the agent asked for a fifth round limited to seven corrections. The maintainer refused and asked for a smaller scope. The evaluation went from 27 starting states to 10 scenarios | Nothing made the agent justify the round or compare it with simplifying. Reassessment looked at rules, never at the size of the evaluation |
| #1121 | The first reassessment rejected moving the check into the state store, partly because two other branches were changing that file. Corrections then helped cause two more MAJORs, and the next reassessment moved it there. The maintainer had set the condition that led to that reassessment | Reassessment doesn't ask which component should own the rule. Coordination cost hid the better boundary |
| #1104 | Three rules in question detection took six corrections. One rule was reassessed, and only its parsing changed. The maintainer asked whether parsing was the only protection, and it was | The count is for one rule, so three related rules never added up |
| #1182 | `findings/report-reading` needed a fourth correction after its reassessment. Most nits were applied, and each fix created commits that the next round had to cover | The skill says a nonmaterial finding can be deferred, but not that fixing one has a review cost |
| #1212 | After round 2, the agent turned eight of nine findings into tasks and deferred one, with no third round. The maintainer had ruled out an automatic one | Nothing. This is the result the method should reach without being told |

#1181's round 2 also ran with most of round 1's MAJORs still open, so it closed only the 3 blockers. #1190 covers that rule in `/plan-review`.

## Would the skills reach these decisions alone

Added on 2026-12-15, from the maintainer's six observations. Each row compares the decision with what the agent did before the maintainer spoke, read from the session transcripts. "Alone" means the agent reaches the right recommendation without being told. A change to a requirement, an accepted record, or the testing policy still needs the maintainer's yes.

| Delivery | Decision | Alone? | What the agent did first | Cause |
| --- | --- | --- | --- | --- |
| #1181 | Simplify the evaluation, and leave authorization to the rules that already own it | No | Asked for a fifth round on seven corrections. It offered a simpler evaluation only if that round failed too | Missing guidance. Reassessment never asked whether the change repeats a rule something else owns |
| #1121 | Move the confidentiality check inside the state store | No | Considered it in the first reassessment, and rejected it because two other branches were changing that file. It recommended the move only after round 4, in a reassessment the maintainer had required | Missing guidance. Nothing says that coordination cost isn't a reason to keep a rule in the wrong component |
| #1175 | Send reports to one push address only, and keep every confidentiality rule | Partly | The round 4 reviewer named this option outside its findings. The agent handled each address separately instead. When the round 5 testing review found more gaps in the same setup, it paused and recommended the narrower rule itself | Missing guidance in the caller. A revision reads the findings, so an option the reviewer gives elsewhere is easy to lose |
| #1104 | Judge the missed questions by what they could cause, and add protection that doesn't depend on detection | No | Reported 5 misses in 20,000, down from 303, and asked for a third round. It checked the misses and the other protections only when the maintainer asked, and found that detection was the only one for an ordinary question | Missing guidance. Nothing says that a rate isn't evidence of sufficiency |
| #1182 | Accept the late test with evidence that it detects the defect, and leave history and reviews alone | Mostly | Followed the late-case rule: it recorded that the test never failed on its assertion, and recommended the exception. It ran `wfctl fault run` only after the maintainer asked for a demonstration | Guidance followed, with one step missing. No skill names `wfctl fault run` |
| #1190 | Count corrections from the saved rounds | Yes, once the gap was known | CodeRabbit found that the count drops when a finding reopens. The agent then recommended counting from #1182's records | Missing evidence. wfctl saved no history of plan review rounds before #1182 |

None of the six is a clear failure to follow existing guidance, and #1182 shows the guidance mostly working. One smaller case is unclear: #1104's test plan gave a reason its late test would have failed on the old text, and the agent ran it there only after the maintainer asked.

**A seventh decision, from #1190's first plan review**

That review left 3 BLOCKER, 15 MAJOR, and 4 MINOR findings. The agent asked to settle all 22 before the second review, since its instructions covered only the blockers. The maintainer agreed, and said to correct what's material, defer valid nonmaterial improvements, and reject unsupported findings with evidence.

The agent reached this alone, but it had to go against its instructions. When a blocker is in `plan.md`, `/plan-review` already takes the MAJOR findings with it. When a blocker cites only `test-plan.md`, section 4 item 6 tells the agent to fix the blockers "and no other finding", and then review again. All three of #1190's blockers were in the test plan, and so were ten of its MAJOR findings. This means a round goes to problems that are already known. The gap is wrong guidance in a caller, and the shared skill has no rule that would correct it. No saving has been measured, since the second review hasn't run.

**By kind of gap**

1. Method: whether the change repeats a rule something else owns, whether one supported setup causes most of the findings, whether coordination cost is hiding the better owner, and what the remaining failures could cause.
2. Callers: `implementing-the-plan.md` doesn't name `wfctl fault run`, and a plan revision doesn't read the options a reviewer gives outside its findings.
3. Evidence from wfctl: the correction count, which #1190 adds on top of #1182's records. For plan reviews, each scan section has a `From fixes` count, and `wfctl measure` prints the total. The reviewer states that count, it covers every priority, and a round can leave it out, so the agent still checks which defects were material. Code review rounds have no such count.

**Limits**

1. This is one maintainer's deliveries over one day, and the agents had already seen related instructions. It shows where guidance was missing, not how often.
2. #1181's simplified round 5 used more tokens than round 4. The evaluation got smaller, but no saving has been observed yet.
3. #1175 and #1104 haven't finished, so nobody knows yet whether the narrower rule or the new protection holds up.

#1038 owns the measures for checking whether these changes help, and #1062 collects them on later deliveries.

## What this changes in #1183

1. Before recommending a discretionary round, the agent names the unresolved obligations, why the evidence isn't enough, and what the round would show.
2. Once corrections have caused two material defects on a branch, whichever rules they're in, the agent reassesses the delivery.
3. The agent compares the options by what each one would show, and cites an observed cost or says it's unknown.
4. Fixing a nonmaterial finding counts the review it makes due.
5. A reassessment also asks about repeated rules, a supported setup that causes most of the findings, and coordination cost. It reads the options the reviewers gave outside their findings.
6. A check that still misses cases is judged by what each miss could cause, and by whether anything else protects against it.
7. Before asking for a test-order exception, the agent shows that the test detects the missing behavior.
8. A correction count with missing history is unknown, not zero.

These change the shared findings skill and one reference in `test-planning`. They need no new skill, review, step, or wfctl code.
