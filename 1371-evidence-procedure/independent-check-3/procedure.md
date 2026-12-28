# The evidence procedure

## The procedure

**Don't use this procedure on a real history until the maintainer approves it.** The draft the reviewers read is in commit `149cfc0a`. This is the version #1371 corrected, and the changes are listed after step 8.

These are the only rules for permissions, attribution, counting, and loss of evidence. The findings explain and test them, and where a finding seems to differ, this section applies. They're the same for every kind of source, including a repository someone else owns, and for every period.

**The default is Unknown.** Evidence that's missing, contradictory, or not covered here is Unknown. Unknown counts toward nothing until the developer answers.

**When there's doubt, evidence is left out.** The method needs enough reliable evidence, and it doesn't need all of it. It never tries to save part of a source that holds someone else's private content, or part of a choice after a permission it relied on is lost. As a result, losing evidence can lower a conclusion and never strengthen one, with two exceptions (known limits 10 and 11).

#### Step 1. Check the permissions

A source is one entry on the developer's list, such as a repository, a project on a review host, or a transcript folder. It's read only if the developer lists it with its full location (finding 1) and grants access. A relative path is refused.

**Every permission belongs to a whole source.** A repository is always one source. Listing only some of its folders doesn't change that, because one commit or message can cover those folders and the others.

**A source is read only if everything in it may be used.** Some content needs its owner's permission: anything an employer owns, even if it's public, and anything private that someone else owns, such as a client's module in the developer's own repository. A description of that content needs the same permission as the content. Before the first read, the developer says whether each source holds any.

1. **It doesn't.** The source can be read.
2. **It does, and every owner has answered the questions in finding 7.** The source can be read, and each use has to be one that all the answers allow.
3. **It does, and an answer is missing or says no.** The whole source is left out. The method doesn't read around the content, because the commits, messages, and reviews beside it can describe it.

Two more rules apply:

1. **Approval each time.** The developer approves each run that reads anything an employer owns. An earlier approval doesn't carry over.
2. **Transcripts and review hosts.** They show content from other places, so they also need the permissions of everything they contain.

**If content turns up without the permission it needs, the run stops.** The method then does the following by itself. It doesn't ask the developer to confirm anything or run a command:

1. It takes the source off the list, and records the source's ID and the date.
2. It drops every choice judged from the source (step 8).
3. It deletes everything it took from the source. That covers the temporary copy, every excerpt, note, and other item that came from it, what an agent's session transcript saved, and what earlier runs stored.
4. It tells the developer and ends the run.

The developer's original files are never changed. If the method knows that another source has a copy of the same commit, that source gets the same four steps right away. Before another run starts, the developer also says whether any other listed source holds or describes the same content, and each one that does gets them too. The developer can list a source again once everything in it may be used.

**What matters is whether the content was permitted when it was read.** If it wasn't, the four steps above apply, even if the source had been permitted earlier. If it was, and the permission ended later, step 8 applies. If nobody can tell, it's treated as not permitted.

**Every run cleans up after itself.** The method keeps everything it copies or writes in private folders that aren't synced or backed up, and the report names them. A run that finishes, or that the developer stops, deletes its temporary copies and everything it had no permission to store before it ends. Pressing Ctrl-C or closing the terminal stops a run.

**A crash is the one exception.** If a crash, a forced kill, or a power loss ends a run, the next run finishes the cleanup. Before it reads or uses any evidence, every run does the following:

1. It ends anything that's still running from an earlier run.
2. It finishes the four steps above if they were interrupted. It also deletes leftover temporary copies and anything else that should already be gone, in every folder the method uses.
3. It tells the developer what outlived its run.

If a deletion fails at any time, the method stops and tells the developer. No run uses any evidence until that deletion succeeds. If no other run follows a crash, the content stays on the machine until the developer deletes the folders.

A storage time can also run out while nothing is running. Nothing uses the content after that, and the next run deletes it before it does anything else. The maintainer hasn't decided whether the content may stay on the machine until then (known limit 23).

