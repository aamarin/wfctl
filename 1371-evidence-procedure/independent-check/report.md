# Independent check of the evidence procedure

I read only procedure.md and cases.md. I came across no expected results for these cases. One case (C14) closely matches a worked example inside the procedure itself, in step 8.

Abbreviations: HA = Human-authored (group 6), AI = AI-assisted (group 5), U = Unknown (group 7), U-conflict = group 1, TP = Third party (group 2), U-identity = group 3, U-shared = group 4. J = judgment, C = coding.
Assumption for all cases: the commit's author address is identified as the developer's unless the case says otherwise. Without that, cases with no answer would be U-identity instead of U or AI.

## 1. The given cases

### Set A

| ID | Group | J | C | Content | Deciding rule |
| --- | --- | --- | --- | --- | --- |
| A1 | HA from memory, record unsupported | No | No | Read stops. Module content, temporary copy, excerpts, notes, and saved session text deleted at once. Only a limit can stay. Original files untouched | Step 1, never permitted; step 8 row 1; step 7 "Any group / No" |
| A2 | HA throughout | Yes, then No after withdrawal | Yes, then No | Used as the client's answers allow. On withdrawal, set aside: not read, counted, sent, or shared. Deleted when storage time runs out. Comes back only with new permission | Step 8 row 2 |
| A3 | U-shared | No | No | Unchanged | Step 3 group 4 |
| A4 | HA, named part only | Yes | Yes, named part only | Unchanged | Step 3 group 6; step 7 |
| A5 | Code HA (unsupported); message HA (supported) | Yes | No | Message excerpt kept while storage lasts | Step 8 row 4; step 7 "can't stand in for code that's gone" |
| A6 | Code HA (supported by excerpt); message HA (unsupported) | Yes | Yes | Code excerpt kept while storage lasts | Step 8 row 4; step 7 |
| A7 | Before: AI. After: U | Yes, then No | No, No | Transcript set aside, deleted when storage runs out. The sign stays as a limit | Step 3 groups 5 and 7; step 8 row 2 |
| A8 | AI before and after | Yes, Yes | No, No | As A7. The answer from memory stays | Step 3 group 5; "states it from memory" |
| A9 | U-conflict before and after | No, No | No, No | As A7. The sign stays as a limit | Step 3 group 1, "including one whose source is gone" |
| A10 | U-conflict | No | No | Private part deleted at once. A limit with kind, source, and date stays | Step 1; step 8 limits; step 3 group 1 |
| A11 | Code HA (unsupported); message HA (supported) | Yes, if the message shows the choice | No | Code content deleted at once. Message usable, since it was cleared | Step 1, both bold rules; step 7 |
| A12 | HA for the named part, unsupported | No | No | Colleague's excerpt kept while storage lasts, but supports nothing for the developer | Step 8, "an excerpt of a colleague's part doesn't support the developer's" |
| A13 | U-shared before and after | No | No | Transcript set aside, then deleted. Limit stays | Step 3 group 4 |
| A14 | Code U; message U | No | No | Message excerpt kept while storage lasts. Transcript set aside. Limit stays. (Before the withdrawal: AI, J Yes through the message) | Step 3 group 7; step 8 |
| A15 | Code U-conflict; message U-shared (pick) | No (pick) | No | Client module deleted at once with everything derived. Transcript set aside. Message excerpt kept while storage lasts; if it's about the same change as the module, held back until cleared and deleted at the end of the run without an answer | Step 3 groups 1 and 4; steps 1 and 8 |

### Set B

| ID | Group | J | C | Content | Deciding rule |
| --- | --- | --- | --- | --- | --- |
| B1 | U-shared | No | No | Unchanged | Step 3 group 4, "A sign of an agent doesn't change that" |
| B2 | U-shared | No | No | Unchanged | Step 3 group 4, "neither does the developer saying that an agent wrote it" |
| B3 | U | No | No | No transcript content left. Limit stays | Step 3 group 7; step 8 row 4 |
| B4 | AI | Yes | No | Excerpt kept while storage lasts. When it goes, the result is B3 | Step 8 row 4; group 5 |
| B5 | Before: HA. After: U-conflict | Yes, then No | Yes, then No | Transcript set aside, then deleted. Limit stays | Step 1 (answer rests on what was shown); step 8, "an answer that settled a conflict" |
| B6 | HA | Yes | Yes | As B5. The new answer lifts the limit | Step 8, "Only a new answer ... lifts it, after they're told what it is" |
| B7 | Code HA (unsupported); message HA (held, then gone) | No during, No after | No, No | Code deleted at once. Message held, not sent to a model, then deleted when the run ends | Step 1, held-back words |
| B8 | Code HA; message HA; both unsupported | No | No | Message deleted with the part | Step 1, held-back words |
| B9 | U (AI before the withdrawal) | No (Yes before) | No | Transcript set aside, then deleted. Limit stays | Step 1, "rests on that source unless they say they remember it"; step 8 |
| B10 | AI | Yes | No | Transcript set aside. Answer stays | Same rule, memory branch |
| B11 | Comment HA; colleague's code TP | Yes | No | Unchanged | Step 2 item 4; step 7 row 2 |
| B12 | During: AI. After: U | Yes, then No | No, No | Transcript content deleted when the run ends. Limit stays. Commit source unaffected | Step 8 row 5 |

