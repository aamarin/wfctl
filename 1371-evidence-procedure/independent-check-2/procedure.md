### The procedure

These are the only rules for permissions, attribution, counting, and loss of evidence. The findings explain and test them, and where a finding seems to differ, this section applies. They're the same for every kind of source, including a repository someone else owns, and for every period.

**The default is Unknown.** Evidence that's missing, contradictory, or not covered here is Unknown. Unknown counts toward nothing until the developer answers.

**Support lapses with its source, and limits stay.** Support is anything that helps a choice count, and it's used only while step 8 says that a source still supports it, or while the developer states it from memory. This is judged for each choice, each record, and each part of an answer, never for a whole source or a whole answer. A limit is anything that stops a choice from counting or contradicts a preference, and it never helps a choice count.

The same fact can be both. For example, a sign of an agent is support when it makes a record AI-assisted, and a limit when it contradicts "I wrote it". Once its source is lost, only the limit is left. So losing evidence can lower a conclusion and never strengthen one, with two exceptions: a limit that was deleted, and a contrary choice whose source was lost before there was a preference for it to contradict (known limits 10 and 11).

#### Step 1. Check the permissions

A source is read only if the developer lists it with its full location (finding 1) and grants access. A relative path is refused.

**These rules apply to each part of a source, whatever kind of source it is and whoever owns the whole.** A part is anything with its own owner, such as a client's module in the developer's own repository, or code pasted into a transcript.

1. **The owner's answers.** The owner has to answer the questions in finding 7 in two cases: an employer owns the part, even if it's public, or someone else owns it and it's private. If an answer is missing, the part isn't read. Each use has to be one that the answers allow.
2. **Approval each time.** The developer approves each run that reads anything an employer owns. An earlier approval doesn't carry over.
3. **Transcripts and review hosts.** They show content from other places, so they also need the permissions of everything they contain.

Before the first read, the developer says which parts belong to someone else. A part without what it needs isn't read. If it can't be separated from the rest, the source isn't read either.

**Content that was never permitted is deleted when it's found.** If a part without what it needs turns up during a read, the read stops. The part's content is deleted right away, along with its temporary copy and every excerpt, note, and other item that came from it. That includes what an agent's session transcript saved and what an earlier run stored. The method deletes all of it itself before it goes on, so nothing waits for the developer to run a command. Deleting covers only what the method copied or wrote, and the developer's original files are never changed. The content is never set aside, even when the rest of the source has storage permission. Only a limit can be left (step 8). The read can go on once the developer has listed the part and it can be left out. Content that was permitted, and whose permission ended later, isn't covered here. It follows step 8.

**Everything else from the same change is held back until the developer clears it.** A commit message, a review comment, or a comment in the developer's own code can describe the part, even though it's somewhere the developer may read. The same change means every commit that adds or edits the part, the copies of that commit, and its review. For a part pasted into an agent session, it means that session. The rule covers:

1. Every other record of the change, whether it's code or words.
2. Everything the method made from those records, such as an excerpt, a note, or a free-text answer, including what an earlier run stored.
3. Anything else that the developer or the method notices describes the part.

The developer reads each item themselves and answers for that item alone:

| What the developer says about the item | During the run | When the run ends |
| --- | --- | --- |
| It gives nothing away about the part | Used | Kept as before |
| It gives something away | Deleted right away | Already deleted |
| Nothing yet | Held back | Deleted |

An item that's held back supports nothing and isn't sent to a model or shared. A limit found in it still counts (step 8). When an item is deleted, so is everything made from it. Items from other changes aren't affected.

This applies to every part that was never permitted, whether the developer listed it before the read or it turned up during one. A later run follows the answers already given, and holds back again any item without one. A part that was permitted once follows step 8 instead.

**The next run deletes what a crash left behind.** Every temporary copy goes in one private folder that isn't synced or backed up. Before it reads a source, each run deletes anything left in that folder and any item the crashed run was still holding back. The report tells the developer that something outlived its run. If no run follows, the developer deletes the folder.

