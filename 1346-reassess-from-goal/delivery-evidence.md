# This delivery as evidence for #1346

**Leave this file out of what an agent under test sees,** since it gives the outcome.

This branch changes how an agent reassesses its work when corrections keep failing. The agent that wrote the guidance also had to follow it, on 2026-12-28 and 2026-12-29. This file covers the second code review and what came after it, from 07bc52f5 to 5fc421f3. It says who found each problem, because #1346 asks whether an agent judges its own recommendation before the maintainer has to.

## Who found each problem

| # | Problem | Who found it | What the agent had said before |
| --- | --- | --- | --- |
| 1 | The page on delivery reassessments sent an agent in code review back to `plan.md`, which reopened the plan review. 77d06f44, a correction, caused it | Both code reviewers, each on its own | Nothing. The agent had checked that correction and passed it |
| 2 | Once work had started, nothing told the agent to write a reassessment down before its commit | The maintainer's challenge. They asked whether it survives a restart "when work has started but no commit exists yet" | That its proposed wording gave one clear answer in each of five situations |
| 3 | `/end-session` promises to copy only open findings, so a separate note in the handoff could be dropped | The agent, while it checked the maintainer's question | Nothing |
| 4 | The page on reassessing one rule had the same gap | The agent, while it checked the maintainer's question | Nothing. The agent had read that page when it corrected the other one |
| 5 | Scenario 12 showed an interrupted command as "refused", even when it had changed the file. c530b4c3, a correction, caused it | A code reviewer found the label. The maintainer's challenge showed that it matters | That it could wait for a follow-up issue |
| 6 | The scenario's list left out what the agent told a helper, so an edit with a reason could look like one without | A code reviewer found the gap. The maintainer's challenge showed that it matters | That it could wait for a follow-up issue |
| 7 | The list gave a helper's words as the agent's own | The agent, in the group review the maintainer asked for | Nothing |
| 8 | An interrupted edit passed the check when the file looked unchanged | The agent, in the same group review | Nothing |
| 9 | An error that doesn't say whether the command ran was also shown as "refused" | The agent, in the same group review | Nothing |
| 10 | Problems 1 and 5 were two material defects that corrections had caused, so the guidance called for a reassessment of the delivery before another correction | The agent, only after the maintainer asked it to apply #1346's method to the group | It had asked to fix both scenario findings and didn't mention the reassessment |
| 11 | A command that ran and failed still read as "refused" when its output held the words of a refusal. b2a95be9 left this in place | The agent, on its own, with a probe after the full verify had passed | That b2a95be9 settled the finding |

The agent found none of the first ten before a reviewer or the maintainer prompted it. It found six of them (3, 4, 7, 8, 9, and 10) while it worked on what the maintainer had asked. It found the eleventh with nobody asking for that check, although the maintainer's rule about unknown and prevented steps was what it checked against.

## The shared cause

Something with no record was read as a fact. No result was read as "refused". A step missing from a list was read as "no reason given". A missing commit was read as "no reassessment". The agent named this only after it was asked to look at the findings as a group. Until then, it treated them as separate wording and display problems.

## What this suggests

1. **The reminder wasn't enough.** It was in front of the agent with each message, and it says to reassess at two material defects that corrections caused. The agent followed it for problem 1, where it stopped and asked. It missed the second defect, because it had called that finding minor.
2. **The count depends on the agent's judgment of what's material.** A defect that's called minor never reaches the count.
3. **Checking a fix from start to end found more than checking its wording did.** The agent did that twice, and both times the maintainer had asked for it.
4. **Passing tests didn't show that the correction worked.** The agent's tests and the full verify passed with problem 11 in place, since the tests held only the cases the agent had thought of.

## What it doesn't show

1. This is one delivery, and the agent that made the mistakes also wrote this file. Someone else should check the table against the sources before it's used for grading.
2. No agent has been tested with the final guidance, so this shows no improvement in behavior.
3. It doesn't show what the agent would have found with no challenge, since the maintainer asked before the work ended.

## Sources

- Findings: code run 002 on this branch, c1/1, c1/2, c2/1, and c2/2. c2/3 and c2/4 are the detail sections of c2/1 and c2/2, which wfctl numbered separately.
- Corrections and tests: 77d06f44, c530b4c3, a1824d9d, 4ecdf3a9, 45491197, e4c6971c, b2a95be9, 0b6d6e9f, and 5fc421f3. The bodies of e4c6971c, b2a95be9, and 5fc421f3 hold the reassessments.
- The maintainer's questions: the conversation of the session on this branch, 2026-12-29.