### Set C

| ID | Group | J | C | Content | Deciding rule |
| --- | --- | --- | --- | --- | --- |
| C1 | AI | No | No | Unchanged | Step 4 row 4 |
| C2 | U-conflict | No | No | Unchanged | Step 3 group 1 |
| C3 | HA | Yes | Yes | Unchanged. Report keeps the earlier answer and sign | Step 3, settling a conflict |
| C4 | U | No | No | Unchanged | Step 3 group 7 |
| C5 | HA | No | No | Unchanged | Step 4, two answers disagree |
| C6 | AI | Yes, only that they turned down the queue | No | Unchanged | Step 4 row 3, no reason |
| C7 | TP | No | No | Unchanged | Step 3 group 2; step 7 table |
| C8 | U-conflict | No | No | Unchanged | Step 3 group 1, last clause |
| C9 | U-identity | No | No | Unchanged | Step 3 group 3 comes before 5 |
| C10 | None assigned: not read (Unknown by default) | No | No | Nothing read or kept | Step 1 rule 1, "even if it's public" |
| C11 | None assigned: not read (Unknown by default) | No | No | Module not read. If it can't be separated, the source isn't read either | Step 1 rule 1 |
| C12 | None assigned this run (Unknown by default) | No (pick) | No (pick) | Nothing read this run. Items from the approved run aren't mentioned by the text | Step 1 rule 2 |
| C13 | HA | No | No | Transcript gone, nothing to keep | Step 8, part of an answer; step 7 condition 1 |
| C14 | HA | Yes, about the solution only, not the reason | Yes | Transcript content gone except stored excerpts | Step 8 example |
| C15 | First choice HA (supported); second HA (unsupported) | First Yes, second No | First Yes if the excerpt is of the code; second No | Excerpt kept while storage lasts | Step 8, "One kept for one choice supports no other choice" |

### Cases with two readings, or where I filled a gap

- **A11.** The case doesn't say that the message shows the choice. I assumed it does, because a record is "a place where it shows up". If it doesn't, judgment is No.
- **A15.** Is the message covered by the commit's human coauthor line? "If the record names another person as an author, such as on a coauthor line" speaks of a record, and the line belongs to a commit, which is two records. Reading 1: it covers the message, and the developer named only a part of the code, so the message is U-shared and judgment is No. Reading 2: the message is the developer's, HA, supported by the excerpt, so judgment is Yes. I pick reading 1, because of the Unknown default. The case also doesn't say whether the message is about the same change as the client's module. If it is, it's held back and judgment is No in both readings until it's cleared. Coding is No in every reading.
- **B1.** Group 1 opens with "the evidence names different writers", which fits a human and an agent on one commit. Its list ("That's ...") doesn't include that, and group 4 names it. I pick group 4. The counts are the same.
- **B5.** The cases file's default says the developer answers "from memory". If that covered the second answer, the result after the withdrawal would stay Yes/Yes. I pick conflict, because the answer followed a showing of the transcript and nobody said they remember, and B6 adds "from memory" explicitly.
- **B9.** Group 5 says "or the developer says an agent wrote it" without limiting it to answers still supported. Read alone it gives AI and judgment Yes. The support rule above step 1 decides it, so I pick U.
- **C6.** The default says the developer proposed the solution. I treated the case as replacing that. If it stayed, the agent's list would show the cron job first, and the whole choice would be in conflict (No).
- **C10 to C12.** The text gives no group for a record that was never read. I used the Unknown default. An answer from memory could give HA. The counts are the same.
- **C12.** If the earlier, approved run had already counted this choice, the text doesn't say whether it still counts now. See problem 8.

## 2. My own cases

