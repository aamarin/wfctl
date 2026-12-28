# Independent check, part 1

I worked from two files only: procedure.md and cases.md. I ran no git, gh, or wfctl command, used no network, and read no real history.

**What my start-up context mentioned.** It held a coordinator's message saying that a check of commit b2cd1f10 was approved. That message mentions nine earlier material findings without listing them, two accepted decisions about restart counting and enforcement, a condition on using the finished skill with another model, and two open points (the privacy risk and session cleanup). The branch's recent commit subjects say that an earlier, smaller version of the rules failed its check. I saw no expected results. I didn't use any of this to work out a result. Problem N9 touches the same subject as the message about other models, but it comes from the procedure's own words.

## Result in short

- I worked out 76 given cases and 18 of my own.
- I found 10 MATERIAL problems. Five could cause harm (M1 to M5). In the other five (M6 to M10), the text allows two results and both are safe.
- I found 14 MINOR problems, four of which are only about unneeded complexity.
- Once the sources are copied, every loss I tried discards the whole run, in any order. I found no path where a client's or an employer's content that someone noticed stays in use.

## The given cases

"None" means that no claim survives, because the run was thrown away. "Run deleted" means that the whole private folder goes: copies, excerpts, notes, answers, session records, and any draft report or skill. The developer's original files are never changed. For an Excluded case, I also say what's left once the refused part is ignored.

### Set X

| Case | Status | Group | Judgment | Coding | Content, and before and after |
| --- | --- | --- | --- | --- | --- |
| X1a | Discarded | None | None | None | Private content that nobody permitted. Run deleted |
| X1b | Discarded | None | None | None | Before: human-authored, Yes and Yes. After the withdrawal: run deleted |
| X2a | Decided | Unknown, shared authorship | No | No | Kept until the run ends. "No agent" doesn't name a part |
| X2b | Decided | Named part: human-authored. The rest: Unknown, shared | Yes, if the part shows the choice | Yes, for that part only, if it shows the choice | The case doesn't say whether the part shows the choice. If it doesn't, both are No. The case is unclear, not the procedure |
| X3a | Discarded | None | None | None | The run's copy can't be read. The comment goes too |
| X3b | Discarded | None | None | None | Same as X3a. The surviving code doesn't save the run |
| X4a | Discarded | Before: AI-assisted | Before: Yes. After: None | Before: No. After: None | Run deleted at the withdrawal, repository copy included |
| X4b | Discarded | Before: AI-assisted | Before: Yes. After: None | Before: No. After: None | Same |
| X4c | Discarded | Before: Unknown, in conflict | Before: No. After: None | Before: No. After: None | Same. Losing the sign doesn't make the commit human-authored |
| X5 | Discarded | Before: Unknown, in conflict | None | None | Private content in the pull requests. Run deleted |
| X6 | Discarded | None | None | None | The harmless comment goes too |
| X7 | Discarded | None | None | None | Copy lost. Run deleted |
| X8 | Discarded | Before: Unknown, shared | Before: No. After: None | Before: No. After: None | Run deleted at the withdrawal |
| X9 | Discarded | None | None | None | The first loss discards the run, and the second changes nothing. The other order gives the same result |
| X10 | Discarded | Before: the named part is in conflict | None | None | Any one of the three events is enough, in any order |

### Set A