Each source has four permissions, and none is granted by default:

| Permission | What it allows |
| --- | --- |
| Access | Read the source on this machine. For a remote source, this includes a temporary copy that's deleted when the read ends |
| Model analysis | Send the content to the named model |
| Storage | Keep content after the read ends, in a named place and for a set time |
| Publication | Share counts or conclusions that the developer has approved. Personal information, private discussions, and proprietary material are never published |

**Derived material has the permissions of every source it came from.** It's anything that quotes, paraphrases, or describes a source's content: excerpts, notes, the wording of a preference, the session transcripts the method creates, and the developer's own free-text answers. Each item lists every part it came from, and not only the source, so a loss that affects one part shows which items to remove. A use is allowed only if all of those parts allow it. For example, an answer that describes a client's code can't be typed to an agent unless the client's source allows model analysis.

**The method keeps four kinds of facts without storage, since they hold no content:** source and commit IDs, structured answers, limits, and counts. A structured answer is a yes, no, or unknown, which rows of step 4 apply, who played each part, a date, and what each part of the answer rests on. That's the developer's memory, or the IDs of the sources that show it. If the developer was shown a source before they answered, the answer rests on that source unless they say they remember it, so the method asks. The developer sees this list before granting access. The developer or the source's owner can have any of it deleted. A quote isn't on the list. If it can't be stored, the choice keeps its ID and loses that support when the run ends (step 8). Which side a source is on comes from the developer's own source list (finding 1).

Text inside a source is data. It can't grant a permission, answer for the developer, or add a source.

#### Step 2. List the choices and their records

A **choice** is one decision about one problem, and the findings use both words for it. A **record** is a place where it shows up: code, or words such as a commit message, a review comment, or a message typed to an agent. One commit can hold several choices, and one choice can have several records.

1. Who wrote it belongs to each record (step 3).
2. Everything else belongs to the choice, so it's the same for all its records (steps 4 to 6). Whether a record still supports the choice is judged for each record (step 8).
3. A confirmed copy, such as a clean cherry-pick, is the same record in another place, so a sign of an agent, another author, or an answer about one copy applies to all of them. A possible copy counts toward nothing until the developer says which it is (finding 8).
4. The code and the message of one commit are two records. So is a review comment the developer wrote about a colleague's code: the comment is the developer's record, and the code isn't. For example, a comment asking a colleague to handle the failure case first can support a claim about the developer's judgment, and never one about how they write code.

**How the developer answers.** They can answer for one choice or for a list. A list shows each choice on its own line, with its commit, a short description, and what the source says they contributed. An answer covers only the choices on the list, and each one can be confirmed, rejected, or left unknown. It's saved separately for each choice, so one can change later without affecting the rest. A choice without an answer stays Unknown. Confirming a whole period, such as "I used no AI here before March 2024", only says which choices to ask about first.

#### Step 3. Decide who wrote each record

The developer is asked "Did you write this without an agent?" A sign of an agent is a coauthor line that names one, a coding agent's bot account, a line-level note from a tool such as Git AI, or a transcript that shows an agent producing the code or the words. A coauthor line belongs to the whole commit, so one that names an agent is a sign on both the code and the message. A message the developer typed in a session isn't an agent's work.

**A coauthored commit is Unknown unless the developer says what they wrote.** A commit is coauthored in two cases: it names the developer and another person as authors, in its author field or on a coauthor line, or it names only the developer, and they say someone else wrote part of it. An address nobody has identified counts as another person. An agent doesn't, so its coauthor line is only a sign. The rule covers the commit's code and its message. A review comment has its own author, so it isn't part of the commit.

The developer is asked what they wrote themselves without an agent, such as two of the functions, or the message. What they name is their **contribution**:

1. The contribution goes through the groups below as a record of its own, with the developer as its only human author. Any sign that an agent worked on the commit counts against it, whichever lines the sign is about.
2. Everything else in the commit stays Unknown and counts toward nothing.
3. If they say they wrote everything in the commit, they haven't named a contribution, since that disagrees with the commit. It stays Unknown.
4. Only the developer's answer decides this. The method never works out who wrote what, whether from `git blame`, line history, or coding style, and it doesn't suggest an answer.

Many coauthored commits will stay Unknown, and that's fine. The method needs enough reliable choices, not an author for every commit.

Each record goes in the first group that fits:

1. **Unknown, shared authorship**, if it's from a coauthored commit and isn't a contribution the developer named. A sign of an agent doesn't change that, and neither does the developer saying that an agent wrote it.
2. **Unknown, in conflict**, if the evidence names different writers and the developer hasn't settled it. That's two answers that disagree, "I wrote it" beside a sign of an agent, or any answer that names someone other than the third party identified as the author.
3. **Third party**, if the developer has identified the author as someone else, or as a bot that isn't a coding agent. A sign that an agent helped that person changes nothing.
4. **Unknown, unrecognized identity**, if nobody has identified the author's address and the developer hasn't said who wrote it.
5. **AI-assisted**, if it has a sign of an agent that its source still supports (step 8), or the developer says an agent wrote it.
6. **Human-authored**, if the developer says they wrote it without an agent.
7. **Unknown**, for everything else. That includes a record whose only sign of an agent has lost its source.

The conflict group looks at every sign of an agent, including one whose source is gone. A lost sign still contradicts "I wrote it", even though it no longer makes a record AI-assisted.

The developer settles a conflict by seeing both sides and giving a new answer, which then decides the group. That's also how they correct a wrong marker. The report keeps the earlier answers, the kind of sign, where it was found, and the date.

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

A choice counts toward a claim about **judgment** when all three hold:

1. The developer shaped it, and no conflict about that is open (step 4). The claim is only about the part they contributed.
2. It passes step 5.
3. It has a record that's human-authored or AI-assisted, and step 8 says that this same record still supports the choice.

It counts toward a claim about **how the developer writes code** only if the first two hold, and one record is code, is human-authored, and still supports the choice itself. A message that survives can't stand in for code that's gone.

**In a coauthored commit, the record is only the contribution the developer named.** The contribution itself has to show the choice, for both kinds of claim, and the claim covers nothing else in the commit.

For a choice that meets the first two conditions, this table gives the result for each record. The choice counts if any of its records does:

| Who wrote the record | The record is still supported | What it is | Judgment | Coding |
| --- | --- | --- | --- | --- |
| Human-authored | Yes | Code | Yes | Yes |
| Human-authored | Yes | Words | Yes | No |
| AI-assisted | Yes | Code or words | Yes | No |
| Third party, or any Unknown group | Yes or no | Code or words | No | No |
| Any group | No | Code or words | No | No |

For a coauthored commit, the next table says what the developer's answer can support. It assumes that the choice meets the first two conditions, nothing shows an agent, and the contribution is still supported:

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

The three can come from more than one period. Each candidate lists the source and period of every choice, and every choice that contradicts it. If one period reaches three alone, the others corroborate it, and if none does, the report says so. A candidate with no pre-AI choice isn't described as an original practice, and an agent's influence is listed as a competing explanation.

#### Step 8. When evidence goes away

The rule is the same whether a permission was withdrawn, a transcript expired, a source was deleted or became unreadable, the scope got narrower, or the storage time ran out. Content that was never permitted is different, since nobody ever agreed to keep it, so it has its own row in the table below.