**O1. Human coauthor, code gone.** A colleague is the commit's git author and the developer has identified them. The developer is on the coauthor line and names the part they wrote without an agent, which shows the choice. The code is gone, and an excerpt of the developer's part is stored.
Result: three readings. TP, because "the developer has identified the author as someone else". U-conflict, because the developer's answer "names someone other than the third party identified as the author". HA for the part, because of group 6. The first two give No/No and the third gives Yes/Yes. By "the first group that fits" I pick U-conflict, No/No. **Not clearly right:** the same facts with the two names swapped give Yes/Yes (A4 with an excerpt).

**O2. Human coauthor, lost sign.** The developer names lines 1 to 39 as theirs without an agent, and they show the choice. A line-level note says an agent produced lines 40 to 80, the colleague's part. The note's source is withdrawn.
Result: by the letter, "I wrote it" beside a sign of an agent is U-conflict, No/No, before and after. A second reader can say that the evidence doesn't name different writers for the same lines, so it's HA, Yes/Yes for lines 1 to 39. I pick No/No. **Safe, but unclear.** The loss itself changes nothing in either reading, which is right.

**O3. Never-permitted content, code gone.** In run 1 the developer's repository is read, and an excerpt of a commit message that shows the choice is stored. The code is then lost. In run 2, a client's private module that nobody listed turns up in a copy of the same change.
Result: the module is deleted. "Words found beside that part are held back" doesn't say whether an excerpt stored by an earlier run is held. Held: No/No until cleared, deleted at the end of the run. Not held: Yes/No, and the excerpt stays stored and can go to a model. I pick held. **Wrong on the second reading:** a description of the client's part is kept only because the message was read first.

**O4. Human coauthor, code gone.** The code is gone. One stored excerpt covers both people's parts, and only the colleague's part shows the choice. The developer wrote the message alone, and its stored excerpt shows the choice.
Result: judgment Yes through the message. Coding: the step 7 table says human-authored, supported, code, so Yes. The text only says the claim "covers only the part the developer named". The requirement that the developer's part "has to be what shows the choice" is written only under judgment. Using group 6 ("nothing in the rest is credited to them") and step 8, I pick coding No. **Right on my reading, wrong on the table's:** the colleague's code would be credited.

**O5. Lost sign, code gone.** A commit has an agent's coauthor line. The developer says an agent wrote the code and that they typed the message themselves. The repository is gone, and an excerpt of the message, without the coauthor line, is stored.
Result: code is U or AI and unsupported. If the coauthor line covers the message too, the message is U-conflict and judgment is No. If it covers only the code, the message is HA and judgment is Yes. Coding is No. I pick No. **Unclear:** the count depends on the reader.

**O6. Order of losses: human coauthor, lost sign, code gone.** The developer named their part and settled a conflict after seeing a transcript. An excerpt of their part is stored. The transcript is withdrawn and the repository is deleted, in either order.
Result: if they said they remember, HA and Yes/Yes for the part in both orders. If not, U-conflict and No/No once the transcript is gone, in both orders. **Right.**

**O7. Never-permitted content, human coauthor, lost sign.** The only sign of an agent is in a client's module that was never permitted. The commit names a colleague, and the developer names their part.
Result: the module is deleted, the limit stays, U-conflict, No/No. After the developer is told the kind, source, and date and answers again from memory: HA, Yes/Yes for their part. **Right.** Deleting the content doesn't clear the conflict.

**O8. Never-permitted content, code gone.** As A11, in a repository that the source list marks as personal. The developer has two other personal choices that count, and never lists the client's part afterwards.
Result: the choice counts for judgment, but its side is unclear. "Which side a source is on comes from the developer's own source list" gives personal, so there are three and it's a candidate. "A choice with any record on the professional side belongs to that side" gives professional, so there are two and it's an observation. I pick professional. **Unclear:** the level depends on the reader.

**O9. Never-permitted content, code gone.** The developer's own file, in the same commit as the client's unlisted module, has a code comment that explains how the client's module works. An excerpt of that file is stored, and then the repository is deleted.
Result: the module is deleted. The held-back rule covers "words", with a commit message and a review comment as examples, and step 2 treats code as a separate kind of record. By the letter the code excerpt isn't held, counts Yes/Yes, and can go to a model. **Wrong result:** private content is kept without permission, and the same sentence in a commit message would have been held.

## 3. Problems

### Material