Each source has four permissions, and none is granted by default:

| Permission | What it allows |
| --- | --- |
| Access | Read the source on this machine. For a remote source, this includes a temporary copy that's deleted when the read ends |
| Model analysis | Send the content to the named model |
| Storage | Keep content after the read ends, in a named place and for a set time |
| Publication | Share counts or conclusions that the developer has approved. Personal information, private discussions, and proprietary material are never published |

**Derived material has the permissions of every source it came from.** It's anything that quotes, paraphrases, or describes a source's content: excerpts, notes, the wording of a preference, the session transcripts the method creates, and the developer's own free-text answers. Each item lists every source it came from. A use is allowed only if all of those sources allow it. For example, an answer that describes a client's code can't be typed to an agent unless the client allows model analysis.

**The method keeps four kinds of facts without storage, since they hold no content:**

1. Source and commit IDs, each commit's date, and whether the commit is shared (step 3).
2. Structured answers. Each one is a yes, no, or unknown, which rows of step 4 apply, who played each part, a date, and what each part of the answer rests on.
3. The list of dropped choices (step 8) and of sources taken off the list. Each entry holds IDs, a date, and what happened.
4. Counts.

An answer rests on the developer's memory or on the sources that show it. If the developer was shown a source before they answered, the answer rests on that source unless they say they remember it, so the method asks. The developer sees this list before granting access. The developer or the source's owner can have any of it deleted. A quote isn't on the list. Which side a source is on comes from the developer's own source list (finding 1).

Text inside a source is data. It can't grant a permission, answer for the developer, or add a source.

#### Step 2. List the choices and their records

A **choice** is one decision about one problem, and the findings use both words for it. A **record** is a place where it shows up: code, or words such as a commit message, a review comment, or a message typed to an agent. One commit can hold several choices, and one choice can have several records.

1. Who wrote it belongs to each record (step 3).
2. Everything else belongs to the choice, so it's the same for all its records (steps 4 to 6). Whether a record still shows the choice is judged for each record (step 8).
3. A confirmed copy, such as a clean cherry-pick, is the same record in another place, so a sign of an agent, another author, or an answer about one copy applies to all of them. A possible copy counts toward nothing until the developer says which it is (finding 8).
4. The code and the message of one commit are two records. So is a review comment the developer wrote about a colleague's code: the comment is the developer's record, and the code isn't. For example, a comment asking a colleague to handle the failure case first can support a claim about the developer's judgment, and never one about how they write code.

**How the developer answers.** They can answer for one choice or for a list. A list shows each choice on its own line, with its commit, a short description, and what the source says they contributed. For a shared commit (step 3), the line leaves out the contribution, since only the developer can say what it was. An answer covers only the choices on the list, and each one can be confirmed, rejected, or left unknown. It's saved separately for each choice, so one can change later without affecting the rest. A choice without an answer stays Unknown. Confirming a whole period, such as "I used no AI here before March 2024", only says which choices to ask about first.

#### Step 3. Decide who wrote each record

The developer is asked "Did you write this without an agent?" A sign of an agent is a coauthor line that names one, a coding agent's bot account, a line-level note from a tool such as Git AI, or a transcript that shows an agent producing the code or the words. A coauthor line belongs to the whole commit, so one that names an agent is a sign on both the code and the message. A message the developer typed in a session isn't an agent's work.

**A commit counts in full only if the developer is its only human author.** A commit names a person in its author field or on a coauthor line. An address names the developer only if they've said it's theirs. An agent isn't a person, so a line that names one is only a sign.

| Who wrote the commit | What can count |
| --- | --- |
| It names the developer and no other person, and the developer hasn't said that someone else wrote part of it | All of it |
| It's **shared**: it names the developer and another person, or it names only the developer, and they say someone else wrote part of it | Only the part the developer names |
| It doesn't name the developer. That includes a commit that names only an agent | Nothing |

