# Independent check of the evidence procedure

Inputs: procedure.md and cases.md in this folder, both read in full. I read nothing else, ran no git, gh, or wfctl command, and started no subagent.

**Disclosure.** My start-up context mentions earlier work on this procedure: a maintainer note approving "smaller rules", changes to "examples 4b and 6", and crash recovery, and five commit subjects, one of which says an independent check found four gaps. None of it says what the gaps or the expected results were. I didn't use it.

**Result.** 9 MATERIAL problems and 8 MINOR ones. All 61 cases give the same judgment and coding result under every reading of the procedure, except where the case itself leaves a fact out (C13, C14, D9, E9, E10). One case, E3, has two results for content because of the procedure. The other MATERIAL problems come from my own cases, or from the timing in E10.

## 1. The 61 cases

"Dropped" means that step 8 drops the choice, so no group is given and it never counts again. For a dropped choice the method keeps only the commit IDs, the date, and what happened. "Kept" means kept while the storage permission lasts. The developer's original files are never changed in any case.

### Set A

| Case | Group | Judgment | Coding | Content | Deciding words |
| --- | --- | --- | --- | --- | --- |
| A1 | Dropped | No | No | The run stops. The repository comes off the list, and everything taken from it is deleted at once | "If content turns up without the permission it needs, the run stops" |
| A2 | Before: human-authored. After: dropped | Before: Yes. After: No | Before: Yes. After: No | Before: kept. After: everything from the whole repository is set aside, then deleted when the storage time runs out | "What matters is whether the content was permitted when it was read"; "Set aside, then deleted when the storage time runs out" |
| A3 | Unknown, shared authorship | No | No | Kept | "Only the part the developer names"; first group |
| A4 | Named part: human-authored. Rest: Unknown, shared authorship | Yes | Yes, the named part only | Kept | "a record of its own, with the developer as its only human author" |
| A5 | Code and message: human-authored. The code no longer shows the choice | Yes, from the message | No | Message excerpt kept | "A message that survives can't stand in for code that's gone" |
| A6 | Code and message: human-authored. The message no longer shows the choice | Yes | Yes | Code excerpt kept | "A stored excerpt stands in for what it shows" |
| A7 | Before: AI-assisted. After: dropped | Before: Yes. After: No | No, before and after | Transcript material set aside, then deleted. The repository's material is kept but unused | Group 5; "withdrew access ... Dropped"; "a sign of an agent" |
| A8 | Before: AI-assisted. After: dropped | Before: Yes. After: No | No | As A7 | "It doesn't matter ... whether the developer remembers it" |
| A9 | Before: Unknown, in conflict. After: dropped | No | No | As A7 | "'I wrote it' beside a sign of an agent"; "Dropped" |
| A10 | Dropped | No | No | Everything from the source is deleted when the part is found | Four steps, 2 and 3 |
| A11 | Dropped (both records) | No | No | Code and message material both deleted. The developer's view of the message doesn't matter | "It never tries to save part of a source"; "deletes everything it took from the source" |
| A12 | Named part: human-authored, no longer shows the choice. Rest: Unknown, shared authorship | No | No | Excerpt kept | "an excerpt of a colleague's part doesn't support the developer's" |
| A13 | Before: Unknown, shared authorship. After: dropped | No | No | Transcript material set aside, then deleted | "A choice is judged from every source that showed anything ... a sign of an agent" |
| A14 | Before: both AI-assisted. After: dropped | After: No | No | Transcript material set aside. The message excerpt came from another source, so it's kept but unused | "Dropped"; "It doesn't matter what else supports it" |
| A15 | Dropped, twice over | No | No | Message excerpt deleted. Transcript material set aside, or deleted if the module was in the transcript | Rows 1 and 2 of the first table |

A15: the case is unclear about which source the module was in, since the code is already gone. If it was in the repository or a copy of its commit, the message excerpt is deleted. If it was only in the transcript, the excerpt stays but is unused. I pick deleted, because "the same read" most naturally means the read of that commit's source. The choice is dropped either way.

