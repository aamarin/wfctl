# Review evidence from #1304

This file keeps what #1304's last security review showed about where its findings came from, for the review-effectiveness work in #1062 and #1346. It adds to `measurement.md` and isn't a retrospective. The sections on security run 4 were written on 2026-12-22, before its findings were corrected. "The whole delivery as a case study" covers every round.

## Where the three material findings came from

Security run 4 read `e6b3f284`, the commit that replaced the report's scattered rules with one procedure. It found three material problems.

The maintainer was first told that this rewrite introduced all three. That was wrong. We compared the rewrite with the version before it, `0c4a0430`, by reading both and by running the same made-up cases against the wording of each one. Only the first problem came entirely from the rewrite.

| Problem | In `0c4a0430` | In `e6b3f284` | Origin |
| --- | --- | --- | --- |
| 1. An employer's public repository could be read without the employer's answers | Correct on all 13 paths. The rule said "If the repository is private, or its owner is an employer" | Wrong on 5 of 13 paths. The rule became "If someone else owns it and it's private" | Caused by the correction |
| 2. An answer could keep counting after its only source was withdrawn | Wrong for 4 of 5 kinds of answer. The answer about who shaped the choice was right, because the record said "where each part comes from" | Wrong for all 5 kinds. The rewrite dropped that sentence | Partly caused by the correction, and partly missed before |
| 3. The list of limits left out evidence that someone else wrote the record, and the developer's own no | Both cases already counted when they shouldn't. The list had 4 of the 13 kinds of limit | Both cases still counted. The list had 8 of the 13 kinds, beside a broader definition that contradicted it | Missed before. The rewrite added the contradiction |

Of the 13 paths for the first problem, 4 of the 5 wrong ones involve ownership. The fifth is the location rule, which a separate finding reported.

The two cases for the third problem:

1. **A colleague's commit.** The developer's repository has a confirmed copy of it, with a sign of an agent. In `0c4a0430`, the choice counted before and after the original was lost. In `e6b3f284`, it started counting once the original was lost.
2. **A no followed by a yes.** In both versions, deleting the no made the choice count.

## The other findings in run 4

Run 4 reported 15 findings, 12 of them distinct. The other nine were judged by reading both versions, not by running cases.

| Finding | Origin |
| --- | --- |
| The rule on full locations wasn't in step 1 | Caused by the correction. The rule existed, and the rewrite made step 1 the only authority without it |
| Two examples no longer said that the developer confirmed the message | Caused by the correction |
| "Active source" wasn't defined | Caused by the correction |
| The section on other tools named the wrong permission for an upload | New text in the same commit |
| A narrower scope was named as a loss and had no row in the table | New text in the same commit. The earlier version didn't cover a narrower scope |
| A deleted limit doesn't bring back the questions about side and period | Missed before |
| A contrary choice found before its preference exists isn't kept | Missed before |
| An owner isn't told which facts are kept without storage | Missed before |
| The limit on a claim about coding wasn't stated | Missed before |

Totals for the 12 distinct findings:

| Origin | Material | Minor | Total |
| --- | ---: | ---: | ---: |
| Caused by the correction | 1 | 3 | 4 |
| New text in the same commit | 0 | 2 | 2 |
| Partly caused, partly missed before | 1 | 0 | 1 |
| Missed before | 1 | 4 | 5 |

## Why the author's own check passed

The script that checked `e6b3f284` compared 82,944 made-up choices and found no violation. It modeled the rules as the author meant them. In the model, every answer carried its source and every limit was kept. The text said neither, so the script couldn't see the difference.

The script used for the table above reads its rules from the wording of each version, so it fails when a rule is missing from the text. It took under a second to run. It could have found problems 1 to 3 before the review, but only if someone had already thought of these paths. That part stays Unknown.

## What the code review found after the fixes

Code run 2 read `728b67e0`, the commit that corrected the three problems. Two of its four reviewers approved, and two asked for changes. They reported 13 findings, 9 of them distinct. Three are material:

| Finding | Origin |
| --- | --- |
| Someone else's private code inside the developer's own repository could be read without that owner's answers | Missed before. `728b67e0` closed the same gap for employers, transcripts, and review hosts, and left this one |
| An answer could outlive the only evidence for one choice or one part of it | Caused by `728b67e0`, which defined an active source for a whole source instead of for each choice |
| The agreed rule that an employer's repository needs approval each time wasn't in the report | Missed by every earlier round |

The targeted script passed `728b67e0` on all 41 cases and on 1,152 nested sources. Its nested sources did include a client's code in the developer's own repository, but the script looked for the words "everything it contains" and applied the rule to every source. The text limited the rule to two kinds. Reading the wording by pattern missed a limit that a reviewer saw.

## The whole delivery as a case study

This section covers all eight review rounds on #1304, for #1038, #1062, and #1102. It was written on 2026-12-22, after the last authorized round. The last four defects below are still in the report, since the maintainer asked for findings to be recorded and not fixed.

The reviews found 25 distinct material defects. Corrections caused at least 13 of them, and the last two rounds still found four. More rounds of the same kind weren't making the report converge.

A defect counts as material here if a reviewer rated it medium or blocker and it held up, or if we judged that it broke one of the maintainer's rules. Three were rated only as warnings: 6, 7, and 21. One medium finding in security run 1 and one blocker in code run 3 were rejected. Two others were judged minor: the location rule from security run 4, and the temporary copy from code run 3.

### Each material defect

"Introduced" is the first version of the report that had the defect. "By" a version means that it was there at the latest, and we didn't look further back.

| # | Defect | Introduced | Found by | Could an earlier review have found it? |
| ---: | --- | --- | --- | --- |
| 1 | Only a storage withdrawal had a defined effect | `ed63c0ad`, a revision | Security 1 | No, this was the first group review |
| 2 | An unknown constraint counted as a free choice | `ed63c0ad`, a revision | Security 1 | No |
| 3 | The counting rule left out confirming who wrote the code | By `bdb9cf39` | Security 1 | No |
| 4 | Evidence groups overlapped, and rejected decisions had none | By `bdb9cf39` | Security 1 | No |
| 5 | An example with an unknown origin didn't show why | By `bdb9cf39` | Security 1 | No |
| 6 | A corrected marker had two different results | `cf95a2d1`, a correction | Code 1 | No, code 1 was the first to read it |
| 7 | A storage withdrawal contradicted the rule on what counts | `cf95a2d1`, a correction | Code 1 | No |
| 8 | A marked commit from an unknown address had two groups | `cf95a2d1`, a correction | Security 2 | Yes, code 1 |
| 9 | Withdrawing one source could make a decision in another count | By `cf95a2d1` | Security 2 | Yes, code 1 |
| 10 | A correction typed to an agent could be classed three ways | `421235e2`, a correction | Security 2 | No |
| 11 | Free-text answers kept a source's content after storage was withdrawn | `0c4a0430`, a correction | Security 3 | No |
| 12 | A conflict blocked the choice in one rule and one record in another | `0c4a0430`, a correction | Security 3 | No |
| 13 | Picking another listed option was both shaping and accepting | `0c4a0430`, a correction | Security 3 | No |
| 14 | Evidence that expired could make a blocked decision count | By `421235e2` | Security 3 | Yes, security 2, which raised the same problem for withdrawals |
| 15 | A message typed to an agent could be pre-AI evidence | `6321d8ec` and `0c4a0430`, for a new requirement | Security 3 | No |
| 16 | An employer's public repository didn't need the employer's answers | `e6b3f284`, a correction | Security 4 | No |
| 17 | An answer could outlive its only source | Partly older, and partly `e6b3f284` | Security 4 | Yes, security 3, for the older part |
| 18 | The list of limits left out other writers and the developer's own no | By `0c4a0430` | Security 4 | Yes, security 3 |
| 19 | A client's private code in the developer's own repository didn't need the client's answers | By `0c4a0430` | Code 2 | Yes, security 3 and 4 |
| 20 | An excerpt kept for one choice supported another | `728b67e0`, a correction | Code 2 | No |
| 21 | The rule on approving each run for an employer was missing | Never in the report, and in the agreed scope since 05:37 on 2026-12-22 | Code 2 | Yes, any round that compared the report with the scope |
| 22 | A coding claim can count when only the commit message survives | `e6b3f284`, a correction | Code 3 | Yes, security 4, code 2, and security 5 |
| 23 | A sign of an agent can make a choice count after its source is withdrawn | `e6b3f284`, a correction | Code 3 | Yes, security 4, code 2, and security 5 |
| 24 | Code written with a human colleague counts as the developer's own | `149cfc0a`, a correction | Security 5 | No |
| 25 | Private code found partway through a read is kept without permission | `149cfc0a`, a correction | Security 5 | No |

