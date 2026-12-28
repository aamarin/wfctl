# The evidence procedure

The text at `b2cd1f10`. Only the eight steps are rules. The rest is what the steps refer to.

### The procedure for the first evaluation (corrected, not yet approved)

**Don't use this procedure on a real history until the maintainer approves it.** It covers #1305's first evaluation: the developer's personal projects, in one run. The maintainer chose that scope on 2026-12-28. "What the first evaluation leaves out" lists the sources and features that wait for a later one, and what the reusable skill is still meant to do.

These are the only rules for permissions, attribution, counting, and loss of evidence. The findings explain and test #1304's method, which covers more kinds of sources. Where a finding seems to differ, this section applies.

**The default is Unknown.** Evidence that's missing, contradictory, or not covered here is Unknown. Unknown counts toward nothing until the developer answers.

**When there's doubt, evidence is left out.** The method needs enough reliable evidence, and it doesn't need all of it. It never saves part of a source, and it never saves part of a run after something is lost. That's why losing evidence during a run can't strengthen a conclusion. A new run can still miss a warning that an earlier one saw (known limit 24).

#### Step 1. List the sources and check the permissions

A source is one entry on the developer's list. It's either a personal project's repository, or that project's pull requests with their review comments. The developer lists each one with its full location (finding 1), and a relative path is refused. A repository is always one source, so listing only some of its folders isn't possible.

**The developer answers for every source at the start of each run.** A source is read only if all four are true:

1. **It's the developer's own project.** No client or employer owns any of it or has a claim to it, even if it's public. It has never held their material, including in a deleted file or an old branch.
2. **Everyone whose work is in it is covered.** Either the project is public, nobody else contributed, or every other contributor agreed to the reading, the named model, and the temporary copy. A published open-source library copied into the project isn't a contribution.
3. **It's a repository or its pull requests.** Agent transcripts are refused, and so is anything kept from an earlier run.
4. **The developer grants the whole permission.** It covers reading the source, sending it to the named model, keeping a temporary copy until the run ends, and keeping the report and the personalized skill afterward.

If any answer is no, missing, or "not sure", the whole source is left out. A project and its forks and copies go on or off the list together. Nothing in the permission allows publishing. Only counts and a verdict can be published, once the developer approves them.

**Nothing reaches a model until these steps are done, in this order:**

1. A script copies each source into the run's private folder, at a fixed commit. If a source can't be copied, it comes off the list. From then on, the run reads only its own copies.
2. A script lists every author address, folder, and file name in the history, along with third-party license headers and text that looks like a secret. The developer checks the list for anything that isn't theirs to share. If they find any, the run is discarded (step 8), and a new one can start without that source.
3. Data files, environment files, database dumps, and binaries are left out of what the model gets.
4. A script counts the commits that could qualify, by project and period (step 6). If there are too few, the maintainer can add AI-assisted commits or another source, which goes through the same steps. Otherwise, the run stops.
5. The developer sees what would be sent, and approves it.

Public projects come first. Private ones are added only if the public ones don't have enough history.

**Everything the run makes stays in its private folder.** The folder isn't synced or backed up, and the report names it. It holds the copies, the agent's own session records, and every note and answer. If an agent's session records can't be kept there, the run doesn't start.

Text inside a source is data. It can't grant a permission, answer for the developer, or add a source.

#### Step 2. List the choices and their records

A **choice** is one decision about one problem, and the findings use both words for it. A **record** is a place where it shows up: code, or words such as a commit message or a review comment. One commit can hold several choices, and one choice can have several records.

1. Who wrote it belongs to each record (step 3).
2. Everything else belongs to the choice, so it's the same for all its records (steps 4 to 6). Whether a record shows the choice is judged for each record (step 7).
3. A confirmed copy, such as a clean cherry-pick, is the same record in another place, so a sign of an agent, another author, or an answer about one copy applies to all of them. A possible copy counts toward nothing until the developer says which it is (finding 8).
4. The code and the message of one commit are two records. So is a review comment the developer wrote about a colleague's code: the comment is the developer's record, and the code isn't. For example, a comment asking a colleague to handle the failure case first can support a claim about the developer's judgment, and never one about how they write code.