| Case | Status | Group | Judgment | Coding | Content, and before and after |
| --- | --- | --- | --- | --- | --- |
| A1 | Discarded | None | None | None | Client material turned up. Run deleted |
| A2 | Excluded (step 1, condition 1) | None | No | No | A client owns part of the repository, so the whole repository is left out, even with the client's permission. If it was read by mistake, the run is discarded |
| A3 | Decided | Unknown, shared | No | No | Kept until the run ends |
| A4 | Decided | Named part: human-authored. The rest: Unknown, shared | Yes | Yes, for the named part only | Kept until the run ends |
| A5 | Discarded | None | None | None | The copy is gone, and a stored excerpt can't stand in for it. The excerpt is deleted |
| A6 | Discarded | None | None | None | Same as A5 |
| A7 | Excluded (step 1, condition 3: transcripts) | What's left: Unknown (group 7) | No | No | The transcript is never read, so its withdrawal changes nothing. Before and after are the same |
| A8 | Excluded (transcripts) | What's left: AI-assisted, from the developer's answer | Yes | No | Same before and after |
| A9 | Excluded (transcripts) | What's left: human-authored | Yes | Yes | The procedure never sees the sign, so the result rests on the developer's answer |
| A10 | Discarded | Before: Unknown, in conflict | None | None | Private content turned up. Run deleted |
| A11 | Discarded | None | None | None | The message goes too, whatever the developer said about it |
| A12 | Discarded | None | None | None | Copy lost. Without that loss, the result would be No and No, because the excerpt shows only the colleague's part |
| A13 | Excluded (transcripts) | What's left: Unknown, shared | No | No | Same before and after |
| A14 | Excluded (transcripts), and Discarded because the code is gone | None | None | None | Run deleted, excerpt included |
| A15 | Discarded, and the transcript is refused | None | None | None | The lost code or the client's module is enough on its own |

### Set B

| Case | Status | Group | Judgment | Coding | Content, and before and after |
| --- | --- | --- | --- | --- | --- |
| B1 | Decided | Unknown, shared | No | No | The agent's line doesn't move it to another group |
| B2 | Decided | Unknown, shared | No | No | Group 1 says that the developer naming an agent changes nothing |
| B3 | Excluded (transcripts) | What's left: Unknown (group 7) | No | No | Same before and after |
| B4 | Excluded (transcripts, and stored excerpts) | What's left: Unknown (group 7) | No | No | An excerpt of a transcript is refused like the transcript |
| B5 | Excluded (transcripts) | What's left: human-authored | Yes | Yes | Same before and after, from the developer's answer alone |
| B6 | Excluded (transcripts) | What's left: human-authored | Yes | Yes | No record of a sign is kept from a refused source |
| B7 | Discarded | None | None | None | The message is deleted with the run, straight away. There's no waiting state |
| B8 | Discarded | None | None | None | Same as B7 |
| B9 | Excluded (transcripts) | What's left: AI-assisted, from the answer | Yes | No | If the answer came only from the refused transcript, I'd treat it as no answer, which gives Unknown, No and No. The case is unclear about that |
| B10 | Excluded (transcripts) | What's left: AI-assisted | Yes | No | The answer is from memory, so it stands |
| B11 | Decided | Comment: human-authored. Colleague's code: third party | Yes | No | Kept until the run ends |
| B12 | Excluded (transcripts, and only part of the permission was granted) | What's left: Unknown (group 7) | No | No | Same during and after the run |

### Set C

| Case | Status | Group | Judgment | Coding | Content, and before and after |
| --- | --- | --- | --- | --- | --- |
| C1 | Decided | AI-assisted | No | No | Accepting a proposal supports nothing (step 4) |
| C2 | Decided | Unknown, in conflict | No | No | Waits for the developer to settle it |
| C3 | Decided | Human-authored, once settled | Yes | Yes | If the commit is from before the AI date, its period is Unknown, and the text allows a second result, No and No. See M6. I'd pick Yes and Yes. The procedure is unclear |
| C4 | Decided | Unknown (group 7) | No | No | |
| C5 | Decided | Human-authored | No | No | The two answers put the whole choice in conflict |
| C6 | Decided | AI-assisted | Yes, only about turning down the queue | No | It's no evidence that they prefer a cron job, since they gave no reason |
| C7 | Decided | Third party | No | No | Shaping the choice isn't enough without a record of their own |
| C8 | Decided | Unknown, in conflict. Third party once settled | No | No | No and No before and after |
| C9 | Decided | Unknown, unrecognized identity | No | No | |
| C10 | Excluded (step 1, condition 1) | None | No | No | An employer's project is refused, even if it's public |
| C11 | Excluded (step 1, condition 1) | None | No | No | The whole repository is left out before any copy is made |
| C12 | Excluded (step 1, conditions 1 and 4) | None | No | No | The developer also didn't approve this run, and an earlier approval doesn't carry over |
| C13 | Excluded (transcripts) | Human-authored | No | No | Nothing the procedure accepts supports who shaped the choice |
| C14 | Excluded for the reason (transcripts). Decided for the solution | Human-authored | Yes, only that they prefer the solution | Yes, if the code shows it | No claim about the reason, before or after |
| C15 | Discarded | None | None | None | The commit is gone, so both choices and the excerpt go |

