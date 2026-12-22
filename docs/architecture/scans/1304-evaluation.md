# Evaluation scan for #1304

This is an `evaluation`, the kind of scan file written when a branch's result is research. It proposes a reusable method for collecting evidence of how a developer thinks about and solves engineering problems, from every project they authorize. The coverage rows come from the issue's scope and acceptance criteria, and they were written down before any check ran. Nothing here changes wfctl, designs shared infrastructure, or approves reading anyone's history.

## Session 2026-12-22

- Verdict: inconclusive
- Scope: a throwaway script run on made-up repositories and transcripts, the research already gathered for #1302, and three public sources read for this scan.
- Detail: the script made its own temporary folder, read nothing outside it, and isn't kept, as the issue requires.

The method works on the synthetic examples. The verdict stays inconclusive because two checks need a person: an independent review of the origin examples (row E) and the maintainer's review of the permissions and the professional boundary (rows B and G).

We recommend not building a collector yet. #1305 can use this method with throwaway scripts, and what it finds will show whether a permanent one is worth the cost.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | A source list with two local repositories, one remote, and one transcript folder gives the same scope from two working folders | Resolved (finding 1) |
| B | Each of the four permissions can be granted or refused alone, and the method stops where one is missing | Resolved on the synthetic sources (finding 2). The maintainer's review is outstanding |
| C | An agent's commit through the developer's account is unknown until the developer confirms it | Resolved, with a limit (finding 3) |
| D | Every item in scope lands in exactly one class, and unreadable or expired items are reported as gaps | Resolved, with a fourth group added (finding 4) |
| E | Each origin in the issue's table has a rule or an honest "unknown", with a synthetic example reviewed by someone who didn't write the rule | Outstanding: the rules and examples are in finding 5, and nobody else has reviewed them |
| F | A preference traces to its evidence and back, and withdrawing the evidence has a defined effect | Resolved (finding 6) |
| G | Professional and personal evidence stay apart, and the questions for an employer are named | Outstanding: finding 7 has the proposal, which waits on the maintainer's review |
| H | Copies of one decision: cherry-picks, backports, fixups, squashes, and reverts | Resolved (finding 8). The squash result comes from an earlier check, not this script |
| I | What each source can show about domain modeling, decomposition, and responsibilities, against a cosmetic convention | Resolved from published research (finding 9). It wasn't tested |
| J | How much of a history would stay unknown | Deferred: the share can't be estimated without reading a real history (finding 10) |
| K | No real history was read | Resolved (finding 11) |
| L | Whether a collector is worth building, and which architecture decisions it would need | Resolved (finding 12) |

### Findings

#### 1. The source list needs full locations

The developer keeps one private list, outside every repository and synced folder. Each source has a short ID, a kind, a full location, a side (personal or professional), and its own branches, authors, and date range.

With full locations, the script found the same 18 items from two working folders. With a relative path, the same list gave a different scope from each folder, so the method refuses relative paths.

An earlier check found a second cause. Git reads author aliases from the `.mailmap` file in whichever branch is checked out, so one commit had different authors in two worktrees. The developer lists their own addresses instead, which we chose over reading `.mailmap`.

#### 2. The four permissions are independent if access includes a temporary copy

We tried all 16 combinations on a local source and a remote one. Nothing was read without access, sent to a model without model analysis, kept without storage, or published without publication.

The first version failed on the remote source. Reading a remote repository needs a local copy, so access did nothing unless storage was granted too. We fixed this by defining the two more precisely:

| Permission | What it allows |
| --- | --- |
| Access | Read the source on this machine. For a remote source, this includes a temporary copy that's deleted when the read ends |
| Model analysis | Send the content to the named model |
| Storage | Keep a copy or excerpt after the read ends, in a named place and for a set time |
| Publication | Share counts or conclusions that the developer has approved. Personal information, private discussions, and proprietary material are never published |

The alternative was to require storage for every remote source, which would push the developer to grant more than they meant to.

**If an agent reads a source directly, its content has already gone to a model.** A source with access but no model analysis can only be read by a script that shows the agent counts and hides the content. The developer reads the details themselves. The method can't stop an agent from opening the file another way, so that protection has to come from the environment the agent runs in.

#### 3. A missing AI marker proves nothing, and a confirmation can be wrong