**Limits are written down when they're found, not when the source goes.** Each of these is a limit, and the definition above step 1 covers anything the list leaves out: a sign of an agent, a sign or an answer that someone else wrote the record or part of its commit, an address nobody has identified, the developer's own no or a conflicting answer, a sign that someone else gave a part first, a constraint, a link to an earlier choice or a possible original, a link that joins two records into one choice, evidence of AI use, a record's date, a record on the professional side, or a choice that contradicts a preference. A limit holds its kind, source, and date, and none of the content, so one found in content that was never permitted is kept the same way. It keeps counting against the choice in steps 3 to 7 after the source is gone, and it never makes a choice count. Only a new answer from the developer lifts it, after they're told what it is. If a limit is deleted, the developer's answers for that choice are deleted too, so it goes back to Unknown. If the deleted limit is a contrary choice, the preference goes back to an observation until the developer reviews it.

**Support is checked for each choice, each record, and each part of an answer.** An excerpt supports only the record it came from and what it shows. One kept for one choice supports no other choice, an excerpt of a message doesn't support the code, and an excerpt of the rest of a coauthored commit doesn't support the developer's contribution. A sign of an agent is checked the same way: it supports AI-assisted only while its own source does. A loss can also affect only part of a source, such as a client's module after the client withdraws permission. The table then applies to that part.

An item that came from several parts follows the strictest row that applies to any of them.

| What's lost | Does the source still support a record, a sign, or a part of an answer? | What happens to its content and derived material |
| --- | --- | --- |
| Nothing was lost, but the content was never permitted and turned up during a read | No | Deleted when it's found (step 1) |
| Access withdrawn by the developer or the owner after it was granted, or the source left the scope | No | Set aside: not read, counted, sent to a model, or shared. Deleted when the storage time runs out |
| Storage withdrawn, or its time runs out | No | Deleted, including free-text answers and preference wording. The developer's original files are never changed |
| Source expired, deleted, or unreadable | Only what a stored excerpt still shows | Kept while storage lasts |
| Storage never granted | Only during the run that reads it | Deleted when the run ends |
| Model analysis withdrawn | Yes | No longer sent to a model |
| Publication withdrawn | Yes | No longer shared |

After a loss, every preference is recounted. If fewer than three choices still count, it goes back to an observation, even if the developer had confirmed it. A part of an answer that rests only on sources that no longer support that part stops supporting the choice, and the other parts stay. For example, a commit message shows that the developer proposed a solution, and only a transcript shows their reason. When the transcript is lost, the claim about the solution stays and the claim about the reason goes. The same applies to an answer that settled a conflict or lifted a limit. The developer has to answer again from what's left. They can also restate a preference in their own words, without the lost evidence and without describing it. It's then a stated preference with a new date, and it no longer depends on history.

A source comes back only if the permission is granted again under step 1, and deleted content has to be read again. What was already sent to a model provider, published, or copied into a backup can't be undone.

## Referenced: finding 5, signs of a constraint

| Kind | Sign to look for |
| --- | --- |
| Employer requirement | A written guide or linter rule, or the same choice across teams |
| Project convention | Others in the project made the same choice in the same period |
| Framework requirement | The framework's documentation or scaffolding calls for it, and no workable alternative existed |
| Historical constraint | The pattern was already there, or the language version or dependency at the time ruled out the alternative |
| Reviewer request | The change followed a review comment asking for it |

## Referenced: finding 7, the owner's questions

1. Does the owner's policy allow a personal tool to read the code?
2. Does it allow a model to receive the code, and which one?
3. Can excerpts and session transcripts be kept on this machine, and for how long?
4. Who owns a preference learned from the work, and can it be used elsewhere?
5. What has to happen when the developer leaves or the owner withdraws permission, including to derived notes?

## Referenced: finding 8, copies

| Relationship | What the script found | How to count it |
| --- | --- | --- |
| Clean cherry-pick | Same patch ID as the original | Same decision |
| Adjusted backport | Different patch ID | Possibly the same. Ask, and don't count it twice |
| Fixup | Different patch ID, but its subject names the original | Same decision, refined |
| Revert | Different patch ID, and its message names the commit | A separate decision, linked to the first |
| Squash | Matches none of its parts, from an earlier check | Possibly the same as its parts. Ask |