### Set D

| Case | Status | Group | Judgment | Coding | Content, and before and after |
| --- | --- | --- | --- | --- | --- |
| D1 | Discarded | None | None | None | The code is gone. If it weren't, the named part would give Yes and Yes |
| D2 | Discarded | Before: the named part is in conflict, because a sign counts "whichever lines the sign is about" | Before: No. After: None | Before: No. After: None | This assumes that the note is in a permitted source. If it's in a transcript, the case is Excluded and the note is never seen |
| D3 | Excluded (stored excerpts, more than one run). Run 2 is Discarded | None | None | None | Run 1's excerpt was deleted when run 1 ended, so run 2 never has it |
| D4 | Discarded | None | None | None | The code is gone, so the message's excerpt goes too |
| D5 | Discarded | None | None | None | With the repository present, the message would be in conflict, because the coauthor line is a sign on it too |
| D6 | Discarded, and the transcript is refused | None | None | None | Same for both orders, and whether or not the developer remembers |
| D7 | Discarded | Before: the named part is in conflict | None | None | Nothing about the sign is kept, so there's nothing to tell the developer later |
| D8 | Discarded | None | None | None | No level is reached, because all three choices go. A restart without that repository could count the other two if they're in another project. That's an Observation |
| D9 | Discarded | None | None | None | The excerpt is deleted with the run |

### Set E

At most one restart is allowed, and it follows a discarded run. So nothing from run 1 exists when run 2 starts, apart from the date and the kind of reason. If run 1 finished, the "after it has finished" column applies to its two files.

| Case | Status | Group | Judgment | Coding | Content, and before and after |
| --- | --- | --- | --- | --- | --- |
| E1 | Excluded (more than one run). Run 2 is Discarded | None | None | None | Run 1's note was deleted when run 1 ended. Run 2's folder stays after the power loss, and the next start deletes it first. If nobody starts another run, it stays until the developer deletes the folder |
| E2 | Excluded (stored excerpts, more than one run). Run 2 is Discarded | None | No | No | The excerpt was deleted when run 1 ended. If run 1 finished, its report and skill are deleted too, since they rest on client material |
| E3 | Excluded (client content, more than one run). If the fork is read, that run is Discarded | None | None | None | The repository and the fork go off the list together. Everything from both runs is deleted |
| E4 | Excluded (step 1, condition 1) | None | No | No | If it was read by mistake, the run is discarded, excerpt included |
| E5 | Excluded (stored excerpts, more than one run). Run 2 is Discarded | None | None | None | The later answers have nothing to apply to |
| E6 | Discarded | Before: Unknown, in conflict, then third party | None | None | No and No even with the code present |
| E7 | Excluded for run 2 (more than one run). The preference is decided by step 8 | None | None | None | Run 1's report and skill are deleted, so the whole preference goes, including its two clean choices |
| E8 | Excluded (transcripts, more than one run) | What's left: Unknown, in conflict, until settled | No | No | Same result in both orders |
| E9 | Discarded | None | None | None | If the code weren't gone, the text would allow two results. See M3 |
| E10 | Excluded for the session (transcripts). Discarded if the message is recognized | Message: human-authored, as the named part | None if noticed. Yes if nobody notices and the message shows the choice | No | If nobody notices, the copy still goes when the run ends, but the description could shape the report or the skill. The text states this as risk 2 |