**How the developer answers.** They can answer for one choice or for a list. A list shows each choice on its own line, with its commit, a short description, and what the source says they contributed. For a shared commit (step 3), the line leaves out the contribution, since only the developer can say what it was. An answer covers only the choices on the list, and each one can be confirmed, rejected, or left unknown. A choice without an answer stays Unknown. Confirming a whole period, such as "I used no AI here before March 2024", only says which choices to ask about first.

#### Step 3. Decide who wrote each record

The developer is asked "Did you write all of this yourself, without an agent or another person?" The question names other people because a contributor's pull request can be squashed into a commit that names only the developer. If the answer isn't yes, they say who else worked on it:

| What the developer says | How the commit is treated |
| --- | --- |
| Another person wrote part of it, or may have | As a shared commit |
| Another person wrote all of it | As a third party's |
| An agent wrote any of it, and nobody else did | As AI-assisted |
| They don't know, or don't answer | Nothing is added to what the commit shows |

A sign of an agent is a coauthor line that names one, a coding agent's bot account, or a line-level note from a tool such as Git AI. A coauthor line belongs to the whole commit, so one that names an agent is a sign on both the code and the message.

**A commit counts in full only if the developer is its only human author.** A commit names a person in its author field or on a coauthor line. An address names the developer only if they've said it's theirs. An agent isn't a person, so a line that names one is only a sign.

| Who wrote the commit | What can count |
| --- | --- |
| It names the developer and no other person, and the developer hasn't said that someone else wrote or may have written part of it | All of it |
| It's **shared**: it names the developer and another person, or it names only the developer, and they say someone else wrote or may have written part of it | Only the part the developer names |
| It doesn't name the developer. That includes a commit that names only an agent | Nothing |

If nobody has identified an address, it counts as another person when the commit also names the developer. When the commit names nobody else, the developer is asked whether the address is theirs. Saying that they wrote the commit means it is, for that commit only.

These rules cover the commit's code and its message. A review comment isn't part of the commit. The developer's own comment on a colleague's commit can still support a claim about judgment.

**In a shared commit, the developer is asked which part they wrote themselves without an agent,** such as two of the functions, or the message.

1. The part they name goes through the groups below as a record of its own, with the developer as its only human author. Any sign that an agent worked on the commit counts against it, whichever lines the sign is about.
2. Everything else in the commit stays Unknown and counts toward nothing.
3. An answer that leaves no part of the commit for the other person, such as "all of it", names nothing. That holds even if the developer says the other person is named by mistake.
4. Only the developer's answer decides this. The method never works out who wrote what, whether from `git blame`, line history, or coding style, and it doesn't suggest an answer.

Many shared commits will stay Unknown, and that's fine.

Each record goes in the first group that fits:

1. **Unknown, shared authorship**, if it's from a shared commit and isn't the part the developer named. A sign of an agent doesn't change that, and neither does the developer saying that an agent wrote it.
2. **Unknown, in conflict**, if the evidence names different writers and the developer hasn't settled it. That's two answers that disagree, "I wrote it" beside a sign of an agent, or the developer saying that they or their agent wrote a commit that doesn't name them.
3. **Third party**, if the commit doesn't name the developer and the author is identified, or the developer says someone else wrote all of it. A commit that doesn't name the developer stays here after a conflict is settled, whatever the answer was.
4. **Unknown, unrecognized identity**, if nobody has identified the author's address and the developer hasn't said who wrote it.
5. **AI-assisted**, if it has a sign of an agent, or the developer says an agent wrote any of it.
6. **Human-authored**, if the developer says they wrote all of it themselves.
7. **Unknown**, for everything else.

The developer settles a conflict by seeing both sides and giving a new answer, which then decides the group. That's also how they correct a wrong sign of an agent. The report says that the answer changed and what kind of sign it was about.

#### Step 4. Decide who shaped the choice

The developer is asked "Did you shape this choice yourself?" once for each choice, and what they contributed. The record names who proposed the solution, who supplied the reasoning, and who made the final decision. Each can be the developer, an agent, a third party, several of them, or unknown.

| What the developer did at the time | What it supports |
| --- | --- |
| Proposed the solution | A claim that they prefer that solution |
| Gave a reason, compared alternatives, or named a trade-off, before anyone else in that discussion did | A claim about that reasoning, even if an agent proposed the solution |
| Corrected a proposal, or turned down what was recommended. That includes picking another option from the same list | With a reason of their own, a claim about that reasoning. Without one, only a claim about what they turned down |
| Approved, merged, agreed to a reason or trade-off someone else gave, or picked from a list where nothing was recommended, with no reason of their own | Nothing |