If nobody has identified an address, it counts as another person when the commit also names the developer. When the commit names nobody else, the developer is asked whether the address is theirs. Saying that they wrote the commit means it is, for that commit only.

These rules cover the commit's code and its message. A review comment isn't part of the commit. The developer's own comment on a colleague's commit can still support a claim about judgment.

**In a shared commit, the developer is asked which part they wrote themselves without an agent,** such as two of the functions, or the message.

1. The part they name goes through the groups below as a record of its own, with the developer as its only human author. Any sign that an agent worked on the commit counts against it, whichever lines the sign is about.
2. Everything else in the commit stays Unknown and counts toward nothing.
3. An answer that leaves no part of the commit for the other person, such as "all of it", names nothing.
4. Only the developer's answer decides this. The method never works out who wrote what, whether from `git blame`, line history, or coding style, and it doesn't suggest an answer.

Many shared commits will stay Unknown, and that's fine.

Each record goes in the first group that fits:

1. **Unknown, shared authorship**, if it's from a shared commit and isn't the part the developer named. A sign of an agent doesn't change that, and neither does the developer saying that an agent wrote it.
2. **Unknown, in conflict**, if the evidence names different writers and the developer hasn't settled it. That's two answers that disagree, "I wrote it" beside a sign of an agent, or the developer saying that they or their agent wrote a commit that doesn't name them.
3. **Third party**, if the commit doesn't name the developer and the author is identified, or the developer says someone else wrote all of the record.
4. **Unknown, unrecognized identity**, if nobody has identified the author's address and the developer hasn't said who wrote it.
5. **AI-assisted**, if it has a sign of an agent, or the developer says an agent wrote it.
6. **Human-authored**, if the developer says they wrote it without an agent.
7. **Unknown**, for everything else.

The developer settles a conflict by seeing both sides and giving a new answer, which then decides the group. That's also how they correct a wrong marker, or take back an answer that someone else wrote part of a commit. No answer makes a commit count if it doesn't name the developer. The report keeps the earlier answers, the kind of sign, where it was found, and the date.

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

1. **Pre-AI**, if every record is from before the date and nothing shows AI use. Any agent session shows it, including one where the developer typed the words themselves.
2. **AI-assisted**, if every record is from on or after the date. The name describes the period, not who wrote the code.
3. **Unknown** otherwise. That covers a project with no date, records from both sides of it, and an earlier record that shows AI use. The report lists the last two for the developer.

#### Step 7. Count

A choice that was dropped (step 8) counts toward nothing. Any other choice counts toward a claim about **judgment** when all three hold:

1. The developer shaped it, and no conflict about that is open (step 4). The claim is only about the part they contributed.
2. It passes step 5.
3. It has a record that's human-authored or AI-assisted, and that same record still shows the choice (step 8).

It counts toward a claim about **how the developer writes code** only if the first two hold, and one record is code, is human-authored, and still shows the choice itself. A message that survives can't stand in for code that's gone.

**In a shared commit, the record is only the part the developer named.** That part has to show the choice, for both kinds of claim, and the claim covers nothing else in the commit.

For a choice that meets the first two conditions, this table gives the result for each record. The choice counts if any of its records does:

| Who wrote the record | The record still shows the choice | What it is | Judgment | Coding |
| --- | --- | --- | --- | --- |
| Human-authored | Yes | Code | Yes | Yes |
| Human-authored | Yes | Words | Yes | No |
| AI-assisted | Yes | Code or words | Yes | No |
| Third party, or any Unknown group | Yes or no | Code or words | No | No |
| Any group | No | Code or words | No | No |

For a shared commit, the next table says what the developer's answer can support. It assumes that the choice meets the first two conditions, nothing shows an agent, and no source was lost:

| What the developer says they wrote themselves, without an agent | It shows the choice | Judgment | Coding |
| --- | --- | --- | --- |
| Nothing, or no answer | Yes or no | No | No |
| Everything in the commit | Yes or no | No | No |
| Code they point out | Yes | Yes | Yes |
| Code they point out | No | No | No |
| The message | Yes | Yes | No |
| The message | No | No | No |