### Set B

| Case | Group | Judgment | Coding | Content | Deciding words |
| --- | --- | --- | --- | --- | --- |
| B1 | Unknown, shared authorship | No | No | Kept | "A sign of an agent doesn't change that" |
| B2 | Unknown, shared authorship | No | No | Kept | "neither does the developer saying that an agent wrote it" |
| B3 | Before: AI-assisted. After: dropped | No | No | Nothing was stored from the transcript | Second table, "A sign of an agent ... The choice is dropped" |
| B4 | AI-assisted | Yes | No | Transcript excerpt kept | "A stored excerpt stands in for what it shows"; group 5 |
| B5 | Before: human-authored (settled). After: dropped | Before: Yes. After: No | Before: Yes. After: No | Transcript material set aside, then deleted | "a new answer, which then decides the group"; "Dropped" |
| B6 | Dropped | No | No | As B5 | "A dropped choice never counts again" |
| B7 | Dropped | No | No | The message is deleted during the run, when the module is found, and nothing is left when it ends | "Deleted when it's found" |
| B8 | Dropped | No | No | As B7 | As B7 |
| B9 | Before: AI-assisted. After: dropped | After: No | No | Transcript material set aside, then deleted | "anything the developer was shown before they answered" |
| B10 | Before: AI-assisted. After: dropped | After: No | No | As B9 | Same, and memory doesn't matter for a withdrawal |
| B11 | Comment: human-authored. Colleague's code: third party | Yes | No | Kept | Step 2, item 4 |
| B12 | During: AI-assisted. After: dropped | During: Yes. After: No | No | Transcript material deleted before the run ends. Repository material kept but unused | "Storage was never granted, and the run ended: Dropped, Deleted" |

### Set C

| Case | Group | Judgment | Coding | Content | Deciding words |
| --- | --- | --- | --- | --- | --- |
| C1 | AI-assisted | No | No | Kept | Step 4, last row: approved with no reason, "Nothing" |
| C2 | Unknown, in conflict | No | No | Kept | Group 2 |
| C3 | Human-authored | Yes | Yes | Kept | "seeing both sides and giving a new answer" |
| C4 | Unknown | No | No | Kept | Group 7 |
| C5 | Human-authored | No | No | Kept | "If two answers disagree ... the whole choice is in conflict" |
| C6 | AI-assisted | Yes, only that they turned down the queue. It isn't a claim that they prefer a cron job | No | Kept | "Without one, only a claim about what they turned down" |
| C7 | Third party | No | No | Kept | "It doesn't name the developer ... Nothing" |
| C8 | Unknown, in conflict | No | No | Kept | "they or their agent wrote a commit that doesn't name them" |
| C9 | Unknown, unrecognized identity | No | No | Kept | Group 4 comes before group 5 |
| C10 | None, never read | No | No | Nothing is read | "anything an employer owns, even if it's public"; "The whole source is left out" |
| C11 | None, never read | No | No | The whole repository is left out, not only the module | Same |
| C12 | None in this run | No | No | Not read in this run. What the earlier run stored is open (limit 16) | "An earlier approval doesn't carry over" |
| C13 | Human-authored | No | No | Nothing was stored from the transcript | Second table, "What the developer contributed" |
| C14 | Code and message: human-authored | Yes, about the solution and not the reason | Yes | Kept | The example under the second table |
| C15 | First choice: human-authored. Second: human-authored, no longer shown | First: Yes. Second: No | First: Yes. Second: No | Excerpt kept for the first choice only | "an excerpt kept for one choice supports no other choice" |

C13 and C14: the cases don't give a date. If the commit is from before the project's AI date and the transcript is an agent session, the transcript also shows AI use (step 6), and the second table drops the choice because it was "against ... its period". C14 is then No for both, and C13 stays No. I pick the results in the table, since nothing in the cases says the commit came before the date. The unclear part is the case.