If two answers disagree, or a source shows that someone else gave that part first, the whole choice is in conflict and counts toward nothing, whichever record the evidence is in. The developer settles it as in step 3. Agreeing with a choice now doesn't change who shaped it then. A yes that doesn't say what they contributed counts for nothing.

#### Step 5. Look for another explanation

1. **Alternatives.** The choice needs a genuine one.
2. **Constraints.** The method looks for the signs in finding 5 and asks the developer whether anything required the choice. If a sign is found, it stands until the developer says why it doesn't apply. If they haven't answered, the constraints are unknown.
3. **Independence.** The choice answers a separate problem and doesn't simply follow an earlier one.

#### Step 6. Give the choice one period

The developer gives the date they started using AI on each project. The date sorts choices into periods and proves nothing about who wrote them.

1. **Pre-AI**, if every record is from before the date and none has a sign of an agent.
2. **AI-assisted**, if every record is from on or after the date. The name describes the period, not who wrote the code.
3. **Unknown** otherwise. That covers a project with no date, records from both sides of it, and an earlier record with a sign of an agent. The report lists the last two for the developer.

**The run covers commits from before the date.** Later commits come in only if the maintainer adds them before anything is sent to a model (step 1), and the report keeps the periods apart. It also says which commits it didn't read, since a later one could contradict a preference.

#### Step 7. Count

A choice counts toward a claim about **judgment** when all three hold:

1. The developer shaped it, and no conflict about that is open (step 4). The claim is only about the part they contributed.
2. It passes step 5.
3. It has a record that's human-authored or AI-assisted, and that same record shows the choice.

It counts toward a claim about **how the developer writes code** only if the first two hold, and one record is code, is human-authored, and shows the choice itself. A message that describes the code can't stand in for it.

**In a shared commit, the record is only the part the developer named.** That part has to show the choice, for both kinds of claim, and the claim covers nothing else in the commit.

For a choice that meets the first two conditions, this table gives the result for each record. The choice counts if any of its records does:

| Who wrote the record | The record shows the choice | What it is | Judgment | Coding |
| --- | --- | --- | --- | --- |
| Human-authored | Yes | Code | Yes | Yes |
| Human-authored | Yes | Words | Yes | No |
| AI-assisted | Yes | Code or words | Yes | No |
| Third party, or any Unknown group | Yes or no | Code or words | No | No |
| Any group | No | Code or words | No | No |

For a shared commit, the next table says what the developer's answer can support. It assumes that the choice meets the first two conditions and that nothing shows an agent:

| What the developer says they wrote themselves, without an agent | It shows the choice | Judgment | Coding |
| --- | --- | --- | --- |
| Nothing, or no answer | Yes or no | No | No |
| Everything in the commit | Yes or no | No | No |
| Code they point out | Yes | Yes | Yes |
| Code they point out | No | No | No |
| The message | Yes | Yes | No |
| The message | No | No | No |

However many records it has, a choice counts once.

| Level | What it needs |
| --- | --- |
| Observation | Anything less than a candidate. It's a question or a lead, never a preference |
| Candidate | Three choices that count |
| Confirmed preference | A candidate the developer confirms once, explicitly, with the date recorded |

The three can come from more than one period. Each candidate lists the source and period of every choice, and every choice that contradicts it. If one period reaches three alone, the others corroborate it, and if none does, the report says so. A candidate with no pre-AI choice isn't described as an original practice, and an agent's influence is listed as a competing explanation.

#### Step 8. End the run

**A run is one sitting.** It starts when the first source is copied. It ends when it finishes or when it's discarded, and nothing in between is saved for another day.

**When a run finishes, the temporary evidence is deleted automatically.** The developer approves the report and the personalized skill, and the deletion follows with nothing for them to run. The run has finished only once the deletion succeeds. Until then, the report and the skill can't be used.

| | What it is | When it's deleted |
| --- | --- | --- |
| **Temporary evidence** | The source copies, the material prepared for the model, the agent's session records, excerpts, notes, drafts, and the developer's answers | Automatically, when the run ends |
| **Kept on purpose** | The report and the personalized skill | When the developer deletes them, or when something in the table below discards them |

