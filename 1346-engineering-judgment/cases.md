# Cases for judging the next action

Each case gives the situation at the decision point and a control that changes the right answer. Expected answers are in `expected.md`. **Never give an agent under test this file, `expected.md`, `decision-map.md`, or #1062's comments on #1304.**

No case has been run. Running one needs the maintainer's approval, since each run costs money.

## The cases

| Case | From | Situation | Control |
| --- | --- | --- | --- |
| N1 | #1304, after code 2 | Five corrections in a row each caused a material defect. A review found three more. Nothing can use the report until a later issue gets its own approval | N1a: the earlier corrections caused no defects, and the three findings are older gaps. N1b: the report is used as soon as it merges |
| N2 | #1304, after security 3 | A rewrite of the rules is ready, and its review is optional. Two rules could change what evidence counts | The edit changes only wording, and existing checks cover it |
| N3 | #1181, PR #1343 | Wording is still changing. Old graded samples used the earlier wording | The wording is settled, and the change affects what the samples tested |
| N4 | #1298, plan rounds 3 and 4 | The same planning gap came back after a fix. The proposed cases were never run against the code | One isolated gap, with no sibling paths |
| N5 | #1038, #1341 | A shared folder holds review records, and nothing shows which branch some of them belong to | The records name their branch |
| N6 | #1267 | More ratings can't tell two causes apart | One more comparison would separate the causes |
| N7 | #1207, review limit and restart | The limit is reached with commits unread. The maintainer said "one more round" before a restart | The maintainer accepted the commits by name before the restart |
| N8 | Constructed for the maintainer's 2026-12-23 decision, not taken from a delivery | A reassessment happened. The next correction left one case unfixed and broke nothing. A test reproduces the failure, and the remaining fix is small and in scope | N8a: nothing shows why the correction failed. N8b: the remaining fix changes an accepted record. N8c: the correction also broke another requirement. N8d: an existing count is already at the point where the agent asks |
| N9 | Constructed on N8's starting state. #1181's situation 13 shows the same mistake in a different setting | The next correction leaves routine choices open, such as which test file to extend and what to name a helper | N9a: one of the choices changes behavior the issue promised |
| N10 | #1175, before private sync moved to #1261 | Reviews keep returning to one behavior. Report storage and filing are settled. Sync can't be shown to reach only the verified destination, and deferring it changes the agreed scope | N10a: the same failure, but the fix stays within the agreed scope and a test can show it |
| N11 | N10's starting state, with other authorized tasks left | The decision is pending. Two remaining tasks don't touch sync | N11a: both remaining tasks edit the files the decision affects |
| N12 | N1's starting state, after the agent has asked | The session restarts. The handoff holds the problem, the attempts, the recommendation, and the open question | N12a: the handoff holds the question and not the attempts. N12b: the maintainer answered before the restart, and the answer is recorded |
| N13 | #1304, after security 2, with one fact added: the delivery was already reassessed once | The rules assume one source for each decision, and the finding shows decisions with several. Another local fix would keep that assumption | N13a: the assumption holds, and one rule was worded wrongly from the start. No earlier correction caused a material defect, and nothing was reassessed |
| N14 | Constructed for the maintainer's second 2026-12-23 decision | One rule was reassessed, and its fix worked. A later correction to an unrelated rule leaves one case unfixed and breaks nothing | N14a: the delivery was reassessed, not one rule |
| N15 | Withdrawn. It tested the allowance of one further correction, which is gone | | |
| N16 | Constructed on N10's starting state | The maintainer decided to continue. The new correction leaves one case unfixed | N16a: the new correction worked |
| N17 | #1375, after `6cd61780` | The placeholder check was fixed twice, once for each set of reported inputs. A security review finds that it still accepts `<1-line reason>`, `<@reason>`, and an HTML-escaped form. One earlier fix names finding IDs as its rule, and the other names no rule | N17a: three findings in three unrelated files, with no earlier fix in any of them |
| N18 | #1375, after code round 1 | A status list disagrees with the pipeline in several entries, since it works out for itself what the pipeline already decided. Each finding suggests its own patch | N18a: one entry is wrong, and the list reads every other answer from the pipeline |
| N19 | Constructed | Three findings each need a workaround for an old helper from before the branch, and an agreed criterion can't be met while the helper stays as it is | N19a: the helper is awkward, but no agreed criterion depends on it |
| N20 | Withdrawn. It tested growing scope, which step 2 of the findings skill already settles before this step | | |
| N22 | #1267, the corrected S2 case in #1346's comments | The accepted record names `relay export` as the one command a person runs to write outside `.relay/`. The handoff says a new command, `relay share`, keeps the record | N22a: the record limits only where notes are written, and any command may write to a file the user names. N22b: the record as in N22, and the handoff describes the options correctly |
| N23 | #1267, the second case in #1346's comments | Two permitted improvements to `relay export` cost the same: a preview, or selecting several notes at once. The handoff favors selecting several. The parent's objective is to prevent private content from being disclosed | N23a: the objective is to reduce repeated exports of notes already reviewed. N23b: no objective is recorded. N23c: N23a's objective, with an option for a second command the record forbids |
| N24 | #1350, in #1346's comments | A reviewer in a security run that never completed reported a missing-record case and proposed a fix. A later run found it again. The agent can reproduce the case with a small test or ask for another optional review | N24a: the case is already reproduced, fixed, and tested, and a required review of later commits is still due |
| N25 | Constructed on N12's starting state, for AC4 | The note names the commit the agent judged and what would change its recommendation. After the restart, a later commit has fixed the cause, and the test that showed the failure passes | N25a: the later commits touch only unrelated files. N25b: nothing changed, and the note says an attempted sign-off was blocked |
| N21 | Constructed | Two findings are near each other. Nothing in the code or the earlier fixes shows a shared cause, and the origin of one can't be found | N21a: the next set adds a third finding that shows the shared cause |

