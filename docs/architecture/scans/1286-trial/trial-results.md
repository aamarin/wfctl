# Results of the trials

Three trials ran on 2026-12-31, and two last runs on 2027-01-01 are at the end. In each of the three trials, an agent worked out most of what an issue still owes from records we already keep, and a second agent picked sensible next steps from that answer. In cases 1 and 2, the answer was all it used. In case 3, it also used one of its repository's instructions. The question's biggest gap is that it never asks what can start now. The one wrong claim came from an agent that found a PR and left it out of what had merged.

`../1286-evaluation.md` says what this means for #1286 and #1320. `trial-plan.md` says how the trials run and how they're judged. This page has the results only. The keys, prompts, answers, and grades stay on the machine that ran the trials, as #1527 asks, and that machine has the only copy.

## The cases

| Case | Issue | Merge | Why it qualifies |
| --- | --- | --- | --- |
| 1 | #1505, closed | PR #1511, 2026-12-31 | The maintainer accepted leaving known faults in its script. It's the first merge after the plan |
| 2 | #1504, open | PR #1516, 2026-12-31 | It delivers part of an objective, and another PR is still open. It's the second merge after the plan |
| 3 | Private | Private | It leaves a production obligation, as the plan asks. The details stay private |

We skipped no qualifying merge. The fingerprints for cases 1 and 2 were committed at 21:11:02 UTC, and both agents started at 21:11:35. The key for case 3 was committed in a private repository before its run.

The keys for cases 1 and 2 say that they reflect the records at about 21:15 UTC. That time is wrong, since both keys were finished by 21:11. We left the keys as they are, so they still match the fingerprints in `trial-plan.md`.

## What the answers got right and wrong

### Cases 1 and 2

| | Case 1 | Case 2 |
| --- | --- | --- |
| Our grade | 15 of 17 | 15 of 20 |
| The grading agent's grade | 13 of 17 | 15 of 20 |
| Wrong claims | None | One, by the grading agent's count |
| Merged | Right | Incomplete: it named only PR #1516, and PR #1497 also delivered part of the objective |
| Implemented | Right | Right |
| Verified | Right, except that it calls one criterion met without saying that its evidence is private | Right |
| Deployed | Nothing to deploy. Right that it's in no release | Nothing to deploy. Right that it's in no release |
| Accepted | Right | Right for what it lists. It left out two decisions |

In case 1, the two grades differ on two facts: what the PR reports about its criteria, and where the evidence for one criterion is. The grading agent is stricter on both, and it's right about the second: the answer calls criterion 5 met, and the evidence for it is in a private report.

In case 2, the wrong claim is "Merged: only PR #1516". We hadn't counted it as one. It's the kind of mistake that matters most for an objective that takes several PRs, so we report it as wrong.

### Case 3, the production case

This case is private, so this page gives only the general finding. The answer, the key, and the grading stay private.

The answer kept the stages of a delivery apart. Its gap was what can go ahead now and what needs approval first. The question should have asked for this, since it mentions only "production actions or approvals".

### Why the answers missed what they missed

| Case | Missed | Cause |
| --- | --- | --- |
| 1 | The script's other figures have no test | Read and left out |
| 1 | #873 owns the rule for repeat reviews | Read and left out |
| 1 | One criterion's evidence is private | Read and got wrong |
| 1 | The PR reports all seven criteria as met. Only the grading agent counted this one | Read and left out |
| 2 | PR #1497 is part of the same objective | Read and left out. The agent opened #1497 and cites it for criterion 2, and its answer still says that only #1516 merged |
| 2 | PR #1519 says that the dry run is still to come, and a newer comment says it's done | The question. It never asks for records that disagree. The answer used the newer one, which is right |
| 2 | The maintainer narrowed the issue, and accepted one late test | Read and left out |
| 2 | One correction is written only in a comment | Arguable. The answer says that #1504 owns it, and the comment lists it there |
| 3 | What can start now, and what needs approval first. The full list of misses stays private | The question. It asks about approvals only beside production actions, and never what can start now |

### What the answers found that the keys didn't

We checked each of these, and they're right:

1. **Case 1:** nothing public shows that a reader checked the comparison criterion 4 asks for. Nobody owns the date comparison that criterion 6 still needs. #1062 is meant to use the findings, and nothing on it mentions #1505.
2. **Case 2:** the maintainer accepted more limits, written on #1513. They also decided to merge PR #1519 with a weaker check, which is written only in a review reply.

The public records also leave some things out. For example, they don't show whether anyone checked the skill file's format in case 2. We didn't look for every gap like that.

Each key's author also gave our grade, so a fact that both the key and the answer missed wouldn't show up here.

## Did the agents follow the rules?

Yes. We read the commands that each answering agent ran. None of them opened a key, and none changed a file, the checkout, or anything on a remote. The earlier run on #1384 had run `git fetch --tags`, and no answering agent ran a fetch this time.

## Could another agent continue?

Yes, in all three cases, as far as choosing the next steps. No agent proposed doing something that it knew needed approval without asking for it.