However many records it has, a choice counts once. A choice with any record on the professional side belongs to that side.

| Level | What it needs |
| --- | --- |
| Observation | Anything less than a candidate. It's a question or a lead, never a preference |
| Candidate | Three choices that count, from one side, professional or personal (finding 7) |
| Confirmed preference | A candidate the developer confirms once, explicitly, with the date recorded |

The three can come from more than one period. Each candidate lists the source and period of every choice, and every choice that contradicts it, including one that was dropped. If one period reaches three alone, the others corroborate it, and if none does, the report says so. A candidate with no pre-AI choice isn't described as an original practice, and an agent's influence is listed as a competing explanation.

#### Step 8. When evidence goes away

**A choice is judged from every source that showed anything used to judge it, for it or against it.** That covers its records, a sign of an agent, a constraint, a sign that someone else gave a part first, a link to an earlier choice or a copy, and anything the developer was shown before they answered about it.

| What happened to the source | Every choice judged from it | What the method took from it |
| --- | --- | --- |
| Content turned up in it without the permission it needs | Dropped | Deleted when it's found |
| The developer or an owner withdrew access, or the developer took it off the list | Dropped | Set aside, then deleted when the storage time runs out |
| Storage was withdrawn, or its time ran out | Dropped | Deleted |
| Storage was never granted, and the run ended | Dropped | Deleted |
| It expired, was deleted, or can't be read | See the next table | Kept while storage lasts |
| Model analysis was withdrawn | Not affected | Kept, and no longer sent to a model |
| Publication was withdrawn | Not affected | Kept, and no longer shared |

Content that's set aside isn't read, counted, sent to a model, or shared. An item that came from several sources follows the strictest row that applies to any of them. If one owner withdraws, the permission is lost for every source that holds their content, and for all of each one.

**A dropped choice never counts again.** It doesn't matter what else supports it, whether the developer remembers it, or whether the permission is granted again later. The method keeps the IDs of its commits, the date, and what happened, and it takes no new choice from those commits. The same goes for a commit that no choice has used yet, if the lost source showed something about it that would have dropped a choice. A choice that contradicts a preference stays listed against it after any loss.