## My own cases

| Case | What happens | Result from the text | Holds? |
| --- | --- | --- | --- |
| O1 | The pull requests can't be copied at the start. They hold the only sign of an agent, and a review comment that asked for the change. The repository is copied. The developer says they wrote the commit and forgets the request | The pull requests come off the list, the commit is human-authored, and it counts: Yes and Yes. A second reading takes the whole project off: No and No | No. See M2 |
| O2 | The commit names only the developer, with no sign of an agent. They say they wrote all the code and an agent wrote only the message | By record, the code is human-authored: Yes and Yes. By commit, it's AI-assisted: Yes and No | Two results. See M7 |
| O3 | A project has no AI start date. The developer wrote three commits and answered every question | By step 7, they count and reach Candidate. By the default, or by the rule that the run covers commits from before the date, they don't | Two results. See M6 |
| O4 | A commit is from before the AI date, with no sign of an agent. The developer says an agent wrote it | AI-assisted group, but the Pre-AI period. Judgment Yes, Coding No. Three of these can be described as an original practice | No. See M4 |
| O5 | A commit names only the developer. They say a colleague may have written part of it. They're then shown that answer and say they wrote all of it | Shared, so No and No. Or a settled conflict, so Yes and Yes | Two results. See M3 |
| O6 | A shared commit has an agent's coauthor line. The developer names one function as theirs without an agent, sees the line, and then says an agent did write it | Unknown, shared: No and No. Or AI-assisted: Yes and No | Two results. See M8 |
| O7 | The developer proposes a solution in a pull request comment. A colleague opens the pull request and writes the code. The squash names only the developer, who says they wrote it all | Human-authored: Yes and Yes, although the pull request shows the colleague's work | No. See M1 |
| O8 | The developer approves the report, and the final deletion fails halfway. They fix the cause | The deletion succeeds and the report is kept. Or the next start deletes the report | Two results. See M10 |
| O9 | A permission is withdrawn during analysis, and the power fails halfway through the deletion. Then the same two events in the other order | The next start deletes everything in both orders. Nothing counts | Yes |
| O10 | Run 1 stops before anything is sent. Run 2 crashes during analysis. Run 3 finds client material | Run 1 is free, run 2 is the first real attempt, and run 3 is the one restart. After run 3, no more runs | Yes, but see N1 and N10 |
| O11 | A commit that names only the developer has a clean cherry-pick with a colleague's coauthor line. The developer says they wrote it all, before or after the copy is found | Shared in both orders: No and No | Yes |
| O12 | The developer settles a conflict about a coauthor line. A line-level note on a copy then turns up, which they haven't seen | I read this as a new conflict: No and No until settled | Yes, by the default. See N4 |
| O13 | The run has finished. The original repository disappears, and a contributor then asks for deletion. Then the other order | Both files are deleted in both orders. The command lists what can't be undone | Yes |
| O14 | A commit was written before the AI date and rebased after it | By the author date, it's covered and Pre-AI: Yes and Yes. By the commit date, it isn't read: No and No | Two results. See M9 |
| O15 | A colleague's commit has the developer on a coauthor line. The developer names only the message, which doesn't show the choice. Their review comment does | Judgment Yes, from the comment. Coding No | Yes |
| O16 | The file that holds the run's notes becomes unreadable during analysis. One note recorded a sign of an agent | "Any loss discards the whole run", so it's discarded | Yes, but the table has no row for it. See N2 |
| O17 | The script's list shows a contributor to a private project who never agreed, before anything is sent | Discarded, and the restart isn't used up | Yes |
| O18 | A contributor to a private project agreed to the three things step 1 asks for. The run finishes, and the report describes a choice made in review of their code | The report is kept until someone asks for its deletion | No. See M5 |

