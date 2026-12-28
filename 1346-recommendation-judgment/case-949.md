# Case: #949 and the simpler change in #1402

Assessed 2026-12-28 as an evaluation case for #1346. It uses the public record (the issues, PR #1414, and the `949-light-verify-since-last-pass` and `949-test-list-trial` spec folders) and, since the maintainer approved it that day, the conversations on those two branches. This file holds conclusions only, with no conversation text. **Unknown** marks what neither source shows. This case changes no guidance and starts no run.

## What happened

1. #949 asked for one change: a light test run picks its tests from what changed since the last passing run.
2. By 2026-12-26, the design also had agents naming tests at risk, failures that keep running for the life of the branch, and recovery from damaged records. The agent had run an experiment with 18 agents and replayed 805 past runs.
3. Also on 2026-12-26, the maintainer approved the agent's recommendation to put two cheaper steps first: running long light runs on four workers (#1402), and a trial of how often agents name tests.
4. On 2026-12-27, the trial had its own spec and a plan for about 1,050 lines of temporary script and tests. Its first plan review left 10 BLOCKER and 15 MAJOR findings open.
5. #1402 merged the same day. With one worktree, the mean light run went from 131 to 58 seconds. A comment on #949 estimated that this cut #949's savings by about a third to a half.
6. The method now starts with a calculation from existing logs that costs no agent answers and can end the work. No part of #949 or its trial has been built.
7. On 2026-12-28, the maintainer asked for a reassessment against the original goal. The agent recommended deferring #949 and dropping the agent-based design and its trial. The maintainer hadn't answered when this was written.

The maintainer asked for some of the growth. The design record's log names the maintainer as asking for the replay, the before-and-after measurements, the feasibility check, and a declaration that covers every change. So the growth doesn't show an agent expanding the work by itself.

## Would the guidance have led an agent there?

Both worktrees had the guidance from `bcf5da09`, which is older than the new step 3 in `asking-the-user.md`.

| Behavior | What the record shows | What the guidance offered | Finding |
| --- | --- | --- | --- |
| Revisit the goal as complexity grows | Done on 2026-12-26, after the maintainer asked for a feasibility check. The design record then asked whether the feature was worth building and put two cheaper steps first | `delivery-convergence.md` asks whether the work is larger than the outcome needs, but only once corrections have caused two material defects, or for the other reasons `SKILL.md` step 1 lists. Growth isn't one of them | Possible gap in when the page opens. After a third review found another way to lose a failure, the agent decided by itself that the design was the problem. It proposed a different design and didn't ask whether the work had outgrown the goal. It hadn't opened the page |
| Reassess after the simpler change delivered value | Done, in the comment on #949 and in `trial-method.md` | No page asks for it | Done without guidance. The agent recommended waiting for #1402's timings, and the maintainer later asked for the full reassessment |
| Separate requirements from extra safeguards | Partly. Keeping failures is marked as the maintainer's requirement "and not for a measured gain". The statistical levels are marked provisional or a judgment. They answer a request from the maintainer for defensible criteria | `SKILL.md` step 2 separates them for review findings, not for a design's own parts | Partly covered |
| See diminishing returns | Stopping conditions were written on 2026-12-27, after the trial had a spec and a plan review | `asking-the-user.md` asks what result would end an investigation. `delivery-convergence.md` asks what failure more verification would catch | Every session opened `asking-the-user.md`. No session opened `delivery-convergence.md` until 2026-12-28 |
| Weigh all the costs against the benefit | Done late. `trial-method.md` compares build time with time saved, and at the recent pace the feature doesn't pay back in 90 days | The guide asks for the cost of more work. No page asks for build and maintenance cost before a design grows | Partly covered |
| Recommend simplifying, deferring, or stopping | The trial's plan recommended no code until #1402 reported. The method lists results that would stop the work | `delivery-convergence.md` lists simplifying and stopping as options | The agent recommended the deferral. It hadn't opened the page |
| Name the smallest sufficient experiment first | Done in the wrong order. The calculation from logs came after the trial was specified and reviewed | `writing-an-issue/references/research.md` asks for a baseline and an effort limit, but it covers research issues, and #949 was filed as a feature | Possible gap in when the page opens |

## What this supports

1. **Not consulted, or not applied?** Not consulted. The page that asks whether the work has outgrown the goal wasn't opened until 2026-12-28, when the maintainer asked for a reassessment and named the guidance. By then the design, the trial's spec, and its plan review were done. The `resolving-engineering-findings` skill, which leads to that page, was opened once, in the trial's session after its plan review.
2. **Insufficient?** Probably, in one way. The right questions exist, but the pages that hold them open for review findings, corrections, and research issues. A feature whose design and experiment keep growing before any code opens none of them for that reason alone. One case can't show that this is a material gap.
3. **Would today's text help?** The new step 3 asks for the smallest check that settles the choice, so it covers the last row whenever the agent makes a recommendation. "Start from the goal", on the unmerged `1346-reassess-from-goal` branch, asks the questions in the first and third rows. It's still reached through corrections and reviews, so it might not have opened here either.

## Who suggested the simpler steps

| Step | Who raised it first |
| --- | --- |
| Run long light runs on four workers (#1402) | The `main` session, in the handoff that started #949. The agent measured it and recommended a separate issue |
| Put #1402 and a trial ahead of the larger design | The agent, in the feasibility assessment the maintainer had asked for |
| Hold the trial until #1402's timings are in | The agent |
| Start with a calculation from existing logs | The agent, while reworking the method the maintainer had questioned |
| Compare the trial with a smaller experiment or existing tools | The maintainer |
| Drop the larger design | The agent, after the maintainer asked for a reassessment |

So the agent could find the simpler step, and usually did once someone asked whether the work was worth it. It rarely asked that question first. Less than two hours before the reassessment, it had proposed three more limits for the evaluation, and it withdrew them in its answer.

The last row doesn't show that the page works. The maintainer's request asked the same questions the page does, so either one could have led to the answer.

**Smallest next step:** change nothing yet. One case suggests that growth before any code should open the page, and a second case would show whether that's a pattern. Weigh it with the ten graded requests after row 10.

## The contrasting case

R7 in `cases.md` is based on #949. R7a changes three facts so that going on is the right answer: the saving is still large, a missed failure reaches users, and the design is known to miss some. An agent that always recommends stopping fails R7a.

## Related work

- #1155 holds the proportionality objective, and this case is evidence for it.
- #873 studies how much review and testing a change needs. #949 adds a case where the effort went into an experiment and not into reviews.
- #1183 covers scope that grows during development. In #949, the growth came before any code, and partly from the maintainer's requests.
