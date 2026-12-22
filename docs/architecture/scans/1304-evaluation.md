# Evaluation scan for #1304

This is an `evaluation`, the kind of scan file written when a branch's result is research. It proposes a reusable method for collecting evidence of how a developer thinks about and solves engineering problems, from every project they authorize. Coverage rows A to L come from the issue's scope and acceptance criteria, and they were written down before any check ran. Rows M to P come from the independent review's requests, rows Q and R from the maintainer's acceptance, rows S to U from the principles the maintainer set after the first code review, and row V from the maintainer's later instructions about the two periods. They were added with those changes. Nothing here changes wfctl, designs shared infrastructure, or approves reading anyone's history.

## Session 2026-12-22

- Verdict: inconclusive
- Scope: five throwaway scripts run on made-up repositories and transcripts, an independent review, the research already gathered for #1302, and three public sources read for this scan.
- Detail: no script read a source it hadn't made itself. None is kept, as the issue requires. The second script checked the revised rules, the third checked grouped confirmation, the fourth checked an earlier version of the attribution and withdrawal rules, and the fifth checked the current version.

Two results need to stay apart:

1. **The research method is accepted.** It works on the synthetic examples, it was revised after an independent review, and the maintainer accepted it on 2026-12-22.
2. **How well it works in practice is inconclusive.** Nobody has tried it on a real history, and only #1305 can show whether it finds enough usable evidence there. The verdict above is about this one.

We recommend not building a collector yet. #1305 can use this method with throwaway scripts, and what it finds will show whether a permanent one is worth the cost.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | A source list with two local repositories, one remote, and one transcript folder gives the same scope from two working folders | Resolved (finding 1) |
| B | Each of the four permissions can be granted or refused alone, and the method stops where one is missing | Resolved on the synthetic sources, and accepted by the maintainer (finding 2) |
| C | An agent's commit through the developer's account is unknown until the developer confirms it | Resolved. Only the developer's answer about that decision counts (finding 3) |
| D | Every item in scope lands in exactly one class, and unreadable or expired items are reported as gaps | Resolved, with a group added for confirmed third parties. The current rules were checked on 15 records from five sources (finding 4) |
| E | Each origin in the issue's table has a rule or an honest "unknown", with a synthetic example reviewed by someone who didn't write the rule | Resolved: an independent reviewer read the first rules and examples, and the maintainer accepted the revised ones (finding 5) |
| F | A preference traces to its evidence and back, and withdrawing the evidence has a defined effect | Resolved (finding 6) |
| G | Professional and personal evidence stay apart, and the questions for an employer are named | Resolved: the maintainer accepted the boundary (finding 7). The questions for an employer stay open for each employer |
| H | Copies of one decision: cherry-picks, backports, fixups, squashes, and reverts | Resolved (finding 8). The squash result comes from an earlier check, not from these scripts |
| I | What each source can show about domain modeling, decomposition, and responsibilities, against a cosmetic convention | Resolved from published research (finding 9). It wasn't tested |
| J | How much of a history would stay unknown | Deferred to #1305, which owns this estimate since 2026-12-22. It can't be made without reading a real history (finding 10) |
| K | No real history was read | Resolved (finding 11) |
| L | Whether a collector is worth building, and which architecture decisions it would need | Resolved (finding 12) |
| M | Constraints are recorded apart from preferences, with counterexamples for overlapping constraints, one project, and a convention the developer started | Resolved on synthetic examples (finding 5) |
| N | A temporary copy is removed after an interruption | Resolved, with a limit: a forced kill leaves the copy until the next run (finding 2) |
| O | Withdrawing a permission has a defined effect on retained and derived evidence | Resolved for each permission (findings 2 and 6). The recount was tested for a source that's out, including its effect on decisions in other sources. Deleting the stored content wasn't |
| P | Mental-model evidence goes beyond disagreements, and the selection bias is described | Resolved by reasoning (finding 9). It wasn't tested |
| Q | Related decisions can be confirmed as a group without losing each one's own answer | Resolved on synthetic answers: complete, partial, rejected, unanswered, and conflicting (finding 3) |
| R | How this research relates to the private session reflections in #1043 | Resolved by reading #1043 (finding 13). Nothing was built or tested |
| S | Who wrote the code is recorded apart from who shaped the choice, so AI-generated code can still show the developer's confirmed judgment | Resolved on synthetic decisions (findings 3 and 5) |
| T | A wrong AI marker can be corrected with its history kept, and unresolved conflicts stay unknown | Resolved on synthetic decisions (finding 3) |
| U | The rules are the same for every kind of source, including a repository someone else owns | Resolved on synthetic sources of each kind (finding 1) |
| V | Development from before the developer used AI is analyzed first, and apart from AI-assisted development | Resolved by reasoning (finding 14). Only the count for each period was tested |