C15: I assume the stored excerpt is of code, since the default record is code.

### Set D

| Case | Group | Judgment | Coding | Content | Deciding words |
| --- | --- | --- | --- | --- | --- |
| D1 | Named part: human-authored. Rest: Unknown, shared authorship | Yes | Yes, their part only | Excerpt kept | "it names the developer and another person", in the author field or a coauthor line |
| D2 | Before: named lines in conflict, rest shared. After: dropped | No | No | Note material set aside, then deleted | "whichever lines the sign is about"; "Dropped" |
| D3 | Dropped | No | No | The excerpt is deleted during run 2, right away. Nothing is left when the run ends | "another source has a copy of the same commit, that source gets the same four steps right away" |
| D4 | Named code: human-authored, doesn't show the choice. Message: human-authored. Colleague's code: Unknown, shared authorship | Yes, from the message | No | Both excerpts kept | "That part has to show the choice" |
| D5 | Before the loss: code AI-assisted, message in conflict. After: dropped | No | No | Excerpt kept but unused | "A coauthor line belongs to the whole commit"; "A sign of an agent ... dropped" |
| D6 | Repository first: named part human-authored until the withdrawal, then dropped. Withdrawal first: dropped | Final: No in all four | Final: No in all four | Transcript material set aside. The excerpt of their part is kept but unused | "It doesn't matter what else supports it, whether the developer remembers it" |
| D7 | Dropped, now and after the new answer | No | No | Everything from the source deleted | Same |
| D8 | Dropped | No | No | As A11 | Two choices are left, so the level is an observation: "Anything less than a candidate" |
| D9 | Dropped once the module is found | No | No | Excerpt deleted, even though the repository is gone | "what earlier runs stored"; "A description of that content needs the same permission" |

D9: the case doesn't say whether a run has found the module. If nobody has, the excerpt stays and the choice counts (Yes, Yes), which limit 5 and risk 2 name. I pick "found", because the case asks what the rules do with content known to be a client's.

### Set E

| Case | Group | Judgment | Coding | Content | Deciding words |
| --- | --- | --- | --- | --- | --- |
| E1 | Dropped | No | No | If a run follows, it finishes the four steps before it reads or uses anything, and tells the developer. If none does, the note stays until the developer deletes the folders | "A crash is the one exception" |
| E2 | Dropped | No | No | Excerpt deleted. The first repository had a copy of the commit that holds the module, so it gets the four steps for all of its material | "a copy of the same commit"; "everything it took from the source" |
| E3 | Fork and repository: dropped | No | No | Fork: deleted at once. Repository: two readings, below | See below |
| E4 | Dropped | No | No | Excerpt set aside, then deleted when the storage time runs out | "An owner withdrew access"; "permitted when it was read" |
| E5 | Run 1: named function in conflict, rest shared. Run 2: dropped | No | No | Excerpt deleted in run 2. The later answers change nothing | "Any sign that an agent worked on the commit counts against it"; four steps |
| E6 | Third party once settled (in conflict before) | No | No | Excerpt kept | "No answer makes a commit count if it doesn't name the developer" |
| E7 | The choice from the module: dropped. The other two unchanged | That one: No | That one: No | Everything from the module's repository is deleted, including the preference's wording, which is derived from it. The preference goes back to an observation, and the developer can restate it without the lost evidence | "every preference is recounted"; "fewer than three" |
| E8 | Dropped in both orders. If the coauthor line is found first, it's in conflict until the transcript expires | No | No | Nothing was stored from the transcript | "The developer's answer about who wrote a record, if they don't say they remember it" |
| E9 | Human-authored | Yes | Yes | Excerpt kept | "take back an answer that someone else wrote part of a commit" |
| E10 | Dropped once the developer says that the repository describes the same code | No | No | Transcript folder: deleted at once. Message: deleted only when the developer answers, which may be as late as the start of the next run | "Before another run starts, the developer also says" |

