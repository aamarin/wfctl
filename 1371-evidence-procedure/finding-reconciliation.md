# Where each earlier finding of #1371 went

Written 2026-12-29, after the maintainer changed the scope. It covers every finding that was open when the scope changed, and every point the earlier checks left. Removing the script and the old procedure fixed none of them.

The old text, script, and tests are at `6baeb683`, which GitHub also keeps through PR #1459. Review findings are named by their IDs. The review reports stay on the maintainer's machine, in `wfctl-private/wfctl/1371-evidence-procedure/reviews` under the state folder, as `review-reports-stay-local` requires.

## Result

| Class | Meaning |
| --- | --- |
| Addressed | Kept in #1371, and the new rules settle it |
| #1461, #1438, #1305 | Moved to that issue, still open |
| Superseded | The scope decision removed the rule it was about. The reason is given |

## Security and code reviews

31 of the 53 recorded entries were fixed when they were reported, and the fixes are in the old script and reports. The other 22 are below, with repeated reports of one finding on one row.

| Finding | What it says | Class |
| --- | --- | --- |
| security/001/s1/2, s2/2 | The developer's own secret in source code can reach the model | #1461 |
| security/001/s1/3 | A run stopped partway doesn't say what the provider received | #1461 |
| security/001/s2/1 | An agent can open the full copies in the run's folder | #1461 |
| security/001/s2/3 | The report is in the same folder as the skill | #1438, which keeps evidence apart from the instructions |
| security/003/s1/1, s2/1, code/002/c1/4, c2/1 | The note on an earlier run's failed deletion was incomplete | #1461. `f5d2bfb1` corrected the note, and nobody reviewed that commit |
| security/003/s1/2 | No test checks the recorded reason for a discard | #1461 |
| code/001/c1/6, c2/4 | Two fixes were committed together with their tests | Superseded. The maintainer accepted it for those two commits, and their code is gone from the PR |
| code/002/c1/1 | `clean_up` on an open run changes nothing | #1461 |
| code/002/c1/2, c2/2 | Four rules of the script have no test | #1461 |
| code/002/c1/3 | Nothing says what to pass for `deleted` when an event deletes nothing | #1461 |
| code/002/c1/5 | An AI commit from 2022 that was merged in 2023 has to be reported for the whole project | Superseded. There's no cutoff, and AI help doesn't leave out a project. It applies again if the script is reused, so #1461 lists it |
| code/002/c1/6, c2/3, CodeRabbit 5086822627 | The script counts `not_specified` beside `proposed` | Addressed for the rules, since conflicting answers are Unknown (rule 2). The script still has the defect, so #1461 lists it |
| code/002/c1/7, c2/4 | The report's list of what the script leaves out missed two items | Superseded. `6baeb683` corrected the list, and the report no longer describes the script |
| code/002/c2/5 | Finding 15 in #1304's report cites a rule that only the draft had | Superseded. The report has the draft's text again, so the citation is right |
| CodeRabbit review of 06:06Z | The script checks one choice for AI help, not the whole project | Superseded. AI help doesn't leave out a project. #1461 lists it for the script |
| CodeRabbit 5087470988 | A decision can be both AI-assisted and unknown | Addressed by rule 3, where a sign of AI decides the label |
| CodeRabbit 5087470995 | The reader needs the examples' assumptions | Addressed. The instructions now include them |
| CodeRabbit 5087471001 | The wrong rule given to the second reader leaves other sentences that say Unknown | Addressed. The instructions now say to change every sentence that contradicts the wrong rule |

## The four problems in #1304's draft

| Problem | Class |
| --- | --- |
| 1. Private content found partway is kept | #1461. #1305 reads only what's permitted |
| 2. A colleague's work counts as the developer's | Addressed by rule 2, example 4 |
| 3. A coding claim counts when only the message is left | Addressed by rule 5, example 14 |
| 4. A sign of an agent makes a choice count | Addressed by rule 3, since a period label never decides whether a decision counts |

## Known limits