Origins:

| Origin | Defects | Count |
| --- | --- | ---: |
| Text written before the first group review | 1 - 5 | 5 |
| Caused by a correction after a group review | 6 - 8, 10 - 13, 16, 20, 22 - 25 | 13 |
| Partly caused by a correction | 17 | 1 |
| New text for a new requirement | 15 | 1 |
| Older text or a missing rule that earlier rounds missed | 9, 14, 18, 19, 21 | 5 |
| **Total** | | **25** |

An earlier round could have found 9 of the 25: 8, 9, 14, 17 - 19, and 21 - 23. "Could have" means that the round read a version with the defect. It doesn't show that a careful reviewer would have noticed it.

### What each round cost and found

| Round | Reviewers | New material defects | Claude output tokens | Codex tokens, as Codex reports them | Time |
| --- | --- | ---: | ---: | ---: | ---: |
| Security 1 | 2 Claude, 2 Codex | 5 | 25,273 | Unknown | 3m 43s |
| Code 1 | 1 Claude | 2 | 10,672 | None | 2m 02s |
| Security 2 | 2 Claude, 2 Codex | 3 | 25,528 | 182,632 | 2m 43s |
| Security 3 | 2 Claude, 2 Codex | 5 | 28,102 | 160,571 | 2m 27s |
| Security 4 | 2 Claude, 2 Codex | 3 | 42,399 | 136,589 | 4m 00s |
| Code 2 | 2 Claude, 2 Codex | 3 | 37,718 | 128,249 | 3m 50s |
| Security 5 | 2 Claude, 2 Codex | 2 | 38,242 | 165,212 | 3m 51s |
| Code 3 | 2 Claude, 2 Codex | 2 | 37,605 | 132,411 | 3m 08s |
| **Total** | | **25** | **245,539** | **905,664, without security 1** | **25m 44s** |

The two token columns can't be added together. Codex prints one total for each session and doesn't say what it covers, while wfctl counts Claude's output only.

The rounds are the smaller part of Claude's cost. When code run 3 ended, `wfctl measure` attributed 293,697 output tokens to the review stage and 218,422 to corrections, out of 1,137,896 for the delivery. Most of that split is inferred from timing.

### What the pattern shows

1. **Each of the six corrections after a group review introduced at least one material defect.** The last one changed "a coauthor line" to a coauthor line that names an agent, which was a minor wording fix. It removed the only rule that caught a human coauthor.
2. **The author's scripts passed on versions that had material defects.** They checked the cases the author had thought of. The last one passed 25 cases and 13,320 combinations on a version with four material defects.
3. **Reviewers disagreed about the same text.** In security run 5, two reviewers approved the version, and two found that private code could be kept without permission. In code run 3, both Claude reviewers found the same three blockers, and neither Codex reviewer reported them.
4. **Codex reviewers found 1 of the 25 defects, number 5.** Their other recorded findings were minor or rejected. This is one delivery of one document, so it doesn't show how Codex does on code.
5. **Prose may be the wrong form for these rules.** In many of the defects, two rules give different results for one case. A reader has to notice that, while a small executable model with each case written as a test would fail. Nobody has tried that here, so it's a proposal for #1305.

## What isn't known

1. The cost of each finding in tokens or time. wfctl records the cost of a run, not of a finding.
2. Whether focused verification alone would have found the same problems.
3. What security run 1 cost on Codex, and how Codex's totals compare with wfctl's figures.
4. How many material defects are left, since the last round was still finding them.
5. The maintainer's active effort. wfctl reports waiting time, which is only an upper bound.