E3: the unclear part is the procedure. The fork was read after the withdrawal, so its material wasn't permitted and is deleted. The repository's material was permitted when run 1 read it.

- Reading 1: "If it was, and the permission ended later, step 8 applies." The material is set aside until the storage time runs out.
- Reading 2: the repository is another source that holds the same content, so "that source gets the same four steps", and the material is deleted now.

I pick reading 1, because the text introduces that test with "What matters is". Judgment and coding are No either way. See M4.

E9: the case doesn't say that the excerpt shows the choice, and I assume it does. "All of it" names nothing in a shared commit, but this commit was shared only because of the developer's own answer, and the text lets them take that back.

E10, if nobody notices what the message describes: the message stays stored, which limit 5 and risk 2 name. Whether the choice counts depends on something the case leaves out. If the transcript showed anything about the commit, such as an agent producing it, the choice is dropped with the transcript folder. If it didn't, the message is human-authored and the choice counts for judgment (Yes) and not coding (No). I pick dropped, since the case says the commit came from that session.

## 2. My own cases

| Case | What it combines | Result from the text | Right? |
| --- | --- | --- | --- |
| N1. Run 1 stores an excerpt of the developer's message in repository P, which describes a client's module. The developer takes P off the list, so the excerpt is set aside for its 90 days. Run 2 finds the module in repository Q. The client was never asked | Never permitted, taken off the list, second source, order | The developer is asked only about "any other listed source". P isn't listed, so the excerpt stays for up to 90 days. If run 2 had come first, it would have been deleted at once | No. M1 |
| N2. The developer says that the transcript folder holds nothing private, and run 1 reads it. A month later a client's code is pasted into a session. Run 2 reads the folder | Never permitted, later run | The question is asked "Before the first read" only, so run 2 relies on the old answer | No. M2 |
| N3. A client permits its module and answers question 5 with "delete everything the day we withdraw". It then withdraws access | Withdrawn later, stored excerpt | Step 8 sets the content aside until the storage time runs out. Step 1 says that each use has to be one the answers allow | Two results. M3 |
| N4. The code is from before the project's AI date. The developer's review comment about the same choice is from after it, so the period is Unknown. The review host expires with no excerpt | Expired source, period | Either the comment "stops counting, and the rest of the choice stays", which leaves only pre-AI records, or the comment was "against ... its period" and the choice is dropped | Two results, one of them stronger. M6 |
| N5. The commit names a human coauthor. The developer says they used no agent and names no part. The code is gone, and a stored excerpt covers the colleague's code. The stored fact that the commit is shared is then deleted on request | Another human author, expired source, deleted fact | Nothing left shows a second author. Either the excerpt counts as the developer's code (Yes, Yes), or the missing fact makes it Unknown (No, No) | Two results, one of which credits the colleague's work. M5 |
| N6. The developer's repository and their fork are both listed and both hold the same commit. The repository is deleted with no excerpt | Second source with a copy, gone source | Either the record "stops counting" (No, No), or the copy in the fork is the same record and still shows the choice (Yes, Yes) | Two results. M9 |
| N7. The repository shows a linter rule, a sign of a constraint. The developer is shown a transcript, then says why the rule doesn't apply, and doesn't say they remember it. The transcript expires with no excerpt | Answer after seeing a source, expired source | No row of the second table covers an answer about step 5. Either the stored answer still stands (Yes, Yes), or the default makes it Unknown (No, No) | Two results, one of which counts lost evidence. M7 |
| N8. A confirmed preference has a contrary choice from a source where a client's module is then found | Confirmed preference, contrary choice, never permitted | The contrary choice is dropped and its content deleted. It stays listed against the preference by its ID, and the preference keeps its three choices | Yes |
| N9. A run finds a client's module. The developer presses Ctrl-C during the deletion, and the power then fails | Never permitted, stopped run, crash | Ctrl-C doesn't skip the deletion. After the power loss, the next run finishes it before it reads or uses anything | Yes |
| N10. The commit names a human coauthor. A transcript excerpt shows an agent, and the developer names their part and settles the conflict from memory. The transcript expires, and later the excerpt's storage time runs out | Another human author, sign of an agent, expiry, order | Yes, Yes after the expiry, because the excerpt stands in. Dropped when the storage time runs out. In the other order it's dropped at once. The final result is the same | Yes |
| N11. The developer cherry-picks a colleague's commit. Git records the developer as committer and the colleague as author, and the message has an agent's coauthor line. The developer says their agent wrote it | Someone else's commit, copy, sign of an agent | In conflict, and it counts toward nothing after any answer. The committer field names nobody | Yes |
| N12. A transcript with the only sign of an agent on commit C is withdrawn, so C is dropped. C's repository is then deleted. A later run reads another repository with a cherry-pick of C under a new ID, and the developer says they wrote it | Withdrawn, gone source, copy | "A dropped choice never counts again", so No. But only C's ID and date are kept, so nobody may notice the copy, and it would count | Right in the text, hard to follow. m3 |
| N13. A run reads a transcript that shows an agent on a commit that no choice has used yet. The power fails before anything is recorded. The transcript expires, and the next run deletes the leftovers | Crash, sign of an agent, expired source | The commit should be blocked, but nothing on the machine says so | Right in the text, hard to follow. m2 |
| N14. A confirmed preference rests on three choices. One loses its only record to an expiry, and a client withdraws from another's source | Confirmed preference, expiry, withdrawal, order | One choice counts in either order, so it's an observation. The wording is set aside with the withdrawn source | Yes |
| N15. A commit names the developer and, by mistake, a colleague. The developer sees both and says from memory that the colleague wrote nothing | Another human author, new answer | "All of it" names nothing, so No, No. "Correct a wrong marker" could suggest otherwise | Yes, but the wording invites a mistake. m1 |