## The five things to check

1. **Losing something never makes a choice start counting.** This holds for every loss after the sources are copied. It fails at the copying stage (M2). It can also happen across a restart, which known limit 24 says openly, so that part is INTENDED.
2. **Two events give the same result in either order.** This holds for every pair of losses. For answers, it isn't certain in O6, where the text allows a different result depending on which answer comes first (M8).
3. **Every coding claim has code that the developer says they wrote and that shows the choice.** This holds in every case. In O7, though, the developer's word stands against evidence in the run's own sources, and nothing stops the count (M1).
4. **Temporary evidence is on the machine only during a run, or after a crash until the next start.** This holds, with one more exception that the text states itself: a failed deletion. If nobody starts another run, the evidence stays, which the text lists as risk 3.
5. **Nothing from a run counts after a permission is withdrawn.** This holds during a run. After the run has finished, it holds once the developer runs the command, since nothing is running that could notice. The text says so, so it's INTENDED.

## MATERIAL problems that could cause harm

### M1. Evidence of another writer is ignored unless it takes one of the listed forms

- **Words:** "A commit names a person in its author field or on a coauthor line." and "A sign of an agent is a coauthor line that names one, a coding agent's bot account, or a line-level note from a tool such as Git AI." The conflict group is then a closed list: "That's two answers that disagree, "I wrote it" beside a sign of an agent, or the developer saying that they or their agent wrote a commit that doesn't name them."
- **Case:** O7. The pull requests show that a colleague wrote the code, the squash names only the developer, and the developer says "yes". A message that says "Generated with an agent", with no coauthor line, works the same way.
- **Consequence:** The commit is human-authored and supports a coding claim, so someone else's work is credited to the developer. The default ("contradictory" evidence is Unknown) points the other way, so the text also allows two results. The copy rule helps only when the colleague's original commits are in a source and are recognized as possible parts of the squash.
- **Smallest fix:** Add to group 2: "or anything else in a source that says another person or an agent wrote it."

### M2. A source that can't be copied is dropped, and what it would have shown is lost

- **Words:** "If a source can't be copied, it comes off the list." and "A project and its forks and copies go on or off the list together."
- **Case:** O1. The repository and its pull requests are two sources, and only the pull requests fail to copy.
- **Consequence:** A choice counts because its pull requests were lost, when they would have shown a sign of an agent or a reviewer's request. The second sentence can be read as taking the whole project off, but it names forks and copies, not pull requests. I'd pick the reading that keeps the repository, and that's the harmful one. Known limit 24 describes something similar, but only for a new run.
- **Smallest fix:** "If a source can't be copied, its whole project comes off the list, including the repository and the pull requests."

### M3. The text doesn't say whether "someone else wrote part of it" can be taken back

- **Words:** A commit counts in full only when "the developer hasn't said that someone else wrote or may have written part of it", and "An answer that leaves no part of the commit for the other person, such as "all of it", names nothing." But "two answers that disagree" are a conflict, and the developer settles one by "giving a new answer, which then decides the group."
- **Case:** O5, and E9 if the code weren't gone.
- **Consequence:** One reading gives No and No, and the other gives Yes and Yes. The second could credit a colleague's work to the developer. I'd pick the first, because group 1 comes before group 2. The procedure is unclear, not the case.
- **Smallest fix:** Add to the shared commit rules: "Once the developer says that someone else wrote or may have written part of a commit, it stays shared for the rest of the run."

### M4. A commit the developer says an agent wrote can be labeled Pre-AI

- **Words:** "**Pre-AI**, if every record is from before the date and none has a sign of an agent." The developer's answer isn't a sign, as group 5 shows: "if it has a sign of an agent, or the developer says an agent wrote any of it."
- **Case:** O4.
- **Consequence:** Judgment and coding don't change. The conclusion does: three such choices make a candidate with pre-AI choices, so nothing stops the report from calling it an original practice, and nothing requires the report to list the agent's influence as a competing explanation.
- **Smallest fix:** "and none has a sign of an agent or an answer that an agent wrote any of it."