### Findings

#### 1. The source list needs full locations

The developer keeps one private list, outside every repository and synced folder. Each source has a short ID, a kind, a full location, a side (personal or professional), and its own branches, authors, and date range.

With full locations, the script found the same 18 items from two working folders. With a relative path, the same list gave a different scope from each folder, so the method refuses relative paths.

An earlier check found a second cause. Git reads author aliases from the `.mailmap` file in whichever branch is checked out, so one commit had different authors in two worktrees. The developer lists their own addresses instead, which we chose over reading `.mailmap`.

**Every source follows the same rules.** A source can be a local repository, a remote one, a review host, or a transcript folder. It can also be an external repository, meaning one that someone else owns, such as an open source project the developer contributed to. The permissions (finding 2), the developer's answers (finding 3), the groups (finding 4), the counting rule (finding 5), and the effect of a withdrawal (finding 6) don't change with the kind of source. Three things follow for an external repository:

1. It has the same four permissions, and none is granted by default. A public repository is readable by anyone, but the method still reads it only when the developer lists it and grants access.
2. Most of its commits belong to other people. Finding 4 says how a commit from an address nobody has identified is classed, and it's the same there.
3. If the repository is private, or its owner is an employer, the owner's answers in finding 7 are needed as well. That covers a client's or a friend's private repository, and any review host or transcript that holds its content.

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
| Access | Any new read, and any use of what was saved | Temporary copies. Excerpts are set aside while storage is still granted, and deleted when its time runs out | Earlier reads |
| Model analysis | Sending more content, including saved excerpts | Nothing, unless storage is withdrawn too | Content the provider already received, which follows the provider's retention rules |
| Storage | Keeping content, and any use of the source as evidence | Excerpts, notes that quote or paraphrase the content, and session transcripts the method created while reading it. The developer's original files are never changed or deleted | Copies in a backup the developer doesn't control |
| Publication | Sharing anything more | Published text the developer can still remove | Copies other people made |

Notes, counts, and candidates made from a source are derived evidence. Each one lists the sources it came from, so the method can find it when one of them is withdrawn. Finding 6 says what happens to the evidence and to the preferences that used it.

#### 3. The developer answers for each decision, about who wrote it and who shaped it

An agent's commit made through the developer's account, with no marker, was classed as unknown. In the first version, confirming all of 2023 for one repository reclassified every unmarked commit from that year as human-authored. That included an unmarked agent commit, and nothing in Git can show the mistake.

The method now uses two levels of confirmation:

1. **Confirming a period** helps find candidates. Its commits stay unknown, and they're the first ones to ask about.
2. **Confirming a decision** means the developer recognizes that specific change and answers for it. Only these answers count.

In the second script, the unmarked agent commit in the confirmed period stayed unknown, and no agent commit was counted as human-authored. A developer can still remember wrongly, so this lowers the risk without removing it. A change they can't remember stays unknown.

**A decision is recorded from code or from words.** Code is a change to a project. Words are what someone wrote about a choice, such as a correction typed to an agent, a review comment, or the reason in a commit message. The words and the code they led to are one choice, with the same alternatives, constraints, and parts. Each gets its own record, because different people can have written them, and together they count once. A choice counts if either record meets the conditions in finding 5.

**Each record has two questions, because writing something and shaping the choice are different things.** A developer can design a module and have an agent write it:

| Question | Yes means | What a yes supports |
| --- | --- | --- |
| Did you write this without an agent? | The code or the words are human-authored | For code, a claim about how the developer writes code. For words, no claim on its own |
| Did you shape this choice yourself? | The developer proposed the solution, or supplied reasoning of their own | A claim about the developer's judgment, whether they or an agent wrote it |

A yes to one question says nothing about the other.

**The record also names who played each part.** Each part can be the developer's, an agent's, a third party's, or unknown, and more than one of them can share it:

| Part | What it covers | What it can support when it's the developer's |
| --- | --- | --- |
| Who proposed the solution | The design or approach | A claim that they prefer that solution |
| Who supplied the reasoning | A reason, a comparison of alternatives, a trade-off they named, or a correction or rejection of a proposal | A claim about that reasoning, even when an agent proposed the solution |
| Who made the final decision | Approving, merging, or accepting | Nothing on its own |

For example, an agent proposes writing to a temporary file first. The developer agrees because a failed write must leave the stored data unchanged, which nobody had said yet. That supports a claim that they care about preserving stored data. It doesn't show that they prefer temporary files. If they had only said yes, it would support nothing.