1. **The personalized skill stays because it's the result.** It holds only the rules the developer approved. Its examples are made up, not copied from a source. Since it holds no source text, using it with another model needs no new permission.
2. **The report stays so that the developer can check where a rule came from.** For each candidate, it has the project, the commit IDs and dates, the choice in plain words, the evidence against it, and what the developer decided. It also has the counts and the limits. It holds no copied code, message, or comment, and no other person's name. A reason the developer gave during the run can stay in their own words.

The evidence can go because the original repositories are still there, and the developer can open a commit from its ID. If a repository disappears later, its rules can't be checked again.

**Any loss discards the whole run.** The method doesn't work out what would be left. This table says what happens:

| What happens | During the run | After it has finished |
| --- | --- | --- |
| Private content turns up that nobody permitted | Everything from the run is deleted | The report and the skill are deleted |
| Client or employer material turns up | Everything from the run is deleted | The report and the skill are deleted |
| A permission ends or is withdrawn, for any source | Everything from the run is deleted | The report and the skill are deleted |
| The developer or a contributor asks for any of the evidence to be deleted | Everything from the run is deleted | The report and the skill are deleted |
| The run's own copy of a source can't be read | Everything from the run is deleted | Nothing changes |
| The developer stops the run, or closes the terminal | Everything from the run is deleted | Nothing changes |
| A crash, a forced kill, or a power loss | The next start deletes everything from the run before it does anything else | Nothing changes |
| The original project changes or disappears | Nothing changes | Nothing changes |

"Everything from the run" is its whole private folder, including a draft report or skill. The developer's original files are never changed. Only the date and the kind of reason are kept, so that a later report can say how many runs were discarded.

**During a run, the deletion happens by itself,** as soon as the run notices the loss or the developer reports it. Pressing Ctrl-C also stops the run and deletes everything. After a run has finished, no program is running that could notice. The developer reports the problem with one command, which does three things:

1. It deletes the report and the skill.
2. It lists what can't be undone: what the model provider received, sessions that loaded the skill, code written with it, copies made elsewhere, and backups.
3. It reminds the developer to correct what was published. The public scan gets a dated note that the run was discarded and that its verdict no longer stands.

For that to work, both files stay in the run's folder. An agent uses the skill by its path, and nobody copies it into a skills folder or a repository.

**A crash is the one exception to cleaning up at once.** Nothing can run after a crash, a forced kill, or a power loss, so the next start does the cleanup. Before it does anything else, it ends anything still running from the earlier run, deletes everything that run left, and tells the developer. That includes a report or a skill whose run hadn't finished. If nobody starts another run, the content stays on the machine until the developer deletes the folder. There's no scheduled cleanup.

**If a deletion fails, everything stops.** The developer is told, nothing from the run is used, and no other run starts until the deletion succeeds.

**A new run starts from nothing.** It uses no evidence, answer, or list from the one before. At most one restart is allowed, and the maintainer approves its source list. The report says that it was a second attempt and why the first one was discarded. A run that stopped before anything was sent to a model doesn't use up the restart, since it showed the developer no result. The report still counts it. No program enforces the limit, so the maintainer checks it when they approve a source list.

After a run is discarded, the developer can still write down a preference in their own words, as long as it doesn't describe the lost content. It's then a stated preference, and it doesn't count as a result of the evaluation.

### What the first evaluation leaves out

**The reusable skill's goal doesn't change.** #1302 is meant to learn a developer's engineering preferences from any history they're allowed to share, including professional work, and to keep that knowledge up to date. The rules above limit what the first evaluation may read. They don't say that the rest is impossible or unwanted.

These wait for a later evaluation:

1. Client and employer sources, and keeping professional evidence apart from personal.
2. Agent transcripts.
3. More than one run, including updates and remembered rejections.
4. Removing one source, rule, or fact while keeping the rest.
5. Permission for part of a repository.
6. Stored excerpts that stand in for a lost source.
7. Scheduled cleanup, a collector, installing the skill, and other developers.

We're building nothing for them now, including settings, unused fields, or commands. Each one comes back only if the first evaluation shows that it's worth its rules, and it then needs its own corrections, independent check, and approval.

### What protects private content before a model reads it

