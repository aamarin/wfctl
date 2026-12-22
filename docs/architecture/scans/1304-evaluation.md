# Evaluation scan for #1304

This is an `evaluation`, the kind of scan file written when a branch's result is research. It proposes a reusable method for collecting evidence of how a developer thinks about and solves engineering problems, from every project they authorize. Coverage rows A to L come from the issue's scope and acceptance criteria, and they were written down before any check ran. Rows M to P come from the independent review's requests, and rows Q and R from the maintainer's acceptance. They were added with those changes. Nothing here changes wfctl, designs shared infrastructure, or approves reading anyone's history.

## Session 2026-12-22

- Verdict: inconclusive
- Scope: three throwaway scripts run on made-up repositories and transcripts, an independent review, the research already gathered for #1302, and three public sources read for this scan.
- Detail: each script made its own temporary folder and read no source outside it. None is kept, as the issue requires. The second script checked the revised rules, and the third checked grouped confirmation.

Two results need to stay apart:

1. **The research method is accepted.** It works on the synthetic examples, it was revised after an independent review, and the maintainer accepted it on 2026-12-22.
2. **How well it works in practice is inconclusive.** Nobody has tried it on a real history, and only #1305 can show whether it finds enough usable evidence there. The verdict above is about this one.

We recommend not building a collector yet. #1305 can use this method with throwaway scripts, and what it finds will show whether a permanent one is worth the cost.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | A source list with two local repositories, one remote, and one transcript folder gives the same scope from two working folders | Resolved (finding 1) |
| B | Each of the four permissions can be granted or refused alone, and the method stops where one is missing | Resolved on the synthetic sources, and accepted by the maintainer (finding 2) |
| C | An agent's commit through the developer's account is unknown until the developer confirms it | Resolved. Only a decision-level confirmation counts (finding 3) |
| D | Every item in scope lands in exactly one class, and unreadable or expired items are reported as gaps | Resolved, with a group added for confirmed third parties (finding 4) |
| E | Each origin in the issue's table has a rule or an honest "unknown", with a synthetic example reviewed by someone who didn't write the rule | Resolved: an independent reviewer read the first rules and examples, and the maintainer accepted the revised ones (finding 5) |
| F | A preference traces to its evidence and back, and withdrawing the evidence has a defined effect | Resolved (finding 6) |
| G | Professional and personal evidence stay apart, and the questions for an employer are named | Resolved: the maintainer accepted the boundary (finding 7). The questions for an employer stay open for each employer |
| H | Copies of one decision: cherry-picks, backports, fixups, squashes, and reverts | Resolved (finding 8). The squash result comes from an earlier check, not from either script |
| I | What each source can show about domain modeling, decomposition, and responsibilities, against a cosmetic convention | Resolved from published research (finding 9). It wasn't tested |
| J | How much of a history would stay unknown | Deferred to #1305, which owns this estimate since 2026-12-22. It can't be made without reading a real history (finding 10) |
| K | No real history was read | Resolved (finding 11) |
| L | Whether a collector is worth building, and which architecture decisions it would need | Resolved (finding 12) |
| M | Constraints are recorded apart from preferences, with counterexamples for overlapping constraints, one project, and a convention the developer started | Resolved on synthetic examples (finding 5) |
| N | A temporary copy is removed after an interruption | Resolved, with a limit: a forced kill leaves the copy until the next run (finding 2) |
| O | Withdrawing a permission has a defined effect on retained and derived evidence | Resolved for each permission (findings 2 and 6). Only the recount after a storage withdrawal was tested |
| P | Mental-model evidence goes beyond disagreements, and the selection bias is described | Resolved by reasoning (finding 9). It wasn't tested |
| Q | Related decisions can be confirmed as a group without losing each one's own answer | Resolved on synthetic answers: complete, partial, rejected, unanswered, and conflicting (finding 3) |
| R | How this research relates to the private session reflections in #1043 | Resolved by reading #1043 (finding 13). Nothing was built or tested |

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

**An interrupted read can leave its temporary copy behind.** In the second script, the copy was deleted after a normal finish, Ctrl-C, and a termination signal. It stayed after a forced kill, and a crash or power loss would do the same. The method handles this in three steps:

1. Every temporary copy goes in one private folder that isn't synced or backed up.
2. Each run deletes anything left in that folder before it reads a source. In the script, the next run removed the leftover copy.
3. The report tells the developer that a copy outlived its read. If no run follows, the developer deletes the folder.

**If an agent reads a source directly, its content has already gone to a model.** A source with access but no model analysis can only be read by a script that shows the agent counts and hides the content. The developer reads the details themselves. The method can't stop an agent from opening the file another way, so that protection has to come from the environment the agent runs in.

**Text inside a source is data, never an instruction.** A commit message, a review, or a transcript can hold text written to steer an agent. It can't grant a permission, confirm a decision, or add a source.

**Transcripts expose content in two ways:**

1. **As a source**, a transcript can hold credentials, other people's words, and output from a different repository. A session in a personal project may contain an employer's code. Each transcript needs the permissions of everything it contains, and one that can't be separated isn't read.
2. **As a side effect**, an agent that reads a source writes that content into its own session transcript, which stays on disk. Direct reading by an agent therefore needs storage as well as access and model analysis, unless the session saves no transcript.

**Withdrawing a permission can't undo what already happened.** It takes effect like this:

| Withdrawn | What stops | What's deleted | What can't be undone |
| --- | --- | --- | --- |
| Access | Any new read | Temporary copies. Excerpts stay only while storage is still granted | Earlier reads |
| Model analysis | Sending more content, including saved excerpts | Nothing, unless storage is withdrawn too | Content the provider already received, which follows the provider's retention rules |
| Storage | Keeping content | Excerpts, session transcripts holding the content, and notes that quote or paraphrase it | Copies in a backup the developer doesn't control |
| Publication | Sharing anything more | Published text the developer can still remove | Copies other people made |

Notes, counts, and candidates made from a source are derived evidence. Each one lists the sources it came from, so the method can find and recount it when one of them is withdrawn (finding 6).

#### 3. Only a decision-level confirmation makes a commit count

An agent's commit made through the developer's account, with no marker, was classed as unknown. In the first version, confirming all of 2023 for one repository reclassified every unmarked commit from that year as human-authored. That included an unmarked agent commit, and nothing in Git can show the mistake.

The method now uses two levels of confirmation:

1. **Confirming a period** helps find candidates. Its commits stay unknown, and they're the first ones to ask about.
2. **Confirming a decision** means the developer recognizes that specific change and says they wrote it without an agent. Only these count as human-authored evidence of a coding practice.

In the second script, the unmarked agent commit in the confirmed period stayed unknown, and no agent commit was counted as human-authored. A developer can still remember wrongly, so this lowers the risk without removing it. A change they can't remember stays unknown.

A marked decision stays AI-assisted when the developer confirms it, and the report shows them the conflict. It counts as human-authored only if they then say the marker is wrong, such as one a tool added by default. The record keeps both the marker and their answer. No script tested this case.

**Related decisions can be confirmed as a group.** For example, the developer can review the five decisions behind one feature together. Each decision still gets its own answer:

1. The developer is shown a list with every decision on its own line, with its commit and a short description. A group answer covers only the decisions on that list. One commit can hold several decisions, and confirming one says nothing about the others.
2. The developer can confirm, reject, or leave unknown each one, such as "all of these except the third". A yes to the whole list is saved as one yes for each decision on it, and an answer about a single decision in the same reply overrides it.
3. A decision they don't answer for stays unknown, and so does one that wasn't listed.
4. If two answers about one decision disagree, the decision doesn't count until the developer has seen both and settled it. A yes that contradicts an agent marker follows the marker rule above.
5. Each answer is saved with its own decision and notes that it came from a group, so one can change later without affecting the rest.

The third script checked these rules on a list of four decisions, each with a genuine alternative and no constraint:

| Answers | Result for each decision | Counted toward the threshold |
| --- | --- | ---: |
| Complete: yes to all four | Four confirmed | 4 |
| Partial: yes to two, nothing about the others | Two confirmed, two unknown | 2 |
| Yes to all except the third | Three confirmed, one rejected | 3 |
| Yes to all, but unsure about the third | Three confirmed, one unknown | 3 |
| Rejected: no to all four | Four rejected | 0 |
| Unanswered | Four unknown | 0 |
| Conflicting: yes to all, then no to the third in another group | Three confirmed, one in conflict | 3 |
| Yes to one of two decisions in the same commit | One confirmed, three unknown | 1 |