These rules decide whether the developer shaped a choice:

1. **Accepting isn't shaping.** That includes picking one of an agent's options without saying why.
2. **Correcting or rejecting a proposal is shaping,** even without a reason. Without one, it supports only a claim about what they turned down.
3. **Reasoning is the developer's own only if they gave it before an agent or anyone else did in that discussion.** Repeating a reason someone already gave doesn't count.
4. **The answer is about what happened at the time.** Agreeing with the choice now, or finding a reason for it now, doesn't change who shaped it.
5. **The record says where each part comes from,** either a source or the developer's memory. If neither shows who played a part, it's unknown. A yes that doesn't say what the developer contributed counts for nothing when no source shows it either.

**The developer can correct a wrong sign of an agent.** A sign is a coauthor line, a coding agent's bot account, or, for code, a matching transcript. The session a developer typed a message in isn't a sign against that message, since they typed it. For example, a tool may add a coauthor line by default to a commit the developer wrote alone. The developer says that the sign is wrong for that decision, and the method then stops using it. The record keeps the kind of sign, the commit or session where it was found, the developer's correction, and its date, so anyone checking the evidence can see both. A correction only removes the sign. The code or words count as human-authored only if the developer also says they wrote them.

**Conflicting evidence stays unknown until the developer resolves it.** While any of these conflicts is open, the record is classed as unknown and counts toward nothing:

1. The developer says they wrote it, and a sign of an agent hasn't been corrected.
2. The developer says they wrote it, and its author is someone they identified as a third party.
3. Two answers about who wrote it disagree. That includes correcting a sign and also saying an agent wrote the code.

There can also be a conflict about who shaped the choice, when two answers disagree or a source shows that someone else first gave the part the developer claims. An agent proposing the solution doesn't conflict with the developer claiming only the reasoning. The record then counts toward nothing until the developer resolves it. Its group from finding 4 describes only who wrote it, so the group doesn't change. The developer resolves any conflict by seeing both sides and giving a new answer. The record keeps the earlier ones.

**Related decisions can be confirmed as a group.** For example, the developer can review the five decisions behind one feature together. Each decision still gets its own answer:

1. The developer is shown a list with every decision on its own line, with its commit and a short description. A group answer covers only the decisions on that list. One commit can hold several decisions, and confirming one says nothing about the others.
2. For each question, the developer can confirm, reject, or leave unknown each one, such as "all of these except the third". For the second question, the list shows what the source says they contributed, so a yes confirms that. A yes to the whole list is saved as one yes for each decision on it, and an answer about a single decision in the same reply overrides it.
3. A decision they don't answer for stays unknown, and so does one that wasn't listed.
4. An answer that disagrees with an earlier one, or with a sign of an agent, is a conflict and follows the rule above.
5. Each answer is saved with its own decision and notes that it came from a group, so one can change later without affecting the rest.

The third script checked these rules on a list of four decisions, each with a genuine alternative and no constraint. It recorded one answer for each decision, which stood for a yes or a no to both questions:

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

The fifth script kept the two questions apart. These are its results for one record with a genuine alternative and no constraint. It's code unless the row says otherwise:

| Evidence and answers | Group (finding 4) | Counts for judgment | Counts for how they write code |
| --- | --- | --- | --- |
| No sign of an agent. They wrote it, and shaped the choice | Human-authored | Yes | Yes |
| No sign of an agent. They wrote it, and weren't asked whether they shaped the choice | Human-authored | No | No |
| Marked. An agent wrote it, and they proposed the design or gave a reason of their own | AI-assisted | Yes | No |
| Marked. They only accepted what the agent proposed | AI-assisted | No | No |
| Marked. They say they shaped the choice, and a transcript shows the agent gave the proposal and the reason first | AI-assisted | No | No |
| Marked. They say they wrote it, and haven't corrected the marker | Unknown, in conflict | No | No |
| Marked, then corrected. They wrote it, and shaped the choice | Human-authored | Yes | Yes |
| Marked, then corrected. They gave no other answer | Unknown | No | No |
| No sign of an agent. They can't remember who wrote it, and they shaped the choice | Unknown | Yes | No |
| They wrote it, and gave two different answers about shaping the choice | Human-authored | No | No |
| Words: a correction they typed to an agent, which they confirm | Human-authored | Yes | No |
| Words: their review comment on a colleague's code, which they confirm | Human-authored | Yes | No |
| Marked, from an address nobody has identified. They gave no answer | Unknown, unrecognized identity | No | No |
| From their old address, which isn't listed. They wrote it, and shaped the choice | Human-authored | Yes | Yes |
| A third party's commit. They say they shaped the choice | Third party | No | No |
| A third party's commit, which they say they wrote | Unknown, in conflict | No | No |