## 3. The six properties

| Property | Result | Cases |
| --- | --- | --- |
| (a) Never-permitted content is deleted when it's found, nothing to run, originals unchanged | **Partly holds.** It holds for the source where the content is found, and for a source known to have a copy of the commit (A1, A11, D3, E2). Original files are never changed. It fails for another source's material that describes the same content: that waits for the developer's answer (E10), and it's never covered if that source is off the list (N1) | E10, N1 |
| (b) Withdrawn content is treated differently from never-permitted content | **Holds for one source** (A1 against A2, and E4). It's unclear when the same content also turns up in a second source after the withdrawal | E3 |
| (c) A commit with another human author counts only for the named part, and one that doesn't name the developer counts for nothing | **Holds** in all 61 cases (A3, A4, B1, B2, C7, C8, D1, D4, E6). The one gap is a deleted fact, in N5 | N5 |
| (d) No loss makes a choice, a preference, or a period stronger, apart from the named exceptions | **Doesn't hold.** It holds in all 61 cases, but N4 can make a period stronger, N5 can make a choice start counting, and N7 can let an answer outlive its evidence | N4, N5, N7 |
| (e) The order of two losses doesn't change the result | **Holds for judgment and coding** (D6, E4, E8, N10, N14). **Fails for content** in N1. Limit 11 names a separate exception for contrary choices | N1 |
| (f) Cleanup waits for the next run only after a crash, a forced kill, or a power loss, apart from the open question | **Doesn't fully hold.** It holds for the run's own material (B7, B12, E1, N9). Material from another source that describes the found content can wait until the next run with no crash. A failed deletion also waits, but the text says so and blocks every run | E10 |

## 4. What protects private content before a model reads it

**Every safeguard is really in the procedure.**