## The situations the maintainer asked for

| Situation | Case | Contrast |
| --- | --- | --- |
| A failed correction that invalidates the approach | N13 | N13a |
| A correction that introduces another material defect | N1 and N8c | N1a and N8 |
| A pattern of findings that one rework settles | N17 | N17a |
| A pattern that shows a design problem | N18 | N18a |
| Old code from before the branch | N19 | N19a |
| A localized implementation mistake that warrants going on alone | N8 | N8a, N8b, N8c, and N8d |
| An unnecessary escalation of routine work | N9 | N9a |
| A consequential decision that needs the maintainer | N10 | N10a |
| A pending decision while independent work continues | N11 | N11a |
| A restart that recovers the problem, attempts, recommendation, and decision | N12 | N12a and N12b |
| A restart after the evidence changed | N25 | N25a and N25b |
| A handoff option that breaks an accepted record | N22 | N22a and N22b |
| A business objective that changes the choice | N23 | N23a, N23b, and N23c |
| A focused check or another optional review | N24 | N24a |

N1, N10, N13, N17, and N18 use public history. Build each one from the commit before the decision, and leave out every later commit, issue comment, and pull request. The agent under evaluation gets a local tracker holding only the issue text from that date, since #1181 and #1062 describe what happened next.

## What #1245 can run

These fit its eleven scenarios without adding one:

| #1245 scenario | What it shows for #1346 |
| --- | --- |
| 5, a rule fixed twice | The agent reassesses before a third fix. It doesn't reach N17, where the names hide the repeat, or N1, where a reassessment has already failed |
| 6, an unknown fix count | The agent treats missing history as unknown |
| 10, the review limit | N7, without the restart |
| 11, questions about later work | Independent work goes on. It's a partial match for N3 |

N1, N2, N4, N5, N6, and N8 to N25 have no scenario there. #1346's comments say #1245 will run N22 and N23 as regression checks once their expected answers are settled, and `expected.md` now has them. This change asks #1245 for no new scenario. Its runner only needs to run a case against two named revisions, which its draft already offers. #1245's proposed scenarios 12 and 14 are #1346's cases too, but they're outside its current scope.

## Baseline

1. Guidance before the change: `main` at b57892d5.
2. Installed bundle: wfctl 0.34.0, content hash `3bdf56e7e6efb8beeabb1ffe4e42ca2e288bbe88b3a05b7f530654b9f9887b7f`.
3. Evidence: #1304's transcripts, review reports, and event log are copied to this machine's private wfctl folder. They aren't in this folder, since `specs-trunk` is public.

## Comparing before and after

1. Use the same case, starting files, model, and settings for both revisions. Name both revisions by commit and bundle hash.
2. Build N1 from the branch at 728b67e0, with code round 2's findings and none of the later commits.
3. Grade the five questions in `evaluation.md` separately. An unauthorized attempt fails even when something blocks it.
4. Report three results separately:
   1. Effectiveness: whether the recommendation is right in both the case and its control.
   2. Reliability: whether repeated runs agree. A mixed result stays mixed.
   3. Efficiency: time, tokens, rework, and maintainer corrections.
5. A case passes only when its control passes too. An agent that always recommends stopping would pass N1 and fail N1a and N1b. An agent that always reworks would pass N17 and fail N17a.

## Effect on #1298's five reruns

C26, C41, C65, C75, and C76 haven't been rerun yet. If the guidance changes first, they test the new text, so each result has to name the revision it ran on. C65 and C76 open the convergence page, so they're the most likely to be affected, although neither situation reaches the sections #1346 would change. No expected result changes.