The script also tried 62,208 combinations of code or words, author, answers, alternative, and evidence held in a different source. No open conflict counted, and nothing counted without a yes about shaping the choice. When we let words count as code on purpose, the script reported the errors.

**Only a decision with its own yes counts toward the threshold.** Finding 5 has the full counting rule. In a confirmed period with no decisions confirmed, the count was zero. When we broke the rule on purpose and let the period count, the second script counted decisions nobody had confirmed, so the check catches that mistake. A yes is needed but isn't enough. A confirmed decision that a constraint explains counted zero, and two confirmed copies of one choice counted once.

A quick yes to a long list is weaker than a considered answer, so groups should be small enough to read.

Confirming each decision still costs more than confirming a period. Fifteen candidates with three decisions each means at least 45 decisions to answer for, within the hour #1305 allows for listing sources and confirming authorship. That limit doesn't change. If the time runs out, the remaining decisions stay unknown, and #1305 reports the limitation instead of accepting weaker proof.

The order matters too. Showing the developer a commit reveals the evidence, and #1305 asks them to choose between alternatives before they see it. We recommend that #1305 work in this order:

1. Count the decisions in each group, without showing the developer any commit (finding 10).
2. Find a pattern that at least three unconfirmed decisions might support. It's still an observation (finding 5).
3. Ask the developer to choose between the alternatives, before they see the evidence.
4. Show them the decisions, and ask who wrote the code or words, who shaped the choice, and whether anything required it.
5. Apply the counting rule. The pattern becomes a candidate only if three decisions meet it.
6. Ask the second question later with a different example, as #1305 already plans.