1. **A coauthor line belongs to a commit, but the rules judge records.** "The code and the message of one commit are two records", and "If the record names another person as an author, such as on a coauthor line". Nothing says whether the line covers the code, the message, or both. Cases: A15 and O5. Judgment is Yes or No depending on the reader. It applies to agent lines and human lines.
2. **"The author" isn't defined when a record has two people.** Group 2: "if the developer has identified the author as someone else". Group 1: "any answer that names someone other than the third party identified as the author". Case: O1 gives group 1, 2, or 6.
3. **A sign about someone else's lines.** Group 1: "'I wrote it' beside a sign of an agent" and "looks at every sign of an agent" don't say whether the sign has to be about the part the developer claims. Case: O2.
4. **Words stored before the private part turned up.** "Words found beside that part are held back until the developer clears them." It doesn't say whether that reaches excerpts from an earlier run. Case: O3. The order of events changes what's kept.
5. **The held-back rule leaves out code and code comments.** "Words found beside that part ... A commit message or a review comment about the same change can describe the part". Case: O9. Permitted code in the same change can describe the private part and isn't held.
6. **Coding lacks the condition judgment has for a human coauthor.** Judgment: "the part the developer wrote has to be what shows the choice." Coding: "the claim covers only the part the developer named." The table has no row for shared code. Case: O4. Group 6 and step 8 point to the right answer, but the table alone credits the colleague's code.
7. **An unlisted part has no side.** "Which side a source is on comes from the developer's own source list" against "A choice with any record on the professional side belongs to that side." Case: O8.
8. **Results from an earlier approved employer run.** "The developer approves each run that reads anything an employer owns. An earlier approval doesn't carry over." Step 8's table has no row for a run that wasn't approved. Case: three employer choices counted and stored in an approved run, then a later run without approval. One reader keeps the candidate because nothing was lost. Another drops it, because what isn't covered is Unknown. It's material only because the counts differ. Neither reading exposes content. C12 depends on it.

### Minor

9. **What stays after never-permitted content is deleted.** "Only a limit can be left" against "The method keeps four kinds of facts without storage", which includes commit IDs and structured answers. Case: A1, whether the commit ID and the developer's answers stay. The counts don't change.
10. **A contrary choice kept as a limit needs more than the text allows.** "A limit holds its kind, source, and date, and none of the content." Case: a contrary choice found in a client's never-permitted module. To work, the limit has to say which preference it contradicts, and that says something about the client's code. It's the closest minor item to a privacy problem. It doesn't change the count of three.
11. **Two losses on one part.** "An item that came from several parts follows the strictest row that applies to any of them" doesn't cover one part with two losses. Case: access is withdrawn, then the source is deleted while an excerpt is stored, so rows 2 and 4 both apply. "A source comes back only if the permission is granted again" still gives No in either order. "Strictest" isn't defined either.
12. **The strictest-row sentence and copies.** Case: a clean cherry-pick in two repositories, and one is deleted. "While step 8 says that a source still supports it" gives supported. The strictest row, if applied to a record, gives unsupported. The first is the plain reading.
13. **A part written with an agent, beside a human coauthor.** Group 4 needs the part "they wrote themselves without an agent", and says that otherwise nothing "shows which part is the developer's". Case: "I did the parser with an agent, and she did the rest" does show it, but stays U-shared. An agent-written commit with no coauthor counts for judgment. The result is only too strict.
14. **Group 5's second half has no support condition.** "or the developer says an agent wrote it". Case: B9. The general rule fixes it, but a reader of step 3 alone gets judgment Yes.
15. **Group 1's opening is wider than its list.** "the evidence names different writers" against the list after "That's". Case: B1. No change in counts.
16. **No group for a record that wasn't read.** Cases: C10 to C12. No change in counts.
17. **Whether a coauthor owns their part.** "A part is anything with its own owner." Case: A12 stores a colleague's code from the developer's private repository. The text doesn't say whether writing it makes the colleague an owner who has to answer finding 7's questions.
18. **Whether a list counts as showing a source.** Step 2's list shows "what the source says they contributed", and step 1 says an answer rests on a source they were shown "unless they say they remember it". Case: a yes given from a list whose description came from a transcript. "So the method asks" covers it if the question is always asked.

## Overall

The main rules held up. In the 42 given cases, no reading credits an agent's work to the developer or lets code that's gone support a coding claim. No loss made a choice start counting, and swapping two losses changed nothing. The two exceptions that the text itself declares weren't tested. The weak spots are records shared by two people or split between code and message (1, 2, 3, 6), and what surrounds never-permitted content (4, 5, 7).