### M5. Contributors to a private project aren't asked about the report and the skill that stay

- **Words:** Contributors agree to "the reading, the named model, and the temporary copy." The developer's own permission also covers "keeping the report and the personalized skill afterward."
- **Case:** O18.
- **Consequence:** The report can keep a plain-words description of a choice in someone else's private work, which that person agreed to only for the length of the run. The report has no copied code and no names, and the contributor can ask for deletion, so the harm is small. It affects only private projects with other contributors. The procedure itself treats keeping the two files as something that needs permission.
- **Smallest fix:** Add "and keeping the report and the personalized skill" to what contributors agree to.

## MATERIAL problems where both results are safe

### M6. The text doesn't settle whether a choice with an Unknown period counts

- **Words:** "Unknown counts toward nothing until the developer answers." Step 7 lists what a choice needs in order to count, and the period isn't on the list. Step 6 also says "**The run covers commits from before the date**", while its Unknown period "covers a project with no date".
- **Cases:** C3 with a commit from before the date, and O3.
- **Consequence:** Yes and Yes, or No and No. Both are safe, because a candidate with no pre-AI choice can't be called an original practice. I'd pick the reading where it counts, because step 7 is the counting rule.
- **Smallest fix:** Add to step 6: "An Unknown period doesn't stop a choice from counting", or the opposite. Also say whether a project with no date is read at all.

### M7. The text doesn't settle whether an agent's work on one record changes the whole commit

- **Words:** "Who wrote it belongs to each record (step 3)." The table in step 3 has the column "How the commit is treated", with the row "An agent wrote any of it, and nobody else did | As AI-assisted".
- **Case:** O2.
- **Consequence:** The coding result is Yes by record and No by commit. Both are safe, since the developer says they wrote the code. In a shared commit, the developer could name the same code and it would count, so the reading by commit is stricter for a commit that's entirely theirs. I'd pick the reading by record.
- **Smallest fix:** Change the column to "How the record is treated", and keep the word "commit" for the two rows about another person.

### M8. The text doesn't settle what happens when a named part turns out to be an agent's

- **Words:** The new answer "then decides the group", which gives AI-assisted. But the developer names only parts they wrote "without an agent", and group 1 says that a shared commit isn't changed by "the developer saying that an agent wrote it."
- **Case:** O6.
- **Consequence:** The judgment result is Yes or No. A developer who says at first that an agent wrote the function gets No, so the result can depend on the order of the answers. Both are safe, because the developer shaped the choice either way. I'd pick No.
- **Smallest fix:** Add to the shared commit rules: "If they settle it by saying that an agent wrote any of the part, the part is no longer named."

### M9. "From before the date" doesn't say which date

- **Words:** "if every record is from before the date" and "**The run covers commits from before the date.**"
- **Case:** O14. A cherry-pick made after the date raises the same question. A pull request comment has its own date, and the coverage rule mentions only commits.
- **Consequence:** The commit counts, or it's never read. Both are safe, because the developer still has to say that they wrote it without an agent. The author date is the weaker choice, since it stays the same when an agent rewrites the commit later.
- **Smallest fix:** "A commit's date is the later of its author date and its commit date. A comment's date is when it was last edited."

### M10. The text doesn't say what happens to an approved report after a failed deletion is fixed

- **Words:** "The run has finished only once the deletion succeeds. Until then, the report and the skill can't be used." and "**If a deletion fails, everything stops.** The developer is told, nothing from the run is used, and no other run starts until the deletion succeeds." The next start also deletes "a report or a skill whose run hadn't finished."
- **Case:** O8.
- **Consequence:** The report and the skill are kept, or they're deleted. Both are safe. I'd pick keeping them if the same program retries and succeeds, and deleting them if the program has ended.
- **Smallest fix:** "If the final deletion fails, the run is discarded", which is simpler, or a sentence that allows a retry in the same sitting.