Markers are often absent in practice. In [one adoption study](https://arxiv.org/pdf/2601.18345), more than 40% of projects with signs of coding agents had none on their commits. Some agents let the developer turn the marker off.

#### 4. An unrecognized identity isn't a third party

The issue has three classes: human-authored, AI-assisted, and unknown. Commits by a colleague, or by a bot that isn't a coding agent, such as a dependency updater, fit none of them, so the first version added a fourth group for everyone whose address wasn't on the developer's list. That was too broad, since an unlisted address can be the developer's own.

The method now separates the two:

1. **An unrecognized identity** is an address nobody has identified. The private report lists the address for the developer. Its commits stay unknown until the developer identifies the address, or says who wrote one of them. That answer settles who wrote that one record, and doesn't identify the address for the others.
2. **A confirmed third party** is a person, or a bot that isn't a coding agent, that the developer has identified as someone else. Its commits support no claim about the developer, but they can show that a practice was shared.

**The groups say who wrote the code or the words, and each record lands in the first one that fits:**

1. **Unknown, in conflict**, if the evidence about who wrote it conflicts and the developer hasn't resolved it (finding 3).
2. **Confirmed third party**, if the developer has identified the author as someone else, even when an agent helped that person.
3. **Unknown, unrecognized identity**, if nobody has identified the author's address and the developer hasn't said who wrote it, even when it has a sign of an agent.
4. **AI-assisted**, if it has a sign of an agent that the developer hasn't corrected, or the developer says an agent wrote it.
5. **Human-authored**, if the developer says they wrote it without an agent.
6. **Unknown**, for everything else. That includes a record the developer says they didn't write without saying who did.

A coding agent's own bot account isn't an unrecognized identity, since the account shows that an agent wrote it. Groups 1, 3, and 6 are all the issue's unknown class. They're listed apart because the developer can resolve a conflict or identify an address. A commit with several decisions can have one in each group, so it has no single class of its own.

A third party's commit supports no claim about the developer, even if the developer gave them the design. What the developer wrote about it, such as the design or a review comment, has its own record as words. A design they only gave out loud left nothing to count.

The fifth script sorted 15 made-up records from every kind of source, and each one landed in one group:

| Source | Human-authored | AI-assisted | Third party | Unknown, in conflict | Unknown, unrecognized identity | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First local repository | 1 | 1 | 0 | 1 | 0 | 3 |
| Second local repository | 2 | 0 | 0 | 0 | 1 | 3 |
| External remote repository | 2 | 0 | 1 | 0 | 1 | 4 |
| Review host | 1 | 0 | 1 | 0 | 0 | 2 |
| Transcript folder | 2 | 1 | 0 | 0 | 0 | 3 |
| **Total** | **8** | **2** | **2** | **1** | **2** | **15** |

None landed in the last group, unknown for any other reason. The two human-authored records from the transcript folder are messages the developer typed.

The second script checked the effect of each confirmation, before the conflict group was added. It had 11 commits, each standing for one decision, and one came from an old address of the developer's that wasn't listed. Each commit landed in one group:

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

1. The developer confirmed that they shaped the choice, and no conflict about who shaped it is open (finding 3). The record it's counted from has no open conflict about who wrote it, and isn't a third party's or an unrecognized identity's (finding 4).
2. It had a genuine alternative.
3. No constraint explains it. The method looked for the signs above, and the developer says nothing required the choice. If a sign was found, it stands until the developer says why it doesn't apply to this decision, and the record keeps both. A decision whose constraints are still unknown doesn't count.
4. It's independent. The developer faced a separate problem, and the decision neither copies nor simply follows another one.

**Each candidate says which kind of claim it makes, since the two kinds need different evidence:**

1. **Judgment** covers architectural decisions, corrections, reasoning, and preferences between alternatives. Any decision that meets the four conditions counts, whether it's recorded from code or words, and including one in AI-generated code. The claim can only be about the part the developer contributed (finding 3). For example, on three separate problems, the developer told an agent to leave stored data unchanged when a write fails.
2. **How they write code** covers what the developer does when they write it themselves. A decision counts only if it's also recorded from human-authored code. Words never count here. For example, they put the failure case first in a function.

| Level | What it needs | How it's used |
| --- | --- | --- |
| Observation | Anything below the threshold, including decisions a constraint explains | Kept with what's missing, as a question or a lead. Never counted as a preference |
| Candidate | Three decisions that each meet all four conditions, and come from human-authored code if the claim is about how they write code | The developer is asked again, with a different example (finding 3) |
| Confirmed preference | The developer's answers support it both times, as #1305 describes | Counted |

All three decisions can come from one project. Repetition across projects raises confidence, because a hidden project rule is less likely to explain it, but it isn't required. Three is a proposal, since we found no validated number. #1305 already plans to report how a looser threshold changes the result.

**A correction from an AI-assisted session can be one of the three for a claim about judgment.** The correction is recorded as words the developer wrote, and the code the agent then wrote has its own record. The developer has to confirm that they shaped the choice, and the other three conditions still apply. It can't support a claim about how they write code, since it isn't code. An earlier version ruled out every such correction, because it treated writing the code and shaping the choice as one question. The maintainer decided on 2026-12-22 that the two are separate.

We checked the counting rule on the made-up examples below. In each one, the developer confirmed that they wrote the code and shaped the choice, and each had a genuine alternative unless the row says otherwise. "None" means that the signs were checked and the developer said nothing required the choice. The last row was added after the scripts ran, and follows from condition 3:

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

Each preference lists its evidence, and each piece of evidence names its source, commit or message, group, the developer's answers, constraints, and permissions. The synthetic preference traced correctly in both directions.

**Withdrawing either reading or storage takes the whole source out of active evidence.** Active evidence is what the method can count, and can share or send to a model where those permissions allow it. The rule is the same for every kind of source:

| Withdrawn | Does the source still count? | What happens to what was saved |
| --- | --- | --- |
| Access | No | Excerpts and notes are set aside. Nobody reads them, and they aren't counted, sent to a model, or shared. They're deleted when the storage time runs out or storage is withdrawn |
| Storage | No, even if access is still granted | Excerpts, notes that quote or paraphrase the content, and session transcripts the method created while reading it are deleted. The developer's original files are never changed or deleted |
| Both | No | The same as storage |
| Model analysis | Yes, but no model can read it again | Nothing changes |
| Publication | Yes, but nothing more from it is shared | Nothing changes |

**A withdrawal can never make a decision count that didn't count before.** One source can hold evidence about a decision recorded from another. For example, a session transcript can be the only sign that an agent wrote a commit the developer says they wrote. That commit is in conflict and doesn't count. If withdrawing the transcript removed the sign, the commit would start counting with no new answer from the developer.

The method prevents this by leaving a hold on each decision that the withdrawn source was limiting. The hold says what kind of evidence it was: a sign of an agent, a constraint, a link to an earlier decision, or a sign that someone else first gave the part the developer claims. It names the source and the date, and has none of the content. The evidence keeps the effect it had, so the decision stays in the same group and period, and it still doesn't count if it didn't before. A hold can only limit a decision and never supports one. Only the developer can lift it, by giving a new answer after seeing it.

Four details apply to a source that's out:

1. **What stays.** The method keeps the source's ID, its commit IDs, the developer's answers and marker corrections, the holds, and the withdrawal date. None of these holds the source's content, and none of them counts. The developer can delete them too. Deleting a hold also takes the decision it limited out of the evidence, and that decision returns only if the developer answers for it again.
2. **Coming back.** A later run doesn't bring the source back by itself. The developer has to grant the withdrawn permission again, and content that was deleted has to be read again. The developer's earlier answers then apply again, unless they change them.
3. **Copies.** If the same decision is also in another source that's still active, it counts from that one, once, with any hold it has.
4. **Mixed transcripts.** A transcript that holds content from a withdrawn source is out too, unless that part can be separated (finding 2). It leaves holds the same way.

Never granting storage is different from withdrawing it. A source with access and no storage counts during the run that reads it. The method then keeps only the commit IDs, answers, holds, and counts, so the evidence has to be read again before anyone can check it. The same applies once an agreed storage time runs out.

A withdrawal by an employer or another owner follows the same rules, and also covers anything else they name, such as the answers, commit IDs, and holds (finding 7).

**Preferences are recounted from the active evidence.** Decisions that contradict a preference drop out with their source as well, so the report shows both counts before and after. Any wording in a preference that came from the withdrawn source is removed. Then one of these applies:

1. **Three or more decisions that count remain:** the preference keeps its level, with the new count. In the second script, four decisions dropped to three and the candidate stayed.
2. **Fewer than three remain:** it goes back to an observation and stops being used, even if the developer had confirmed it. In the same script, four decisions dropped to two.
3. **The developer restates it without seeing the withdrawn evidence:** it becomes a stated preference with a new date, and no longer depends on history.

The fifth script took each of its five sources out in turn. No decision in another source started counting. With every source in, seven decisions counted for claims about judgment. Taking out the external repository left five, and taking out any other source left six. One of the seven was recorded both in a repository and as a correction in a transcript, so it still counted once when either source was out.

Two decisions in the example depended on another source: a commit whose only sign of an agent was in a transcript, and one whose only constraint was in a review comment. When we removed the holds on purpose, withdrawing the transcripts or the review host left the count at seven, because the limited decision started counting. The script reported that error in the example and in 922 checks across the combinations. It didn't test deleting content or mixed transcripts.

The third case doesn't settle who owns a preference learned from an employer's work, which is a question for the employer (finding 7).

A commit ID isn't a permanent link. After a commit was reworded, a new clone no longer had the original. If storage is granted, the method keeps an excerpt beside the ID. If it isn't, the report says the evidence can't be checked again.

#### 7. Professional evidence stays on its own side by default

Professional and personal sources have separate folders, reports, and candidate lists. Decisions from the two sides aren't added together to reach three, since the total alone would reveal something about the professional side. In the synthetic example, three pooled decisions were only two on the larger side.

A preference found in professional work applies elsewhere only if the developer confirms two things: it's their own, and using it elsewhere breaks no company policy. The method then keeps the developer's own wording and no professional excerpt.

Keeping the sides apart no longer blocks a candidate, because one side can reach three decisions alone. It does lower confidence, since the two sides usually have different rules and a comparison would help rule out a hidden one. That comparison needs the developer to allow it for that candidate, and company policy to permit it.

The developer's permission never replaces the owner's. The owner is the employer for work done for one, and whoever owns the repository for any other private repository, such as a client's or a friend's. A client's repository goes on the professional side. The developer can't answer these for an owner:

1. Does the owner's policy allow a personal tool to read the code?
2. Does it allow a model to receive the code, and which one?
3. Can excerpts and session transcripts be kept on this machine, and for how long?
4. Who owns a preference learned from the work, and can it be used elsewhere?
5. What has to happen when the developer leaves or the owner withdraws permission, including to derived notes?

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

The share depends on how much the developer can confirm, and confirming each decision leaves more unknown than confirming a period would. We recommend that #1305 measure it twice:

1. **First, before any question or model analysis.** Count the decisions in each group from signs, addresses, and confirmed periods, and show the developer only the counts and any address nobody has identified. This gives the most that could be confirmed. If even that is too little for three independent decisions, #1305 should stop and report an inconclusive result.
2. **Last, after the developer has answered for the decisions** (finding 3). This is the share that stayed unknown, and it's the one to report.

The first count can't give the final share, since that needs answers, and asking for them shows the commits that the first question has to come before.

#### 11. No real history was read

The inputs were:

1. The first script's made-up sources: two local repositories, one remote served from a local folder, and one transcript folder. Its other checks used four more made-up repositories: a shallow clone, a rewritten repository and its clone, and one for copied commits.
2. The second script's made-up repository of 11 empty commits, and made-up decisions for the counting and withdrawal rules.
3. The third script's made-up decisions and answers, with no repository.
4. The fourth script's made-up decisions, answers, and permissions for five sources, with no repository. The fifth script used the same kinds of input.
5. The #1302 research notes and the earlier prior-art checks, which also used made-up repositories. The notes are where the small study cited in finding 9 comes from.
6. Three public sources: the adoption study in finding 3, Claude Code's data usage page, and GitHub's REST API documentation.
7. The published text of #1304, #1305, and #1043, and the independent review below.

Every source the first two scripts read was inside their temporary folders, and the other three read no files. The first script's sources were unchanged afterward, and the second script deleted its own.

#### 12. The collector waits for #1305

The method is small enough to run with throwaway scripts, and three questions that decide a collector's value are still open: how much history stays unknown, whether constraints can be found reliably, and whether #1305 finds anything new. We recommend deciding after #1305 reports. Building one now would fix a design before we know what it has to collect.

A collector would need these decisions, which are listed here and not designed:

1. Where the developer's private source list lives, since it spans repositories.
2. Who grants, records, and withdraws each permission.
3. How an agent is kept from content it can't send to a model, and from following instructions inside a source.
4. Where excerpts and temporary copies are kept, how long they last, and how they're deleted, including after an interruption.
5. How professional and personal evidence are kept apart.
6. How the developer's answers and marker corrections are recorded and changed.
7. How a preference keeps its link to evidence that can disappear.
8. Whether any of this belongs in wfctl or in a separate tool.

#1305 collects its evidence with throwaway scripts that follow this method. If it finds the method useful, a collector gets its own issue, its own design, and its own approval.

An earlier version of #1304 did design a collector. That design was removed from this branch, because the issue no longer asks for one and most of it no longer fits. Commit `aececb90` is the last one that holds it: the `private-history-selection` record, four design records, and the domain page changes. It's there to read if a later issue finds it useful. It isn't an accepted design, even though the record's status line there says `accepted`, since the maintainer never accepted its amendment.

#### 13. Reflections written at the time could reduce the guesswork

This method reconstructs decisions after the fact, so many reasons and rejected alternatives are already lost. #1043 is researching private session reflections, which are short records of a developer's questions, corrections, and decisions. If those reflections also captured reasons and rejected alternatives while the developer still had them in mind, a later analysis would have less to reconstruct.

They would have four limits:

1. **They only help from the day they start.** They can't fill gaps in older history, so #1305 can't rely on them.
2. **An agent's reflection is the agent's account.** #1043 doesn't assume that reflections are correct. A reflection could support a claim about the developer only where it quotes them or they confirm it.
3. **They could repeat the bias in finding 9.** #1043 starts from questions, corrections, and interventions. Uneventful decisions would need to be captured too.
4. **They need the same permissions as a transcript** (finding 2), and professional ones stay apart from personal ones (finding 7).

#1043 is separate research with its own goal, which is improving the questions agents ask. This is an observation for whoever works on either issue. It adds no requirement to #1043, and neither issue waits on the other.

#### 14. History from before AI is analyzed first, and on its own

A developer's history can cover two periods. In the first, they worked without AI. In the second, an agent may have proposed the design, written the code, or both. The maintainer asked on 2026-12-22 for the two to be analyzed separately, starting with the first.

**The developer says when they started using AI, for each project.** The date goes in the private source list (finding 1), and it only decides which analysis a decision belongs to:

1. **Pre-AI**, if the decision was made before the date.
2. **AI-assisted**, if it was made on or after the date. The name describes the period, not who wrote the code.
3. **Unknown**, if the project has no date. We don't assume AI was used, and we don't assume it wasn't.

If one of the developer's decisions from before the date has a sign of an agent, either the date or the sign is wrong. The report lists it, and its period is unknown until the developer says which.

**A date doesn't prove who wrote something.** A commit from the pre-AI period can still be a colleague's work, copied code, or a bot's change, and Git lets anyone set a commit's date. The questions, groups, counting rule, and permissions are the same in every period (findings 2 to 5).

**The pre-AI period is the main source for the developer's original coding practices and mental models, so it comes first.** We look there for engineering decisions, recurring practices, approaches to solving problems, and the reasoning behind them. No agent influenced those choices, so there's one less explanation to rule out. A team rule, a framework, or a colleague can still explain them. There are no agent transcripts from this period, so the reasoning has to come from commit messages, pull requests, reviews, and design records. When none of them gives a reason, it stays unknown unless the developer remembers it.

**The AI-assisted period adds to that.** It's where the three parts in finding 3 matter most, since an agent may have proposed the solution, supplied the reasoning, or both. Transcripts show the order in which things were said. That helps tell the developer's original reasoning and their evaluation of a recommendation from the agent's contribution.

**Each period is analyzed and reported on its own, and then the periods can support each other.** The report gives each period, including the unknown one, its own counts and its own share of unknown authorship. A candidate can reach three with decisions from more than one period, as long as each decision meets all four conditions by itself. The candidate lists the source and period of every decision, so a reader can see how much each period contributed:

1. If one period reaches three alone, the others corroborate it.
2. If it takes more than one period to reach three, the report says so.
3. If no decision comes from the pre-AI period, the candidate isn't described as an original practice, and an agent's influence is listed as a competing explanation.

Professional and personal decisions still aren't added together, whatever their period (finding 7).

We recommend that #1305 finish the pre-AI period before it starts on the others, within its existing effort limit. If the time runs out, the rest is reported as deferred. If too little of the pre-AI history can be confirmed, the report says that the main source was thin.

In the fifth script's example, the seven decisions that counted for judgment were four from the pre-AI period, two from the AI-assisted one, and one from an unknown period. No script tested how a date is assigned or how a candidate is described.

### #1304's acceptance criteria

| Criterion | Status | Evidence |
| --- | --- | --- |
| A source list that works from any repository | Met | Finding 1: the same 18 items from two working folders |
| Four permissions, each granted or refused alone | Met | Finding 2: all 16 combinations, including access without model analysis |
| An agent's commit in a confirmed period stays unknown until that decision is confirmed | Met | Finding 3: the second and third scripts |
| Every item lands in one class, and gaps are reported | Met | Finding 4: the 15 records from five sources and the 11 commits each reconcile, and the first script reported three kinds of gap |
| A rule or an honest "unknown" for each origin, with an example someone else reviewed | Met, with a limit | Finding 5: the independent reviewer read the first examples, and the maintainer accepted the revised ones. That revision dropped the signs and the historical example by mistake. The signs are restored from #1304, and the example from the version the reviewer read |
| A preference traces to its evidence and back, with a rule for withdrawal | Met | Finding 6 |
| Professional and personal evidence stay apart, and the employer's questions are named | Met | Finding 7, accepted by the maintainer |
| No real history was read | Met | Finding 11 |

Five gaps remain:

1. **The unknown share isn't estimated.** It needs a real history, so the maintainer moved the estimate from #1304's scope to #1305, which already has a criterion for it (finding 10).
2. **Nobody knows whether the constraint signs can be found in real projects.** The scripts were given the constraints (finding 5).
3. **The current rules were rewritten after the last independent reading.** Four AI reviewers that didn't write them read findings 1 to 6 and 10 at `421235e2`. Two of them found that a withdrawal could make a decision count, and that a correction typed to an agent could be classed in three ways. This version resolves both, along with four smaller gaps they found. When it was written, no independent reviewer had read it yet.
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
3. It read the version before the revision it asked for. The maintainer accepted the revised version on 2026-12-22, and the second script had been deleted by then.

### What the maintainer accepted

On 2026-12-22, the maintainer accepted three things:

1. The revised method, including the permissions (finding 2) and the separation of professional and personal evidence (finding 7).
2. Decision-level confirmation as the only proof of human authorship, with grouped confirmation and #1305's effort limit unchanged (finding 3). It replaces the period-wide confirmation in #1304.
3. The rules for a group answer (finding 3). It covers only the decisions on a list the developer was shown, a decision without an answer stays unknown, and conflicting answers have to be resolved before the decision counts.

The maintainer then approved another revision on 2026-12-22, after the first code review, and set these principles for it:

1. Who wrote the code is separate from the developer's judgment. AI-generated code can be evidence of decisions, corrections, reasoning, and preferences the developer explicitly confirms (findings 3 and 5).
2. The developer can correct a wrong AI marker, the record keeps the correction and where it came from, and unresolved conflicts stay unknown (finding 3).
3. Withdrawing either reading or storage takes the source out of active evidence (finding 6).
4. The rules apply the same way to every source, including external repositories (finding 1).

The maintainer then set the rules for the two periods, in two steps on the same day (findings 3 and 14):

1. Pre-AI history is the main source for the developer's original coding practices and mental models. AI-assisted history is complementary, and each is analyzed separately.
2. Evidence from different periods can corroborate a preference when each piece is attributable on its own, and its provenance is kept.
3. A project with no AI start date has an unknown period. A date alone doesn't prove authorship.
4. Acceptance alone doesn't establish a preference. The developer's own reasoning, evaluation of alternatives, corrections, and trade-offs can show judgment even when an agent made the recommendation.
5. The record keeps apart who proposed the solution, who supplied the reasoning, and who made the final decision.

The acceptance covers the research method only. The pilot, interviews, history analysis, paid runs, and the design and implementation of a collector each need their own approval. The amendment to `private-history-selection` was never approved, and the record isn't part of this change.

The threshold of three stays a proposal, and is settled when the maintainer approves #1305's analysis.