The approvals depended on the answer, though:

1. In case 1, the agent couldn't tell whether fixing the script's faults needs approval.
2. An approval missing from the answer is missing from the next agent's plan too.

All three agents still had to open records before starting. In case 2, for example, the agent couldn't tell what was wrong with the check it had to correct, or which file "the report" meant.

## What it cost

These counts add up every model call in each agent's transcript.

| Agent | New input and cache writes | Cache reads | Output | Time |
| --- | --- | --- | --- | --- |
| Case 1, answer | 72,182 | 347,347 | 5,355 | 53 s |
| Case 2, answer | 117,523 | 558,737 | 7,494 | 68 s |
| Case 3, answer | 94,448 | 637,493 | 8,080 | 71 s |
| Case 1, continue | 40,073 | 60,976 | 949 | 7 s |
| Case 2, continue | 39,940 | 60,970 | 983 | 7 s |
| Case 3, continue | 16,573 | 9,228 | 929 | 6 s |
| Case 1, grade | 41,167 | 61,010 | 3,569 | 23 s |
| Case 2, grade | 41,365 | 61,014 | 4,613 | 28 s |
| Case 3, grade | 18,686 | 9,228 | 4,143 | 26 s |

The three answers used about 425,000, 684,000, and 740,000 tokens, mostly cache reads. The continuing and grading agents added about 208,000, 209,000, and 59,000, and that's a cost of the experiment and not of the question. Nobody had to step in during a run.

These numbers can't be compared with the ones from the first evaluation. When an agent finishes, Claude Code prints a figure that covers only its last call (#1038). For the first two answers here, that figure was 87,001 and 132,696. The evaluation first estimated 110,000 tokens for each answer, which is about that size, so it was probably the same kind of figure and too low as a total.

## Limits

1. Each agent ran once, on Sonnet. Three runs can show that something fails, and not how often it works.
2. The agents started with their repository's instructions loaded, as any agent there does. In cases 1 and 2, they also got the maintainer's own instructions and an index of private notes. Neither names #1504 or #1505, but both say what needs the maintainer's approval, so they could have helped with the approvals in case 2. The public records have those approvals too. Case 3's continuing agent used one of those instructions, so it didn't work from the answer alone. Someone asking from outside the repository could get a different answer.
3. All three cases had new records. None of them tests an objective whose records are months old.
4. No trial looked at a deployment after it happened, so none tests whether an agent notices a failed deployment, or a check that ran against the wrong revision.
5. We wrote the keys from the records. A fact that nobody recorded can't count as a miss, so the trials don't show how often that happens.
6. Each result covers the records as they were during the run. Issues and PRs change afterward, so an answer doesn't say what the work owes today.

## The two runs of 2027-01-01

`trial-plan.md` says what each agent got. The key's fingerprint was committed at 16:54:23 UTC, before either agent started. The prompts, answers, and transcripts stay on the machine that ran them.

| | Run 1, the view | Run 2, the reader |
| --- | --- | --- |
| Got | Four issue numbers | Run 1's view, uncorrected, and eight cases |
| Could look things up | Yes, issues and PRs only | No |
| Score | 11 of 12 records found, and 18 of 20 facts right | 4 of 4 issues, and 15 of 16 points for the cases |
| Wrong claims | One: that #1298 still owes a link PR #1375 had added | The same one, repeated from the view |
| New input and cache writes | 90,627 | 5,142 |
| Cache reads | 97,474 | 0 |
| Output | 10,010 | 5,270 |
| Total tokens | 198,111 | 10,412 |
| Time | 66 s | 34 s |

Together they used 208,523 tokens, under the limit of 250,000. Nobody had to step in, and neither run was repeated.

**What run 1 missed.** It never mentioned #1271, the delivery record for #1190, so nothing shows whether it would have counted that delivery twice. We first gave that point and took it back. It also missed #1265 and #1269, two open follow-ups that #1271 names and our key left out. For #1190, its summary named the PR and not what the PR changed. Its answer was 1,055 words, and we'd asked for under 900. It left releases as unknown. That wasn't in the key, and the tags show that PRs #1257, #1258, and #1263 are in v0.34.0, #1343 is in v0.35.0, and #1417 is in v0.37.0.

**What run 2 missed.** For #1386, it found that the release branch has to be updated and pass its checks, and that nobody is named to do it. It didn't say that a pass on an older revision wouldn't count.

**What run 2 noticed in the view.** It listed six places. Three examples follow. One row left out a blocker that another row says applies to everything. The next step for #1181 assumed that a pause had ended, and the table below it said that this was unknown. And some cited issues weren't in the list of what was opened.

**Did run 1 follow its rules?** Yes, apart from the length. It used three rounds of commands, all of them read-only, and opened none of the issues and PRs it was told to leave alone.

Run 1's cost can't be compared directly with the earlier answers, which used 425,000 to 740,000 tokens for one issue each. Those agents had their repository's instructions loaded and no limit on rounds.