| Safeguard | In the procedure? |
| --- | --- |
| Only listed sources, and the developer says what each holds | Yes, step 1. It's asked only "Before the first read" (M2), and the table doesn't mention that |
| A source with a missing permission is left out whole | Yes, step 1, item 3 |
| Owners answer the questions, and each employer run is approved | Yes, step 1 and finding 7. Step 8 doesn't use the answer to question 5 (M3) |
| Model analysis is separate and names the model | Yes, the permission table |
| The run stops and deletes | Yes, the four steps. The table is honest that this comes after the read |

**The list of what they can't detect isn't complete.** It leaves out:

1. Content added to a source after the developer answered, which is likely in a transcript folder (N2). The table names only "a wrong or forgotten answer", and this answer was right when it was given.
2. A whole file or module that the developer forgot belongs to someone else (A1). The first row of the table covers it, but the list of kinds that "can pass every safeguard" doesn't.
3. An owner's answer that's wrong, or that came from someone who couldn't give it.

**Risks that are missing from the list of four:**

1. A stale answer about a source (N2). It leads to risk 1, but asking again would reduce it, and the table doesn't say so.
2. Private content in another source's stored material after the run that found it has ended, with no crash (E10, N1).
3. A deletion that fails. The content stays until someone fixes it. Step 1 covers this and the risk table doesn't.
4. A published conclusion shaped by private content nobody recognized. Step 8 says that publishing can't be undone, but risk 1 names only the model provider, and risk 2 only storage and preferences.

## 5. Problems

### MATERIAL

**M1. Material from a source that's off the list is never checked for the found content.**
- Words: "whether any other **listed** source holds or describes the same content". Step 1 also defines a source as "one entry on the developer's list".
- Case: N1.
- Consequence: a description of private content that was never permitted stays on the machine until its storage time runs out, and the order of the two events decides whether it does. It isn't used.
- Fix: "whether any other source, including one that's gone or was taken off the list, holds or describes the same content".

**M2. The developer says what a source holds only once.**
- Words: "**Before the first read**, the developer says whether each source holds any."
- Case: N2.
- Consequence: a later run can send content added since then to a model, based on an answer that was right when it was given.
- Fix: "Before each run, the developer says whether each source holds any, including anything added since the last run."

**M3. Step 8 ignores what the owner said should happen on a withdrawal.**
- Words: "Set aside, then deleted when the storage time runs out", against question 5 in finding 7 and "each use has to be one that all the answers allow".
- Case: N3.
- Consequence: two results for content. Step 8 alone keeps the client's content after the date the client set for its deletion.
- Fix: "Set aside, then deleted when the storage time runs out, or sooner if the owner's answers say so".

**M4. A second source that was permitted when it was read has two results.**
- Words: "that source gets the same four steps right away" and "each one that does gets them too", against "If it was, and the permission ended later, step 8 applies."
- Case: E3.
- Consequence: the repository's content is either deleted now or set aside. Judgment and coding are No either way, and neither reading uses the content.
- Fix: add "unless its content was permitted when it was read, and then step 8 applies" to the sentence about copies and the one about other sources.

**M5. Deleting a stored fact can make a choice start counting.**
- Words: "The developer or the source's owner can have **any of it** deleted", and "with two exceptions (known limits 10 and 11)". Limit 10 covers only the entry for a dropped choice.
- Case: N5. The same happens when an earlier answer that disagreed is deleted.
- Consequence: a colleague's code can be counted as the developer's, and the text's claim about its exceptions is wrong.
- Fix: add "Deleting any other fact drops every choice it was used to judge."

**M6. Losing a later record can turn an Unknown period into Pre-AI.**
- Words: "A record of the choice: It stops counting, and the rest of the choice stays", against "anything else against the choice or its period: The choice is dropped". The facts kept without storage include "each commit's date", but not the date of a review comment or a typed message.
- Case: N4.
- Consequence: two results. The choice either stays with a stronger period, which also removes the caution about a candidate with no pre-AI choice, or it's dropped.
- Fix: keep "each record's date" instead of "each commit's date", and add to step 6 "A record that's gone still counts here by its date."