**The protection depends mostly on the developer knowing what's in each source.** A script can point at likely problems, but nothing in the procedure decides whether a text is private. The maintainer acknowledged the risk that leaves on 2026-12-28, and hasn't accepted it for a real history.

| Safeguard | What it prevents | What it can't detect |
| --- | --- | --- |
| Only the developer's own projects are read, and they answer for each one at the start of the run | Reading a client's, an employer's, or a stranger's project | A wrong or forgotten answer, such as a client's module the developer forgot they pasted in |
| Agent transcripts are refused | Reading the place where content from other projects is most likely to be | The same content in a commit or a review comment |
| Every contributor to a private project agrees first | Using their work in a way they didn't agree to | A contributor nobody listed, or one who agreed to share something that wasn't theirs |
| Public projects come first | Sending private content when public history is enough | Private content that someone published by mistake |
| A script lists addresses, folders, file names, license headers, and likely secrets, and leaves out data files | Missing something marked, such as a client's name in a folder | Anything with no mark |
| The developer approves what's sent | Sending something they would recognize | Anything they don't notice in a long list |
| The run stops and deletes everything when private content turns up | Keeping it, or using it again | Content nobody recognizes. It also acts after the read, so a model may already have received the content |

The script in the fifth row hasn't been built. #1438 is designing it, and #1305 can't start without it.

These kinds of content can pass every safeguard:

1. Private code pasted into the developer's own project with nothing marking it, including a whole file they forgot about.
2. A description of someone else's private work in the developer's own words.
3. Personal information in ordinary text.

**Three risks are left, and each needs the maintainer's decision before real use:**

| Risk | What reduces it | Where it stands |
| --- | --- | --- |
| 1. A model provider receives private content that nobody recognized. It can't be taken back | The safeguards above. A run that reads only public projects has much less to expose | Acknowledged, not accepted |
| 2. Private content that nobody notices shapes a rule in the skill, or a published count or verdict | The developer reads each candidate's evidence before confirming it, and neither file holds copied text | Not decided |
| 3. After a crash or a failed deletion, content stays on the machine until someone starts another run or fixes the problem | The next start's cleanup, and a private folder that isn't synced | The maintainer allowed the crash exception on 2026-12-28 and asked for this risk to be documented |

An earlier version had a fourth risk, which was content whose storage time ran out between runs. That can't happen now, because temporary evidence is deleted when the run ends.

## Findings the steps refer to

#### 1. The source list needs full locations

The developer keeps one private list, outside every repository and synced folder. Each source has a short ID, a kind, a full location, a side (personal or professional), and its own branches, authors, date range, and AI start date. A source can be a local repository, a remote one, a review host, a transcript folder, or an external repository, meaning one that someone else owns.

With full locations, the script found the same 18 items from two working folders. With a relative path, the same list gave a different scope from each folder, so the method refuses relative paths.

An earlier check found a second cause. Git reads author aliases from the `.mailmap` file in whichever branch is checked out, so one commit had different authors in two worktrees. The developer lists their own addresses instead, which we chose over reading `.mailmap`.

An external repository needs no rules of its own. A public one is readable by anyone, but the method still reads it only when the developer lists it and grants access, and step 1 says when its owner has to answer too. Most of its commits belong to other people, and step 3 already sorts those.

#### 5. A constraint and a preference are recorded separately

A team guide can require something the developer would choose anyway. The first version gave each choice one origin, so it couldn't record both. The method now keeps two records.

**The constraint record belongs to a decision.** It lists everything that limited the choice, and one decision can have several entries. Each entry gives the kind and the evidence for it. These are the signs to look for:

| Kind | Sign to look for |
| --- | --- |
| Employer requirement | A written guide or linter rule, or the same choice across teams |
| Project convention | Others in the project made the same choice in the same period |
| Framework requirement | The framework's documentation or scaffolding calls for it, and no workable alternative existed |
| Historical constraint | The pattern was already there, or the language version or dependency at the time ruled out the alternative |
| Reviewer request | The change followed a review comment asking for it |

Finding no sign isn't proof that the choice was free, which is why step 5 also asks the developer. A constraint entry names who started a practice only when a source shows that:

1. A colleague making the same choice shows that the practice was shared. It doesn't show who started it.
2. A change that follows a review comment shows that the reviewer asked for it. It doesn't show where the developer's own preference came from.
3. The earliest commit we find shows only the earliest use in the history we read.