## MINOR problems

| # | Words | Problem | Smallest fix |
| --- | --- | --- | --- |
| N1 | "Only the date and the kind of reason are kept" | Whether anything was sent to a model decides whether the restart is used up, and it isn't kept (O10). The text also doesn't say where these facts are kept, since the whole folder is deleted | Keep that fact too, and name the place |
| N2 | "**Any loss discards the whole run.**" | The table has a row only for a source copy. Lost notes, answers, or session records have none (O16). The bold rule still decides it | Change the row to "The run's own copy of a source, or anything else in its folder, can't be read" |
| N3 | "The run's own copy of a source can't be read" | Read literally, the final deletion triggers this row, because it removes the copies before the run has finished | Add "before the developer approves the report" |
| N4 | "a new answer, which then decides the group" | It doesn't say that a sign found later opens the conflict again (O12). The default gives the safe result | Add "until new evidence disagrees with it" |
| N5 | "A possible copy counts toward nothing until the developer says which it is" | It doesn't say whether the original still counts. "Don't count it twice" in finding 8 suggests that it does | "The original still counts once" |
| N6 | "or an external repository, meaning one that someone else owns", "a transcript folder", "a side (personal or professional)", and "step 1 says when its owner has to answer too" | Step 1 refuses all of these, and it has no rule about an owner answering. The text says step 1 wins, so no result changes. The one lasting list also sits oddly beside "It uses no evidence, answer, or list from the one before" | Cut finding 1 to full locations, the developer's addresses, and the AI date |
| N7 | "Another person wrote all of it / As a third party's" | A commit that names the developer and a colleague lands in "Unknown, shared" first, and a commit that names only an agent can land in "Third party". Both count for nothing | Say that the group order wins |
| N8 | "It holds only the rules the developer approved." | It doesn't say that a rule has to be a confirmed preference, so an approved Observation could seem allowed. "Never a preference" in step 7 points the other way | "only confirmed preferences" |
| N9 | "using it with another model needs no new permission" | This covers the skill. The text doesn't say whether the report, which is in the same folder, can go to another model. The permission is for the named model, so I read it as No | Add "The report stays with the named model" |
| N10 | "The report says that it was a second attempt" | After a run that stopped early, it can be the third attempt. It's also unclear whether the maintainer approves the source list of a new run that isn't the restart | "says which attempt it was" |

**Rules that are more complicated than this scope needs:**

| # | What could go | What would stay the same |
| --- | --- | --- |
| N11 | The second table in step 7, for shared commits. Every row follows from step 3 and the first table | Every result |
| N12 | "Unknown, unrecognized identity" as its own group. It could join the last Unknown group, with a note to ask about the address | Every result. The conflict group should stay, because it tells the developer what to settle |
| N13 | The first four rows of the discard table, which have the same outcome. They could be one row with four examples | What's deleted, and when |
| N14 | "If one period reaches three alone, the others corroborate it, and if none does, the report says so." Each candidate already lists the period of every choice | Every level, and the rule about an original practice |

## INTENDED: left out on purpose, and the text says so

1. Client and employer sources, transcripts, stored excerpts, permission for part of a repository, and evidence carried between runs.
2. One loss throws away good evidence too, such as X3b, X6, and D8.
3. A shared commit stays Unknown unless the developer names a part, and a commit that names only an agent counts for nothing.
4. A restart can miss a warning that the first run saw (known limit 24).
5. After a crash with no later start, the content stays on the machine (risk 3).
6. After a run has finished, a deletion depends on the developer reporting the problem.
7. Private content that nobody recognizes can pass every safeguard (risks 1 and 2). The text says that these risks aren't accepted.