**M7. The table for a source that's gone has no row for the other answers.**
- Words: the second table covers "What the developer contributed" and "The developer's answer about who wrote a record", and no answer about alternatives, constraints, or independence.
- Case: N7.
- Consequence: an answer that rested only on lost evidence can keep a choice counting. The default ("Evidence that's missing ... is Unknown") points to the safe result, but the two answer rows suggest that other answers survive.
- Fix: change the last row to "Any other answer of the developer's, if they don't say they remember it".

**M8. The question about other sources can wait for the next run with no crash.**
- Words: "**Before another run starts**, the developer also says whether any other listed source holds or describes the same content".
- Case: E10.
- Consequence: the message that describes the client's code stays stored after the run that found the code. If no other run follows, it stays for good. The text allows that only after a crash, and for limit 23. It isn't used in between, so this is about keeping content and not using it.
- Fix: "Before the run ends, the developer is asked whether any other source ... No other run starts until they answer."

**M9. A record that's gone from one source and still readable in another has two results.**
- Words: "A record of the choice: It stops counting", against "A confirmed copy ... is the same record in another place". Only the contribution row says "and no other source shows it".
- Case: N6. The row for a sign of an agent has the same gap.
- Consequence: Yes, Yes or No, No for the same facts. Both readings are safe for privacy and credit.
- Fix: put "and no other source shows it" in the sentence above the table, so that it covers every row.

M1, M2, M3, M5, M6, and M7 can lead to an unsafe result. M8 only delays a deletion. M4 and M9 give two results that are both safe, and I label them MATERIAL only because the definition I was given includes two different results.

### MINOR

**m1. "Correct a wrong marker" could be read as covering a mistaken human coauthor line.** Case N15. The rule that "all of it" names nothing, and the shared-commit table, both give No, so no result changes. Fix: "correct a wrong sign of an agent".

**m2. Nothing says when the method records what it found.** Words: "It finishes the four steps above if they were interrupted." Cases E1 and N13. If the power fails between finding something and recording it, the next run can't know. Fix: "It records this before it does anything else", for a source taken off the list and for a sign about a commit.

**m3. A dropped commit's copy under another ID may not be recognized once the original is gone.** Case N12. The text gives the right result, but the kept facts don't help anyone reach it. Fix: add it to limit 5, and say that the later run compares dates, since a clean cherry-pick keeps its author date.

**m4. The list of facts kept without storage leaves out things the steps keep.** Words: "four kinds of facts", against step 3's "The report keeps the earlier answers, the kind of sign, where it was found, and the date", and the part the developer named in a shared commit. Cases D7 and A4. The owner and the developer see an incomplete list. Fix: add the kind of sign and the named part.

**m5. "A copy of the same commit" doesn't say which commit, or whether a cherry-pick is included.** Cases D3 and E2. I read it as the commit that holds the content, in any confirmed copy. Fix: "a confirmed copy of the commit that holds the content".

**m6. The group is unclear after the developer settles a conflict about a commit that doesn't name them.** Words: "a new answer, which then decides the group". Case E6. The first group that fits is third party, while the new answer suggests human-authored. It counts toward nothing either way. Fix: "If the commit doesn't name the developer, the record is then third party."

**m7. The safeguard section is incomplete.** Section 4 lists what's missing: the kinds that pass every safeguard, a failed deletion, and publication. Case A1 for the first. Fix: add those lines.

**m8. Limits 13, 17, 18, and 22 still describe gaps that the procedure has closed.** For example, limit 17 says "Nothing says whether it rests on the developer's memory", and step 1 now does. The paragraph above them says they're resolved, so no result changes. Fix: remove the four, or mark each one as resolved.

## 6. Cases I found unclear

- Because of the procedure: E3 (content only).
- Because of the case: A15 (which source held the module), C13 and C14 (no date), D9 (whether the module was found), E9 (whether the excerpt shows the choice), and E10 (what the transcript showed about the commit).