**The preference record belongs to the developer.** It says whether they prefer the approach when nothing requires it, and it links to the decisions that support or contradict it. A constraint is never evidence against a preference. It means that decision can't show one.

**Judgment and coding practice are separate claims.** For example, on three separate problems, the developer told an agent to leave stored data unchanged when a write fails. That's a claim about judgment, and the agent's code doesn't weaken it. If they put the failure case first in every function they write themselves, that's a claim about how they write code. The maintainer decided on 2026-12-22 that the two are separate.

The threshold of three matches #1305. It's a proposal, since we found no validated number, and #1305 already plans to report how a looser one changes the result. All three decisions can come from one project. Repetition across projects raises confidence, because a hidden project rule is less likely to explain it, but it isn't required.

We checked the counting rule on the made-up examples below. In each one, the developer confirmed that they wrote the code and proposed the solution, and each had a genuine alternative unless the row says otherwise. "None" means that the signs were checked and the developer said nothing required the choice. The last row was added after the scripts ran, and follows from step 5:

| Synthetic example | Constraints recorded | Decisions counted | Result |
| --- | --- | ---: | --- |
| A guide required it once, and the developer chose it freely three times elsewhere | Employer requirement, on one decision | 3 | Candidate. The requirement and the preference can both be true |
| A guide, a convention, and a review comment all called for one change | All three | 0 | Observation. The developer may still prefer it, so ask |
| A reviewer asked for it, after the developer had chosen it freely three times | Reviewer request, on the last decision | 3 | Candidate, from the earlier decisions |
| Three separate problems in one project, with no rule behind them | None | 3 | Candidate, with lower confidence than one seen across projects |
| One choice in a project, then two copies of it | None | 1 | Observation. The copies are the same choice |
| The developer confirms they started a convention, then follows it twice | Project convention, on the two later uses | 1 | Observation. Only the first choice was free |
| Colleagues made the same choice, the developer's commit is the earliest use found, and nobody has confirmed who started it | Project convention, with an unknown origin | 0 | Observation. Ask who started it |
| The framework allowed nothing else, three times | Framework requirement | 0 | Observation |
| The pattern was already in the code when the developer extended it | Historical constraint | 0 | Observation |
| Two separate problems, with no rule behind them | None | 2 | Observation, one decision short |
| Three separate problems with no sign of a rule, and the developer hasn't been asked whether one applied | Unknown | 0 | Observation. Ask what required the choice |

Two cases can still produce a false candidate, because no source shows the constraint:

1. **An employer's unwritten standard** looks like a free choice.
2. **A habit learned at work** and carried into personal projects may be the developer's own by now, or may only be habit.

That's why the method proposes candidates and never decides. The scripts received the constraints and the independence of each decision as inputs. They show that the counting is consistent, not that anyone can find the constraints reliably in a real project. #1305 has to report that.

#### 8. Copies count once, and a reversal is new evidence

| Relationship | What the script found | How to count it |
| --- | --- | --- |
| Clean cherry-pick | Same patch ID as the original | Same decision |
| Adjusted backport | Different patch ID | Possibly the same. Ask, and don't count it twice |
| Fixup | Different patch ID, but its subject names the original | Same decision, refined |
| Revert | Different patch ID, and its message names the commit | A separate decision, linked to the first |
| Squash | Matches none of its parts, from an earlier check | Possibly the same as its parts. Ask |

A patch ID counts as certain only inside one repository, with whitespace included. We didn't use a similarity score to join commits, because no threshold separated real matches from coincidences in the earlier check.

## Known limits 24 to 27

24. **A new run can miss a warning that an earlier one saw.** Suppose the only sign of an agent was in a project that's then taken off the list. A copy of the same commit in another project could count in the next run, if the developer says they wrote it. Taking a project's forks and copies off the list with it makes this less likely. The rest depends on the developer's answer.
25. **Reporting private content costs the whole run,** so the developer has a reason not to report it. A small run makes that cost lower, and the developer should know the rule before they start.
26. **Repeated runs could pick a favorable result.** That's why only one restart is allowed, and why the report says what ended the first run.
27. **Nobody has tested whether an agent's session records can be kept in the run's folder.** Step 8 depends on it. #1438 has to test it, and a run can't start without it (step 1).