An agent's commit made through the developer's account, with no marker, was classed as unknown. After the developer confirmed all of 2023 for one repository, the unmarked agent commit from 2024 stayed unknown.

Two cases show the limits of confirming a whole period:

1. **A marked commit inside the confirmed period** stays AI-assisted, and the report names the conflict. The marker wins, because the developer confirmed the period and not that commit.
2. **An unmarked agent commit inside the confirmed period** was classed as human-authored, which is wrong. Nothing in Git can show this. #1305 should confirm the individual commits behind each candidate, not rely on the period alone.

Markers are often absent in practice. In [one adoption study](https://arxiv.org/pdf/2601.18345), more than 40% of projects with signs of coding agents had none on their commits. Some agents let the developer turn the marker off.

#### 4. Three classes aren't enough to account for every item

The issue has three classes: human-authored, AI-assisted, and unknown. The synthetic scope also had commits by a colleague and a bot, which fit none of them. We added a fourth group, "not the developer's", which holds those commits. It supports no claim about the developer, but the choices colleagues made are needed to recognize a project convention.

An unlisted address could also be one of the developer's own. The private report lists every unlisted address, so the developer can add any they missed.

All 18 items landed in one group each, and a separate count gave the same total:

| Group | Before confirming | After confirming 2023 for one repository |
| --- | ---: | ---: |
| Human-authored | 0 | 3 |
| AI-assisted | 8 | 8 |
| Unknown | 6 | 3 |
| Not the developer's | 4 | 4 |

The report listed three kinds of gap: an expired transcript, an unreadable one, and a shallow clone whose earlier commits were missing. Claude Code [deletes local transcripts after 30 days by default](https://code.claude.com/docs/en/data-usage), so expired sessions will be common.

#### 5. When signs disagree, the answer is unknown

The rule needs one clear sign and nothing against it. It names a candidate preference only when no sign applies, a real alternative existed, and the choice repeats in at least two other projects. The number two is our assumption.

| Synthetic example | Result |
| --- | --- |
| A written team guide requires it | Employer standard |
| Colleagues made the same choice in that period | Project convention |
| The framework's scaffolding calls for it, with no alternative | Framework requirement |
| The pattern was already there, with no alternative | Historical constraint |
| It followed a review comment | Reviewer request |
| No sign applies, and it repeats in two other projects | Candidate preference, to confirm |
| No sign applies, and it appears in one project | Unknown |
| A team guide requires it, and the developer also does it at home | Unknown, ask |
| A reviewer asked for it, and the developer had already used it elsewhere | Unknown, ask |
| An employer's unwritten standard, with no written trace | Unknown |
| A habit learned at work and carried into personal projects | Candidate preference, to confirm |

The last row matters most. The choice may now be the developer's own, or it may be habit. Only the developer can say, so the method proposes candidates and never decides.

This table shows that the rule is consistent. It doesn't show that the signs can be found reliably in a real project, which #1305 has to report.

#### 6. Withdrawing evidence can deactivate a preference

Each preference lists its evidence, and each piece of evidence names its source, commit or message, class, and permissions. The synthetic preference traced correctly in both directions.

When a source is withdrawn, the method deletes its excerpts and counts what's left:

1. **Three or more independent cases remain:** the preference stays, with the new count.
2. **Fewer than three remain:** the preference becomes inactive, and the developer is asked.
3. **The developer restates it without seeing the withdrawn evidence:** it becomes a stated preference with a new date, and no longer depends on history.

A commit ID isn't a permanent link. After a commit was reworded, a new clone no longer had the original. If storage is granted, the method keeps an excerpt beside the ID. If it isn't, the report says the evidence can't be checked again.

#### 7. Professional evidence stays on its own side by default

Professional and personal sources have separate folders, reports, and candidate lists. Cases from the two sides aren't added together to reach three, since the total alone would reveal something about the professional side. In the synthetic example, three pooled cases were only two on the larger side.

A preference found in professional work applies elsewhere only if the developer confirms two things: it's their own, and using it elsewhere breaks no company policy. The method then keeps the developer's own wording and no professional excerpt.

This conflicts with the best sign in finding 5, which is a choice repeated across projects with different rules. Comparing the two sides needs the developer to allow it for that candidate. Without that, the answer stays unknown.

The developer can't answer these for an employer:

1. Does company policy allow a personal tool to read the code?
2. Does it allow a model to receive the code, and which one?
3. Can excerpts be kept on this machine, and for how long?
4. Who owns a preference learned from the work, and can it be used elsewhere?
5. What has to happen when the developer leaves?

If any answer is missing, the source isn't read.

#### 8. Copies count once, and a reversal is new evidence

| Relationship | What the script found | How to count it |
| --- | --- | --- |
| Clean cherry-pick | Same patch ID as the original | Same decision |
| Adjusted backport | Different patch ID | Possibly the same. Ask, and don't count it twice |
| Fixup | Different patch ID, but its subject names the original | Same decision, refined |
| Revert | Different patch ID, and its message names the commit | A separate decision, linked to the first |
| Squash | Matches none of its parts, from an earlier check | Possibly the same as its parts. Ask |

A patch ID counts as certain only inside one repository, with whitespace included. We didn't use a similarity score to join commits, because no threshold separated real matches from coincidences in the earlier check.

#### 9. The best evidence of a mental model is a moment of disagreement

We found no validated way to recover a mental model from past work. History can support a hypothesis about one, which the developer confirms or rejects.

| Source | What it can support | What it can't show |
| --- | --- | --- |
| Corrections and rejections in transcripts | Why a decomposition, boundary, or name was wrong to the developer. This is the strongest source | Whether the correction fixed an error or stated a preference |
| Reviews the developer wrote | Which responsibilities and names they object to | Whether they were enforcing a team rule. An agent can also post through their account |
| Reasons written in commits, pull requests, and design records | The goal and the constraint they had in mind | Rejected alternatives. In [one small study](https://arxiv.org/pdf/2604.10345), about 15% of commits had one |
| Confirmed human-authored code | Repeated choices about names, structure, and failure handling | The reason for them |
| Accepted agent output | Nothing | Whether they preferred it |

Naming, vocabulary, and structure can show either a mental model or a cosmetic habit. We propose one test, which is our own and isn't validated: ask what would go wrong if the choice were reversed.

1. **It shows a mental model, domain distinction, or engineering decision** if the answer names a confusion, a lost distinction, or a changed responsibility. For example, `suspended` and `closed` accounts have different names because only one can be reopened.
2. **It's cosmetic** if the answer is only that it would look different, such as quote style or import order.

#### 10. The unknown share is the main risk to #1305

Before confirmation, six of the eight commits under the synthetic developer's address were unknown. That figure comes from how we built the example, and it predicts nothing about a real history.

The share depends on how much the developer can confirm. We recommend that #1305 measure it first, with counts only and before any content goes to a model. If too little is confirmed to give three independent cases, #1305 should stop and report an inconclusive result.

#### 11. No real history was read

The inputs were:

1. Four made-up sources: two local repositories, one remote served from a local folder, and one transcript folder. The other checks used four more made-up repositories: a shallow clone, a rewritten repository and its clone, and one for copied commits.
2. The #1302 research notes and the earlier prior-art checks, which also used made-up repositories.
3. Three public sources: the adoption study in finding 3, Claude Code's data usage page, and GitHub's REST API documentation.

Every path the script read was inside its temporary folder, and the made-up sources were unchanged afterward.

#### 12. Wait before building a collector

The method is small enough to run with throwaway scripts, and three questions that decide a collector's value are still open: how much history stays unknown, whether the origin signs can be found, and whether #1305 finds anything new. We recommend deciding after #1305 reports. Building one now would fix a design before we know what it has to collect.

A collector would need these decisions, which are listed here and not designed:

1. Where the developer's private source list lives, since it spans repositories.
2. Who grants, records, and withdraws each permission.
3. How an agent is kept from content it can't send to a model.
4. Where excerpts are kept, how long they last, and how they're deleted.
5. How professional and personal evidence are kept apart.
6. How a confirmation of authorship is recorded and corrected.
7. How a preference keeps its link to evidence that can disappear.
8. Whether any of this belongs in wfctl or in a separate tool.

`private-history-selection` was written for a design that reserved evaluation tasks, which this issue no longer does. Its amendment isn't approved, and this scan doesn't rely on it.