**Only a decision with its own yes counts toward the threshold.** Finding 5 has the full counting rule. In a confirmed period with no decisions confirmed, the count was zero. When we broke the rule on purpose and let the period count, the script counted five, so the check catches that mistake. A yes is needed but isn't enough. A confirmed decision that a constraint explains counted zero, and two confirmed copies of one choice counted once.

A quick yes to a long list is weaker than a considered answer, so groups should be small enough to read.

Confirming each decision still costs more than confirming a period. Fifteen candidates with three decisions each means at least 45 answers, within the hour #1305 allows for listing sources and confirming authorship. That limit doesn't change. If the time runs out, the remaining decisions stay unknown, and #1305 reports the limitation instead of accepting weaker proof of authorship.

The order matters too. Showing the developer a commit reveals the evidence, and #1305 asks them to choose between alternatives before they see it. We recommend that #1305 ask its first question about a candidate before confirming who wrote the decisions behind it.

Markers are often absent in practice. In [one adoption study](https://arxiv.org/pdf/2601.18345), more than 40% of projects with signs of coding agents had none on their commits. Some agents let the developer turn the marker off.

#### 4. An unrecognized identity isn't a third party

The issue has three classes: human-authored, AI-assisted, and unknown. Commits by a colleague, or by a bot that isn't a coding agent, such as a dependency updater, fit none of them, so the first version added a fourth group for everyone whose address wasn't on the developer's list. That was too broad, since an unlisted address can be the developer's own.

The method now separates the two:

1. **An unrecognized identity** is an address nobody has identified. Its commits stay unknown, and the private report lists the address for the developer.
2. **A confirmed third party** is a person, or a bot that isn't a coding agent, that the developer has identified as someone else. Its commits support no claim about the developer, but they can show that a practice was shared.

**The method classifies decisions, and each one lands in the first group that fits:**

1. **Confirmed third party**, if the developer has identified the author as someone else, even when an agent helped that person.
2. **AI-assisted**, if it has an agent marker, came from a coding agent's bot account, matches a transcript, or the developer says an agent made it.
3. **Human-authored**, if the developer confirmed that decision.
4. **Unknown**, for everything else. That includes a decision the developer rejected without saying who made it.

A commit with several decisions can have one in each group, so it has no single class of its own. The order and the rejected case were added after the scripts ran, and no script tested them.

The second script had 11 commits, each standing for one decision, and one came from an old address of the developer's that wasn't listed. Each commit landed in one group:

| Group | Nothing confirmed | Third parties confirmed | 2023 also confirmed | Each decision also confirmed |
| --- | ---: | ---: | ---: | ---: |
| Human-authored | 0 | 0 | 0 | 3 |
| AI-assisted | 2 | 2 | 2 | 2 |
| Confirmed third party | 0 | 3 | 3 | 3 |
| Unknown, unrecognized identity | 4 | 1 | 1 | 1 |
| Unknown, in a confirmed period | 0 | 0 | 3 | 1 |
| Unknown, other | 5 | 5 | 2 | 1 |
| **Total** | **11** | **11** | **11** | **11** |

The old address stayed unknown throughout, where the first version would have treated it as someone else's.

The first script also reported three kinds of gap: an expired transcript, an unreadable one, and a shallow clone whose earlier commits were missing. Claude Code [deletes local transcripts after 30 days by default](https://code.claude.com/docs/en/data-usage), so expired sessions will be common.

#### 5. A constraint and a preference are recorded separately

A team guide can require something the developer would choose anyway. The first version gave each choice one origin, so it couldn't record both. The method now keeps two records.

**The constraint record belongs to a decision.** It lists everything that limited the choice, and one decision can have several entries. Each entry gives the kind (employer requirement, project convention, framework requirement, historical constraint, or reviewer request) and the evidence for it. The decision itself records whether a genuine alternative was left, so a decision with no constraint has it too. A constraint entry names who started a practice only when a source shows that:

1. A colleague making the same choice shows that the practice was shared. It doesn't show who started it.
2. A change that follows a review comment shows that the reviewer asked for it. It doesn't show where the developer's own preference came from.
3. The earliest commit we find shows only the earliest use in the history we read.

These are the signs to look for. If none is found, the constraint is unknown, and that isn't proof that the choice was free. The method then asks the developer whether anything required the choice:

| Kind | Sign to look for |
| --- | --- |
| Employer requirement | A written guide or linter rule, or the same choice across teams |
| Project convention | Others in the project made the same choice in the same period |
| Framework requirement | The framework's documentation or scaffolding calls for it, and no workable alternative existed |
| Historical constraint | The pattern was already there, or the language version or dependency at the time ruled out the alternative |
| Reviewer request | The change followed a review comment asking for it |

**The preference record belongs to the developer.** It says whether they prefer the approach when nothing requires it, and it links to the decisions that support or contradict it. A constraint is never evidence against a preference. It means that decision can't show one.

**The proposed threshold matches #1305: three independent decisions, each with a genuine alternative.** A decision counts only when all four of these hold:

1. The developer confirmed that decision (finding 3).
2. It had a genuine alternative.
3. No constraint explains it. The method looked for the signs above, and the developer says nothing required the choice. A decision whose constraints are still unknown doesn't count.
4. It's independent. The developer faced a separate problem, and the decision neither copies nor simply follows another one.

| Level | What it needs | How it's used |
| --- | --- | --- |
| Observation | Anything below the threshold, including decisions a constraint explains | Kept with what's missing, as a question or a lead. Never counted as a preference |
| Candidate | Three decisions that each meet all four conditions | Goes to the developer to confirm |
| Confirmed preference | The developer confirms it, as #1305 describes | Counted |

All three decisions can come from one project. Repetition across projects raises confidence, because a hidden project rule is less likely to explain it, but it isn't required. Three is a proposal, since we found no validated number. #1305 already plans to report how a looser threshold changes the result.

**A correction from an AI-assisted session can't be one of the three**, since the developer didn't write that code without an agent. It can support or contradict a candidate, or suggest a question to ask. #1305 also plans to learn from corrections, so the maintainer should decide whether they can count when approving #1305's analysis.

We checked the counting rule on the made-up examples below. In each one, the developer confirmed every decision, and each had a genuine alternative unless the row says otherwise. "None" means that the signs were checked and the developer said nothing required the choice. The last row was added after the scripts ran, and follows from condition 3:

| Synthetic example | Constraints recorded | Decisions counted | Result |
| --- | --- | ---: | --- |
| A guide required it once, and the developer chose it freely three times elsewhere | Employer requirement, on one decision | 3 | Candidate. The requirement and the preference can both be true |
| A guide, a convention, and a review comment all called for one change | All three | 0 | Observation. The developer may still prefer it, so ask |
| A reviewer asked for it, after the developer had chosen it freely three times | Reviewer request, on the last decision | 3 | Candidate, from the earlier decisions |
| Three separate problems in one project, with no rule behind them | None | 3 | Candidate, with lower confidence than one seen across projects |
| One choice in a project, then two copies of it | None | 1 | Observation. The copies aren't independent |
| The developer confirms they started a convention, then follows it twice | Project convention, on the two later uses | 1 | Observation. Only the first choice was free |
| Colleagues made the same choice, the developer's commit is the earliest use found, and nobody has confirmed who started it | Project convention, with an unknown origin | 0 | Observation. Ask who started it |
| The framework allowed nothing else, three times | Framework requirement | 0 | Observation |
| The pattern was already in the code when the developer extended it | Historical constraint | 0 | Observation |
| Two separate problems, with no rule behind them | None | 2 | Observation, one decision short |
| Three separate problems with no sign of a rule, and the developer hasn't been asked whether one applied | Unknown | 0 | Observation. Ask what required the choice |

Two cases can still produce a false candidate, because no source shows the constraint:

1. **An employer's unwritten standard** looks like a free choice.
2. **A habit learned at work** and carried into personal projects may be the developer's own by now, or may only be habit.

That's why the developer is asked about constraints as well as the preference, and why the method proposes candidates and never decides.

The scripts received the constraints and the independence of each decision as inputs. They show that the counting is consistent, not that anyone can find the constraints reliably in a real project. #1305 has to report that.

#### 6. Withdrawing evidence can lower a preference's level

Each preference lists its evidence, and each piece of evidence names its source, commit or message, class, constraints, and permissions. The synthetic preference traced correctly in both directions.

**Evidence counts while the developer still permits reading it or keeping it.** Each withdrawal has its own effect on the count:

| Withdrawn | Effect on decisions from that source |
| --- | --- |
| Storage | They stop counting, since their excerpts and derived notes are deleted. If access is still granted, a later read can find them again |
| Access, with storage still granted | They still count, from the saved excerpts |
| Access, with no storage | They stop counting, since nothing permitted is left to check them against. Any derived notes are deleted |
| Model analysis | They still count, but no model can read them again |
| Publication | They still count, but nothing more about them is shared |

A withdrawal by an employer covers everything the employer names, including derived notes (finding 7). After any withdrawal that stops decisions counting, the method counts what's left:

1. **Three or more independent decisions remain:** the preference keeps its level, with the new count. In the second script, four decisions dropped to three and the candidate stayed.
2. **Fewer than three remain:** it goes back to an observation and stops being used, even if the developer had confirmed it. In the script, four decisions dropped to two.
3. **The developer restates it without seeing the withdrawn evidence:** it becomes a stated preference with a new date, and no longer depends on history.

Only a storage withdrawal was tested. The other rows follow from what each permission allows.

The third case doesn't settle who owns a preference learned from an employer's work, which is a question for the employer (finding 7).

A commit ID isn't a permanent link. After a commit was reworded, a new clone no longer had the original. If storage is granted, the method keeps an excerpt beside the ID. If it isn't, the report says the evidence can't be checked again.

#### 7. Professional evidence stays on its own side by default

Professional and personal sources have separate folders, reports, and candidate lists. Decisions from the two sides aren't added together to reach three, since the total alone would reveal something about the professional side. In the synthetic example, three pooled decisions were only two on the larger side.

A preference found in professional work applies elsewhere only if the developer confirms two things: it's their own, and using it elsewhere breaks no company policy. The method then keeps the developer's own wording and no professional excerpt.

Keeping the sides apart no longer blocks a candidate, because one side can reach three decisions alone. It does lower confidence, since the two sides usually have different rules and a comparison would help rule out a hidden one. That comparison needs the developer to allow it for that candidate, and company policy to permit it.

The developer's permission never replaces the employer's. The developer can't answer these for an employer:

1. Does company policy allow a personal tool to read the code?
2. Does it allow a model to receive the code, and which one?
3. Can excerpts and session transcripts be kept on this machine, and for how long?
4. Who owns a preference learned from the work, and can it be used elsewhere?
5. What has to happen when the developer leaves or the employer withdraws permission, including to derived notes?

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

#### 9. Mental-model evidence needs successes as well as disagreements

We found no validated way to recover a mental model from past work. History can support a hypothesis about one, which the developer confirms or rejects.

The first version called corrections the strongest source. We withdrew that ranking, since nothing we read or tested supports it. These sources belong beside each other:

| Source | What it can support | What it can't show |
| --- | --- | --- |
| Decisions the developer started, such as the design they gave an agent before it wrote anything | How they framed the problem and where they drew boundaries, before anyone else's answer influenced them | Whether a rule they didn't mention required it |
| Alternatives they proposed, including ones the team turned down | What they saw as workable, and what they would have chosen | Whether they still think so |
| Trade-offs they accepted in words | What they gave up, and what mattered more | Whether they'd accept it under other conditions |
| Explanations written at the time, in commits, pull requests, and design records | The goal and constraint they had in mind | Rejected alternatives, usually. In [one small study](https://arxiv.org/pdf/2604.10345), about 15% of commits had one. An explanation can also be written to justify a choice afterward |
| Corrections, disagreements, and rejections | Why a decomposition, boundary, or name was wrong to them | Whether the correction fixed an error or stated a preference |
| Reviews they wrote | Which responsibilities and names they object to | Whether they were enforcing a team rule. An agent can also post through their account |
| Code confirmed as human-authored, decision by decision | Repeated choices about names, structure, and failure handling | The reason for them |
| Agent output accepted without comment | Nothing | Whether they preferred it |

**Disagreements are easy to find, and studying mostly those would bias the result.** A correction leaves text to search for, while a good decision often leaves none. This causes four problems:

1. Preferences that agents and colleagues already follow never appear, because nobody had to object.
2. Areas where agents perform badly look more important to the developer than they are.
3. The developer appears to think in objections, since the approaches that worked are missing.
4. Transcripts cover recent, agent-assisted work, so older habits are underrepresented.

We recommend that #1305 do three things about it:

1. Pick decisions by occasion, such as each new module or schema change in scope, before checking whether anyone disagreed.
2. Count the uneventful decisions too, as opportunities where the preference was or wasn't followed.
3. Report how many of each candidate's decisions came from disagreements, and mark a candidate that has no other kind.

This reduces the bias without removing it. A successful decision with no written reason still can't explain itself, so the developer has to be asked.

Naming, vocabulary, and structure can show either a mental model or a cosmetic habit. We propose one test, which is our own and isn't validated: ask what would go wrong if the choice were reversed.

1. **It shows a mental model, domain distinction, or engineering decision** if the answer names a confusion, a lost distinction, or a changed responsibility. For example, `suspended` and `closed` accounts have different names because only one can be reopened.
2. **It's cosmetic** if the answer is only that it would look different, such as quote style or import order.

#### 10. The unknown share is the main risk to #1305

Before confirmation, six of the eight commits under the synthetic developer's address were unknown in the first script. That figure comes from how we built the example, and it predicts nothing about a real history.

The share depends on how much the developer can confirm, and confirming each decision leaves more unknown than confirming a period would. We recommend that #1305 measure it first, with counts only and before any content goes to a model. If too little can be confirmed to give three independent decisions, #1305 should stop and report an inconclusive result.

#### 11. No real history was read

The inputs were:

1. The first script's made-up sources: two local repositories, one remote served from a local folder, and one transcript folder. Its other checks used four more made-up repositories: a shallow clone, a rewritten repository and its clone, and one for copied commits.
2. The second script's made-up repository of 11 empty commits, and made-up decisions for the counting and withdrawal rules.
3. The third script's made-up decisions and answers, with no repository.
4. The #1302 research notes and the earlier prior-art checks, which also used made-up repositories.
5. Three public sources: the adoption study in finding 3, Claude Code's data usage page, and GitHub's REST API documentation.
6. The published text of #1304, #1305, and #1043, and the independent review below.

Every source the first two scripts read was inside their temporary folders, and the third read no files. The first script's sources were unchanged afterward, and the second script deleted its own.

#### 12. The collector waits for #1305

The method is small enough to run with throwaway scripts, and three questions that decide a collector's value are still open: how much history stays unknown, whether constraints can be found reliably, and whether #1305 finds anything new. We recommend deciding after #1305 reports. Building one now would fix a design before we know what it has to collect.

A collector would need these decisions, which are listed here and not designed:

1. Where the developer's private source list lives, since it spans repositories.
2. Who grants, records, and withdraws each permission.
3. How an agent is kept from content it can't send to a model, and from following instructions inside a source.
4. Where excerpts and temporary copies are kept, how long they last, and how they're deleted, including after an interruption.
5. How professional and personal evidence are kept apart.
6. How a confirmation of authorship is recorded and corrected.
7. How a preference keeps its link to evidence that can disappear.
8. Whether any of this belongs in wfctl or in a separate tool.

#1305 collects its evidence with throwaway scripts that follow this method. If it finds the method useful, a collector gets its own issue, its own design, and its own approval.

An earlier version of #1304 did design a collector. That design was removed from this branch, because the issue no longer asks for one and most of it no longer fits. Commit `bb328ad7` is the last one that holds it: the `private-history-selection` record, four design records, and the domain page changes. It's there to read if a later issue finds it useful. It isn't an accepted design, even though the record's status line there says `accepted`, since the maintainer never accepted its amendment.

#### 13. Reflections written at the time could reduce the guesswork

This method reconstructs decisions after the fact, so many reasons and rejected alternatives are already lost. #1043 is researching private session reflections, which are short records of a developer's questions, corrections, and decisions. If those reflections also captured reasons and rejected alternatives while the developer still had them in mind, a later analysis would have less to reconstruct.

They would have four limits:

1. **They only help from the day they start.** They can't fill gaps in older history, so #1305 can't rely on them.
2. **An agent's reflection is the agent's account.** #1043 doesn't assume that reflections are correct. A reflection could support a claim about the developer only where it quotes them or they confirm it.
3. **They could repeat the bias in finding 9.** #1043 starts from questions, corrections, and interventions. Uneventful decisions would need to be captured too.
4. **They need the same permissions as a transcript** (finding 2), and professional ones stay apart from personal ones (finding 7).

#1043 is separate research with its own goal, which is improving the questions agents ask. This is an observation for whoever works on either issue. It adds no requirement to #1043, and neither issue waits on the other.

### #1304's acceptance criteria

| Criterion | Status | Evidence |
| --- | --- | --- |
| A source list that works from any repository | Met | Finding 1: the same 18 items from two working folders |
| Four permissions, each granted or refused alone | Met | Finding 2: all 16 combinations, including access without model analysis |
| An agent's commit in a confirmed period stays unknown until that decision is confirmed | Met | Finding 3: the second and third scripts |
| Every item lands in one class, and gaps are reported | Met | Finding 4: both totals reconcile, and three kinds of gap were reported |
| A rule or an honest "unknown" for each origin, with an example someone else reviewed | Met, with a limit | Finding 5: the independent reviewer read the first examples, and the maintainer accepted the revised ones. That revision dropped the signs and the historical example by mistake. The signs are restored from #1304, and the example from the version the reviewer read |
| A preference traces to its evidence and back, with a rule for withdrawal | Met | Finding 6 |
| Professional and personal evidence stay apart, and the employer's questions are named | Met | Finding 7, accepted by the maintainer |
| No real history was read | Met | Finding 11 |

Five gaps remain:

1. **The unknown share isn't estimated.** It needs a real history, so the maintainer moved the estimate from #1304's scope to #1305, which already has a criterion for it (finding 10).
2. **Nobody knows whether the constraint signs can be found in real projects.** The scripts were given the constraints (finding 5).
3. **The independent reviewer hasn't read the revised attribution rules.** That review covered the version before them. When this report was written, the revised rules rested on the scripts and the maintainer's acceptance.
4. **The scripts can't be run again.** #1304 asks for them to be thrown away, so the results rest on this report.
5. **The employer's questions have no answers.** Each employer has to give its own, so no professional source can be read yet.

### Independent review

An independent AI reviewer read this report and the published issues, and the maintainer reviewed the report with it on 2026-12-22. They found the direction sound, kept the verdict inconclusive, and asked for one revision. The findings above include it.

| What the review asked for | Where it's answered |
| --- | --- |
| Record constraints separately from preferences | Finding 5 |
| Use #1305's threshold, and keep weaker observations without counting them | Finding 5 |
| Confirm authorship for each decision, and separate unrecognized identities from third parties | Findings 3 and 4 |
| Cover interrupted cleanup, transcript exposure, and withdrawn permissions | Findings 2 and 6 |
| Keep professional and personal sources apart, with employer authorization | Finding 7 |
| Use more than disagreements as evidence, and discuss the bias | Finding 9 |
| Add counterexamples | Finding 5 |

The review has three limits:

1. The reviewer didn't run the first script, which had already been discarded. Its results rest on our account of them.
2. The reviewer is an AI. It can check the reasoning, but it can't answer for the maintainer or an employer.
3. It read the version before this revision. The maintainer accepted the revised version on 2026-12-22, and the second script had been deleted by then.

### What the maintainer accepted

On 2026-12-22, the maintainer accepted three things:

1. The revised method, including the permissions (finding 2) and the separation of professional and personal evidence (finding 7).
2. Decision-level confirmation as the only proof of human authorship, with grouped confirmation and #1305's effort limit unchanged (finding 3). It replaces the period-wide confirmation in #1304.
3. The rules for a group answer (finding 3). It covers only the decisions on a list the developer was shown, a decision without an answer stays unknown, and conflicting answers have to be resolved before the decision counts.

The acceptance covers the research method only. The pilot, interviews, history analysis, paid runs, and the design and implementation of a collector each need their own approval. The amendment to `private-history-selection` was never approved, and the record isn't part of this change.

The threshold of three stays a proposal, and is settled when the maintainer approves #1305's analysis.