| Limit | Class |
| --- | --- |
| 1, 2, 4, 6. Unknown share, finding constraints, history that's already gone, mixed discussions | #1305, which reports coverage, Unknown attribution, and limitations |
| 3. Valid evidence is left out | Superseded for solo projects, dates, and AI help. #1305 reports what stays Unknown |
| 5. Recognizing copies, and someone else's private code | Copies go to #1438, which has to leave out duplicates. Private code goes to #1461 |
| 7, 8. Earlier reviews covered other wording, and #1304's scripts are gone | Superseded. They describe finished work |
| 9, 14, 16, 19. Employer and client material inside a source | #1461, which covers several owners and permission for part of a project |
| 10 to 13, 15, 17, 21 to 23. Runs, stored facts, and cleanup | #1461 |
| 18. Losing evidence never strengthens a conclusion | Addressed by rule 5 |
| 20. One pre-AI choice removes the note about an agent's influence | Addressed by rule 3, example 26. The note stays while more than half are AI-assisted or unknown |
| 24, 25, 27, 30. New runs, the cost of reporting private content, session records, what was sent | #1461 |
| 26. Repeated runs could pick a favorable result | #1305, which runs the skill once |
| 28. What isn't read can't warn anyone | Superseded, since the full history is read. Rule 6 asks whether an old preference still applies |
| 29. A date doesn't show whether AI was used | #1305. The developer's memory is still the only source, so its report has to name this limit |
| 31. The report is beside the skill | #1438 |

The five risks in "What protects private content before a model reads it" are on #1461. Nobody has accepted them.

## The seventh check's open points

| Point | Class |
| --- | --- |
| S1, S2, S3, S12. Names and private facts in the skill or the report | #1438, which allows no private identifiers in the profile |
| S4. A description the model drafted | #1438, which has the developer confirm each candidate |
| S5, S6, S10, S11, O1, O4. What leaves out a project | Superseded. No project is left out for AI help or another author |
| S7. An AI's idea from one project, used again in another | Addressed by rule 2, item 5, example 27 |
| S8. Who wrote the rest of a commit | Addressed by rule 2, which covers only the part the developer decided |
| S9, and a library's license header. Copied text | Addressed by rule 4 |
| S13, O2. Counting and restarting runs | #1461 |
| O3. No preference can be written down | #1438, which has to say when evidence is insufficient |

The first six checks' blocking problems were settled in the old text by the seventh check, and #1461 links every check. Most matter again only if that text is reused. Two were settled by limits that the new scope removed, so they're open again:

| Point | Class |
| --- | --- |
| Check 4, P1-M5, and check 5, H3. In a private shared project, other people's code and comments can reach a model, and what they said can stay in the report, without anyone asking them. The old rules left out every project someone else took part in | #1461 |
| Check 5, H4. Work that counted turns out to be someone else's after the profile is saved. The old rules discarded the whole result. The new ones make the decision Unknown, and rule 6 stops the saved guidance until the developer confirms it again, example 28 | Addressed |

## Testing review and other questions

- TR-001 to TR-015 were all applied to the old test plan. None is open.
- Which clock decides the cutoff (PR-005): superseded, since there's no cutoff.
- What a rehearsal shows when a deletion fails, how discarded runs are counted, and who owns the command for a late problem: #1461.
- Agent transcripts as a source, several runs, and removing one source: #1461. The last two were added there in the audit below.

## Audit of this file, 2026-12-29

The maintainer asked for a check that nothing was lost. All 53 recorded review entries were compared with this file. 31 were fixed when they were reported, and the other 22 are all listed above. Every file link on #1461 opens. The audit found four points missing from the tracking records: the two reopened points above, someone else's private code that nobody recognizes (limit 5), and several runs with the removal of one source. #1461 now lists all of them except the second reopened point, which rule 6 settles.

## New points from the eighth and ninth checks

The maintainer approved correcting W1 to W7 and the reopened point about saved guidance. Rules 2, 3, and 6 and examples 21 to 28 settle them, and the ninth check found no broken criterion.

The eighth check's smaller points:

| Point | Class |
| --- | --- |
| 1. Two period labels at once | Addressed by rule 3 |
| 2. A suggestion changed or rejected without a reason | Harmless. The default is Unknown |
| 3. A rejected candidate comes back in other words | #1438, FR-014, which shows the earlier answer |
| 4. Later decisions as a candidate of their own | Harmless. Either way, the developer confirms it |
| 5. The number of decisions | #1305 |
| 6. "Listed" and "counts" | Harmless. A listed decision against a candidate adds no support |
| 7. When a suggestion is an instruction, the developer's own project rule, and a narrowed candidate | #1438, which asks the developer |
| 8. What "theirs" means in the examples | Harmless. Rule 2's table decides |

The ninth check's points are in `independent-check-9/result.md`. Two loose readings go to #1438, and saved guidance whose evidence becomes disputed or unreadable goes to #1461.