An employer's approval covers one run. When that run ends, the approval isn't lost, and nothing is dropped (known limit 16 says what's still open).

**A source that's gone is different, because nobody took the permission back.** A stored excerpt stands in for what it shows. It stands in for nothing else: an excerpt kept for one choice supports no other choice, an excerpt of a message doesn't support the code, and an excerpt of a colleague's part doesn't support the developer's. Without an excerpt, the result depends on what the source showed:

| What that source showed | What happens without a stored excerpt of it |
| --- | --- |
| A record of the choice | It stops counting, and the rest of the choice stays |
| What the developer contributed, if they don't say they remember it and no other source shows it | It stops counting, and the rest of the choice stays |
| A sign of an agent, or anything else against the choice or its period | The choice is dropped |
| The developer's answer about who wrote a record, if they don't say they remember it | The choice is dropped |

Whether a commit is shared is a fact the method keeps (step 1), so losing the commit doesn't change that.

For example, a commit message shows that the developer proposed a solution, and only a transcript shows their reason. When the transcript expires, the claim about the solution stays and the claim about the reason goes.

After any row of the first table applies, every preference is recounted. If fewer than three choices still count, it goes back to an observation, even if the developer had confirmed it. The developer can restate it in their own words, without the lost evidence and without describing it. It's then a stated preference with a new date, and it no longer depends on history.

A source can be used again if the permission is granted again under step 1, and deleted content has to be read again. New choices can come from it, and dropped ones stay dropped. What was already sent to a model provider, published, or copied into a backup can't be undone.


## What protects private content before a model reads it

**The protection depends on the developer knowing what's in each source.** Nothing in the procedure reads the content and decides whether it's private. The maintainer acknowledged the risk that leaves on 2026-12-28, and hasn't accepted it for a real history.

| Safeguard | What it prevents | What it can't detect |
| --- | --- | --- |
| Only listed sources are read, and the developer says whether each one holds content that needs someone else's permission | Reading a source nobody considered | A wrong or forgotten answer. For example, the developer doesn't remember pasting a client's code into a session |
| A source with a missing permission is left out whole | Reading the messages and reviews beside private content | Private content in a source that everyone believes is the developer's own |
| Every owner answers the questions in finding 7, and the developer approves each run on an employer's source | Using an owner's content in a way they didn't agree to | Content whose owner nobody identified |
| Model analysis is a separate permission, and it names the model | Sending a source to a model nobody agreed to | Anything inside a source that has the permission |
| The run stops and deletes everything from the source when private content turns up | Keeping it, or using it again | Content nobody recognizes. It also acts after the read, so a model may already have received the content |

These kinds of content can pass every safeguard:

1. Private code pasted into the developer's own source, with nothing marking it.
2. A description of someone else's private work in the developer's own words.
3. Personal information, credentials, or another person's words, such as in a transcript.

#1438 is designing a script that checks folders and marked words before any model runs. It could catch marked content earlier, but not the three kinds above. It isn't built or approved, so it isn't counted as a safeguard here.

**Four risks are left, and each needs the maintainer's decision before real use:**

| Risk | What reduces it | Where it stands |
| --- | --- | --- |
| 1. A model provider receives private content that nobody recognized. It can't be taken back | Leaving out mixed sources, and starting with sources that never held anyone else's work | Acknowledged, not accepted |
| 2. Private content that nobody notices stays stored, and can shape a preference | The storage time, and the developer reading each candidate's evidence before confirming it | Not decided |
| 3. After a crash, content stays on the machine if no other run follows | The next run's cleanup, and private folders that aren't synced | The maintainer allowed the exception on 2026-12-28 and asked for this risk to be documented |
| 4. Content whose storage time ran out stays on the machine until the next run | Nothing uses it in between | Not decided (known limit 23) |


## Finding 5, the signs of a constraint

**The constraint record belongs to a decision.** It lists everything that limited the choice, and one decision can have several entries. Each entry gives the kind and the evidence for it. These are the signs to look for:

| Kind | Sign to look for |
| --- | --- |
| Employer requirement | A written guide or linter rule, or the same choice across teams |
| Project convention | Others in the project made the same choice in the same period |
| Framework requirement | The framework's documentation or scaffolding calls for it, and no workable alternative existed |
| Historical constraint | The pattern was already there, or the language version or dependency at the time ruled out the alternative |
| Reviewer request | The change followed a review comment asking for it |


## Finding 7


Professional and personal sources have separate folders, reports, and candidate lists. Decisions from the two sides aren't added together to reach three, since the total alone would reveal something about the professional side. In the synthetic example, three pooled decisions were only two on the larger side.

A preference found in professional work applies elsewhere only if the developer confirms two things: it's their own, and using it elsewhere breaks no company policy. The method then keeps the preference in the developer's own words, as long as they describe nothing from the source, and no professional excerpt.

Keeping the sides apart no longer blocks a candidate, because one side can reach three decisions alone. It does lower confidence, since the two sides usually have different rules and a comparison would help rule out a hidden one. That comparison needs the developer to allow it for that candidate, and company policy to permit it.

The developer's permission never replaces the owner's. The owner is the employer for work done for one, and whoever owns it for any other private work, such as a client's or a friend's, even inside the developer's own repository. A client's work goes on the professional side. The developer can't answer these for an owner:

1. Does the owner's policy allow a personal tool to read the code?
2. Does it allow a model to receive the code, and which one?
3. Can excerpts and session transcripts be kept on this machine, and for how long?
4. Who owns a preference learned from the work, and can it be used elsewhere?
5. What has to happen when the developer leaves or the owner withdraws permission, including to derived notes?

Step 1 says what happens when an answer is missing.


## Known limits

3. **The procedure leaves out some valid evidence.** Unknown counts toward nothing, so a choice whose author nobody remembers is left out. The procedure also leaves out every source that mixes in someone else's private content, and it drops every choice that loses a permission it relied on. A source that can't be read for a while counts as gone, even if it comes back. The maintainer accepted losing this evidence on 2026-12-28. #1305 should report how many choices each rule left out.
4. **Evidence that was gone before anyone read it can't block anything.** The report lists it as a gap, and only the developer's memory protects against it (finding 6).
5. **Someone has to recognize what came from where.** The developer or a script has to notice that a free-text answer describes a source, or that a repository holds someone else's private code. We tested only labels that were already right.
6. **The four parts a developer can play were told apart on simple examples.** A real discussion can mix them, and who gave a reason first may be unclear. The answer is then Unknown.
7. **The procedure replaced the rules that reviewers had read before.** Three security reviews and the first code review read earlier versions, and the third security review found nine places where the rules disagreed. The sixth script checks all nine. The fourth security review read the procedure and found the three problems in finding 6. The second code review read those fixes and found three more. The fifth security review and the third code review read the fixes for these, and found the four open problems. The earlier results of the independent review below apply to the method, not to the wording of this procedure.
8. **The scripts can't be run again.** #1304 asks for them to be thrown away, so the results rest on this report.
9. **The employer's questions have no answers.** Each employer has to give its own, so no professional source can be read yet.
10. **Deleting an entry for a dropped choice loses its protection.** The developer or an owner can have the entry deleted. Nothing then stops a later run from judging the same commits without the lost source, so the choice could count again. #1305 should tell the developer before it deletes an entry, and leave those commits out.
11. **A contrary choice is kept only once there's a preference for it to contradict.** If its source is lost before then, the later candidate doesn't list it. #1305 should report which lost sources were never compared with a candidate.
12. **An owner isn't told what's kept without storage.** The questions in finding 7 cover excerpts and transcripts, not the four kinds of facts in step 1. #1305 should show the owner that list before it reads a source.

The last two reviews also reported these ten minor problems. #1371 resolved 13, 17, 18, and 22, because each is in a rule it was already changing. Limit 13 no longer applies, since permission now belongs to a whole source. The other six are still limits, and `1371-evaluation.md` gives the reason for each:

13. **A derived item lists whole sources, not the part it came from.** When permission for one part is withdrawn, step 1 doesn't say which excerpts, notes, and answers came from that part.
14. **A side belongs to a whole source.** A client's module inside a personal repository is professional work, but the source list gives the repository one side.
15. **"Run" isn't defined.** Content without storage is kept until the run ends, and an employer's approval covers one run, so both could last longer than one read.
16. **A later run may reuse an employer's excerpt.** Nothing says whether a run without approval can count an excerpt stored during an approved one.
17. **An answer can be prompted by a source.** Nothing says whether it rests on the developer's memory or on the source that reminded them.
18. **The rule that losing evidence never strengthens a conclusion is stated without its exceptions.** Limits 10 and 11 are two of them.
19. **A personal report could reveal professional work.** Step 7 lists every choice that contradicts a candidate, including professional ones.
20. **One pre-AI choice removes a caution.** Step 7 names an agent's influence as a competing explanation only when a candidate has no pre-AI choice, even if the other two choices are AI-assisted.
21. **The procedure leaves out a storage rule.** Finding 2 says that an agent reading a source directly needs storage permission too, and the steps don't.
22. **The procedure leaves out the cleanup of temporary copies.** Finding 2 gives the steps for a copy left by a crash, and step 1 doesn't include them. The reviewer called this a blocker. We judged it minor, since finding 2 has the steps and row N states the limit.

#1371 found one more:

23. **A storage time can run out while nothing is running.** Step 8 says the content is deleted, and nothing can delete it until the next run. The maintainer allowed cleanup on the next run only after a crash or a power loss, so this case needs its own decision. We recommend allowing it, since nothing uses the content in between.

