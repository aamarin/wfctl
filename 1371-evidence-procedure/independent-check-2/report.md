# Independent check of the evidence procedure

Files read: procedure.md and cases.md in this folder, nothing else. No expected result was seen. The agent's start-up context did show commit subjects and approval notes saying that an earlier check found four gaps and that shared authorship and private content were then made conservative. It showed no case results.

"Yes/No" below means Judgment/Coding. Known limits 10 and 11 and finding 1 are cited by the procedure but aren't in the file, so they weren't checked.

## 1. The 51 cases

### Set A

| Case | Group | Judgment | Coding | Content, and the deciding words |
| --- | --- | --- | --- | --- |
| A1 | Human-authored by the developer's answer, but unsupported | No | No | The read stops. The method deletes the module's content and everything from it right away. Other records of the change are held back. Step 8, row 1: supports "No" |
| A2 | Human-authored | Yes, then No | Yes, then No | After the withdrawal: set aside, deleted when the storage time runs out |
| A3 | Unknown, shared authorship | No | No | Kept under its permissions |
| A4 | Contribution: Human-authored. Rest: Unknown, shared | Yes | Yes, named part only | Kept |
| A5 | Human-authored, both records | Yes, from the message | No | Message excerpt kept while storage lasts. "A message that survives can't stand in for code that's gone" |
| A6 | Human-authored, both records | Yes | Yes | Code excerpt kept while storage lasts |
| A7 | Before: AI-assisted. After: Unknown (group 7) | Yes, then No | No, No | Transcript set aside, deleted when storage runs out. The sign stays as a limit |
| A8 | AI-assisted before and after | Yes, Yes | No, No | As A7. The answer rests on memory |
| A9 | Unknown, in conflict, before and after | No | No | As A7. "A lost sign still contradicts" |
| A10 | Unknown, in conflict | No | No | The part's content deleted when found. Only the sign's kind, source, and date stay |
| A11 | Code: Human-authored, unsupported. Message: Human-authored | Yes, from the message | No | Code content deleted when found. Message used and kept as before |
| A12 | Contribution: Human-authored, unsupported. Rest: Unknown, shared | No | No | Excerpt kept, but it "doesn't support the developer's contribution" |
| A13 | Unknown, shared authorship, before and after | No | No | Transcript set aside, then deleted |
| A14 | Unknown (group 7), both records | No | No | Transcript set aside. Message excerpt kept |
| A15 | Contribution: Unknown, in conflict. Rest: Unknown, shared | No | No | Transcript set aside. Module deleted when found. Message excerpt kept, or held back if the module is in the same change (the case doesn't say) |

### Set B

| Case | Group | Judgment | Coding | Content, and the deciding words |
| --- | --- | --- | --- | --- |
| B1 | Unknown, shared authorship | No | No | Kept |
| B2 | Unknown, shared authorship | No | No | Kept. Group 1 says an answer that an agent wrote it changes nothing |
| B3 | Unknown (group 7) | No | No | Nothing stored from the transcript. The sign stays as a limit |
| B4 | AI-assisted | Yes | No | Transcript excerpt kept while storage lasts |
| B5 | Before: Human-authored. After: Unknown, in conflict | Yes, then No | Yes, then No | Transcript set aside. See the note below |
| B6 | Human-authored | Yes | Yes | Transcript stays set aside. "Only a new answer from the developer lifts it" |
| B7 | Message: Human-authored, held back. Code: unsupported | No | No | Message held back in the run and not sent or shared, then deleted at the end with everything made from it. Code content deleted when found |
| B8 | Same as B7 | No | No | Message and everything made from it deleted right away |
| B9 | Unknown (group 7) | No | No | Transcript set aside. The answer rested on it |
| B10 | AI-assisted | Yes | No | Transcript set aside |
| B11 | Comment: Human-authored. Code: Third party | Yes | No | Kept |
| B12 | In the run: AI-assisted. After: Unknown (group 7) | Yes, then No | No, No | Transcript content deleted when the run ends. Sign stays as a limit |

B5 note: the case doesn't say whether the developer said they remember. Step 1 says an answer given after seeing a source rests on it "unless they say they remember it", so the settlement lapses. If the case's general "from memory" default is applied to it, the result after is Yes/Yes. I pick No/No. The unclear part is the case, not the procedure.

B9 note: group 5 says "or the developer says an agent wrote it" with no support condition, so a reader could keep AI-assisted (Yes/No). Step 8's sentence on answers that rest on a lost source decides it: No/No.

### Set C

| Case | Group | Judgment | Coding | Content, and the deciding words |
| --- | --- | --- | --- | --- |
| C1 | AI-assisted | No | No | Kept. Agreeing with a proposal supports nothing |
| C2 | Unknown, in conflict | No | No | Kept |
| C3 | Human-authored | Yes | Yes | Kept, with the earlier answers and the sign in the report |
| C4 | Unknown (group 7) | No | No | Kept |
| C5 | Human-authored | No | No | Kept. The shaping conflict stops the whole choice |
| C6 | AI-assisted | Yes, only that they turned down the queue | No | Kept. No claim that they prefer cron jobs |
| C7 | Third party | No | No | Kept |
| C8 | Unknown, in conflict | No | No | Kept. The answer names someone other than the identified author |
| C9 | Unknown, unrecognized identity | No | No | Kept. Not coauthored, since the commit doesn't name the developer |
| C10 | None, not read | No | No | Nothing read, nothing to delete |
| C11 | None, not read | No | No | Nothing read. Other records of the change are held back |
| C12 | None in this run, not read | No | No | Nothing read. The text doesn't say whether evidence from the approved run still counts (problem 3) |
| C13 | Human-authored | No | No | Nothing left of the transcript. The shaping answer lost its support |
| C14 | Human-authored | Yes, the solution only | Yes, the solution only | The claim about the reason goes |
| C15 | Human-authored | First Yes, second No | First Yes if the excerpt is code, second No | Excerpt kept for the first choice only |

### Set D

| Case | Group | Judgment | Coding | Content, and the deciding words |
| --- | --- | --- | --- | --- |
| D1 | Contribution: Human-authored. Rest: Unknown, shared | Yes | Yes, their part only | Excerpt kept while storage lasts |
| D2 | Contribution: Unknown, in conflict, before and after | No, No | No, No | Note set aside. "whichever lines the sign is about" |
| D3 | Message: Human-authored, held back | No, unless cleared | No | Module deleted when found. Excerpt held back in run 2, deleted at its end unless the developer says it gives nothing away. If cleared: Yes/No, and kept |
| D4 | Named code and message: Human-authored. Rest: Unknown, shared | Yes, from the message | No | Both excerpts kept while storage lasts |
| D5 | Code: AI-assisted, unsupported. Message: Unknown, in conflict | No | No | Excerpt kept. The coauthor line is a sign on the message too, and it outlives the repository |
| D6 | Remembers: contribution Human-authored. Doesn't: Unknown, in conflict | Yes / No | Yes, their part / No | Same in both orders. Transcript set aside, excerpt kept |
| D7 | Now: contribution Unknown, in conflict. After: Human-authored | No, then Yes | No, then Yes, their part | Module deleted when found. If the module is in the same commit, the contribution also has to be cleared first, or it stays No/No. The case doesn't say |
| D8 | As A11 | Yes | No | As A11. Level: Candidate. See the note below |
| D9 | Held back | No | No | Excerpt held back once the module is found. Deleted right away when the developer says it gives something away, or at the end of the run with no answer |

D8 note: there are two readings. (1) "Which side a source is on comes from the developer's own source list", and that list says personal, so there are three personal choices: Candidate. (2) A client's code is a record on the professional side, or its side is Unknown because nobody listed it, so there are two personal choices: Observation. I pick (1), since it's the only sentence that says how the side is set.

## 2. New cases

**E1. Never-permitted part, crash, two runs, order.** Run 1 stored a note about a client's module without anyone noticing. Run 2 finds that the module was never permitted, and crashes before deleting anything. The developer never runs the method again.
By the text: the temporary copy stays until "the developer deletes the folder". The note from run 1 isn't in that folder and wasn't being held back, so no sentence tells even a later run to finish deleting it. No/No. The count is right. The content result is wrong.

**E2. Never-permitted part, two runs, another change, code gone.** Run 1 stored an excerpt of a commit message from change Y, which explains how a client's module works but doesn't edit it. The repository is deleted. Run 2 finds the module in a copy of change X, and the method notices that the excerpt describes it.
By the text: two results. "Anything else that the developer or the method notices describes the part" holds it back. "Items from other changes aren't affected" keeps it in use. I pick held back, since the numbered rule is more specific. The second reading is wrong and keeps private material.

**E3. Coauthored commit, permission withdrawn, later run, same change.** A client permits its module, run 1 reads it, and the client then withdraws access. Run 2 reads a fork with a newer coauthored commit that edits the module and also holds a function the developer names as theirs, which shows the choice.
By the text: two results for the module's new code. "If a part without what it needs turns up during a read" deletes it at once. "A part that was permitted once follows step 8 instead" sets it aside until the storage time runs out. The same split decides the named function: held back until cleared (No/No), or used at once (Yes/Yes for that function). I pick deletion and holding back, since this content was never permitted. The other reading is wrong.

**E4. Permission withdrawn, message in the same change, code gone.** A client permitted its module. An excerpt of the developer's commit message that explains the module is stored and shows the choice. The repository is deleted, then the client withdraws access.
By the text: two results. The message is the developer's own record and nothing holds it back for a part that was permitted once: Yes/No, still sent to a model. Or it's derived material, "anything that quotes, paraphrases, or describes a source's content", so it's set aside: No/No. I pick set aside. Nobody is told to ask the developer which it is.

**E5. Coauthored commit, agent sign, never-permitted part, two runs, code gone.** A commit names a colleague and an agent. In run 1 the developer names one function, and its excerpt is stored. The repository is deleted. Run 2 finds a never-permitted module in a copy of the same commit. The developer clears the excerpt, and later is told about the sign and answers again from memory.
By the text: held back and in conflict, No/No. After clearing only, still in conflict, No/No. After both, Yes/Yes for that function. Clearing and settling in the other order gives the same end. Module deleted when found. Clear and right.

**E6. Commit that names only a colleague, code gone, order.** A colleague is the only named author and is identified. The developer says "I wrote the first half", sees both sides, and says it again. The only stored excerpt shows the colleague's half, which shows the choice.
By the text: the commit isn't coauthored, since it doesn't name the developer. So the contribution rules don't apply. It starts in conflict. Then "a new answer, which then decides the group" can be read as Human-authored for the whole record, which gives Yes/Yes on the colleague's code. Or the answer isn't "I wrote it", so it's Unknown: No/No. I pick Unknown, from the default. The first reading is wrong.

**E7. Never-permitted part, two runs, confirmed preference.** Run 1 counted three choices, one of them only in a client's module nobody had listed, and the developer confirmed the preference. Run 2 finds the module.
By the text: content, notes, and wording from it are deleted, and that choice is No/No. "After a loss, every preference is recounted", but row 1 says "Nothing was lost". I pick recounted, down to an observation, because a candidate needs three choices that count. That's right, but a literal reader could leave it confirmed.

**E8. Agent sign, transcript lost, order.** The developer said "I wrote it" after seeing a transcript, and didn't say they remember. The transcript is lost. A later run finds an agent's coauthor line.
By the text: if the sign is found first and the transcript lost second, it's a conflict: No/No. In the order above, a reader could say that the answer had already lapsed, so only the sign is left: AI-assisted, Yes/No. I pick conflict in both orders, because a limit is "anything that stops a choice from counting" and the structured answer is kept. Right on that reading.

**E9. Coauthored by the developer's own answer, code gone.** A commit names only the developer, who said a colleague wrote part of it. The code is gone, and an excerpt of the code is stored. After being told about that earlier answer, they say from memory that they wrote all of it.
By the text: "If they say they wrote everything in the commit ... It stays Unknown" gives No/No. "Only a new answer from the developer lifts it" gives Yes/Yes. I pick No/No, since the sentence about coauthored commits is more specific. It's safe, though its reason ("that disagrees with the commit") isn't true here.

**E10. Coauthored commit, private code pasted in a session.** A client's private code, never permitted, was pasted into an agent session. A commit from that session names a human coauthor. The developer names the message as theirs, and it describes the client's code.
By the text: the pasted code is deleted when found, and the session is held back. The commit isn't part of "the same change", since for a pasted part "it means that session". So the message is used unless someone notices what it describes. If the session shows an agent producing the commit, the sign puts the message in conflict: No/No. If not: Yes/No, and the message is stored and sent to a model. That last result is wrong.

## 3. The six properties

| Property | Result | Why |
| --- | --- | --- |
| (a) Deleted when found, nothing to run, originals untouched | Fails | E1. After a crash with no later run, the developer has to delete the folder. E3 can also keep new content set aside. Originals are never touched |
| (b) Withdrawn differs from never permitted | Holds, with an unclear border | A1 and A2 differ. E3 shows content that fits both |
| (c) Coauthored counts only through a named contribution | Holds for commits the text calls coauthored | A3, A4, A12, B1, B2, D1, D2, D4. E6 is shared work that the definition misses |
| (d) A loss never makes a choice count | Holds | Tried on signs, conflicting answers, dates, sides, constraints, and links. E8 is the only doubtful one |
| (e) Two losses in either order agree | Holds | Tried access with storage, repository with transcript, source with storage, and a supporting choice with a contrary one |
| (f) Independently safe evidence is kept | Fails in part | D3 with no answer deletes a safe excerpt for good, since its repository is gone. This looks like a deliberate trade |

## 4. Problems

MATERIAL follows the brief's definition. "Plain" means the words lead there directly. "Second reading" means a careful reader could go there, though I pick the safe result.

| # | Severity | Sentence | Case | Wrong or double result | One-line fix |
| --- | --- | --- | --- | --- | --- |
| 1 | MATERIAL, plain | "If no run follows, the developer deletes the folder." | E1 | Never-permitted content outlives a crash and waits for the developer. Items outside the folder have no cleanup at all | Have something other than the developer or the next run finish every pending deletion |
| 2 | MATERIAL, contradiction | "Items from other changes aren't affected." against "Anything else that the developer or the method notices describes the part." Also "For a part pasted into an agent session, it means that session." | E2, E10 | A description of a never-permitted part is held back or kept in use. A commit made from a session with pasted code isn't covered unless noticed | Say that items from other changes are unaffected unless they describe the part, and add commits made from the session |
| 3 | MATERIAL, contradiction | "A part that was permitted once follows step 8 instead." against "If a part without what it needs turns up during a read" | E3, C12 | Content first read after a withdrawal, or in a run the employer rule didn't approve, is deleted or set aside. Step 8 has no row for a run that wasn't approved | Decide by whether the content was permitted when it was read, not by the part |
| 4 | MATERIAL, second reading | "A part that was permitted once follows step 8 instead." against "It's anything that quotes, paraphrases, or describes a source's content" | E4 | After a withdrawal, the developer's message describing the part is still used and sent to a model, or set aside. Changes the count | Say whether the developer's own words about a withdrawn part are set aside |
| 5 | MATERIAL, second reading | "it names the developer and another person as authors ... or it names only the developer" | E6 | Shared work under a colleague's name alone isn't coauthored, so a settled answer about half could credit the whole commit | Count a commit as coauthored whenever the names and the answers give more than one person |
| 6 | MINOR, borderline | "Which side a source is on comes from the developer's own source list" | D8 | Candidate or Observation. The choice counts either way, but the level changes, and not listing the client's part gives the stronger result | Say which side a part with another owner is on |
| 7 | MINOR | "After a loss, every preference is recounted." with "Nothing was lost" in row 1 | E7 | A literal reader skips the recount | Recount after any row of the table applies |
| 8 | MINOR | "If they say they wrote everything in the commit, they haven't named a contribution" | E9 | A corrected answer can't lift the developer's own earlier one, or can | Limit the sentence to commits that name another person |
| 9 | MINOR | "Code they point out" beside "Everything in the commit" | A4 with "all the code" as the answer | "Everything" is refused and "all the code" is accepted, though both leave the coauthor no code | Say which one "all the code" is |
| 10 | MINOR | "An item that's held back supports nothing" | B7, B8 | It doesn't say that a deleted item supports nothing, though its original is still readable. Only "Used" in the first row implies it | Say that only a cleared item supports a choice |
| 11 | MINOR | "The conflict group looks at every sign of an agent, including one whose source is gone." | E8 | Says it for signs and not for a lapsed "I wrote it", so order seems to matter | Say the same for the developer's answers |
| 12 | MINOR | "what the source says they contributed" against "it doesn't suggest an answer" | A3 on a list | A list can put a contribution in front of the developer to confirm | Leave that column out for coauthored commits |
| 13 | MINOR | "Only a limit can be left" against "The method keeps four kinds of facts without storage" | A1 | Unclear whether commit IDs and structured answers about a never-permitted part stay. No count changes | Say which of the four stay |
| 14 | MINOR | "Nothing yet / Held back / Deleted" | D3 | Safe evidence whose source is gone is lost for good if the developer doesn't answer in time | Accept it openly, or warn before the run ends |
| 15 | MINOR | "Storage withdrawn, or its time runs out / No" beside "Storage never granted / Only during the run that reads it" | A6 with storage withdrawn and the repository still readable | The same state, access without storage, gives support during a run in one row and none in the other | Give both rows the same answer for a new read |
