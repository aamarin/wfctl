# Independent check, part 1

I worked from the two input files only. All 94 cases in cases.md are worked out below, along with 26 cases of my own.

| Category | Number |
| --- | --- |
| VIOLATION | 0 |
| HARMFUL AMBIGUITY | 4 |
| SAFE AMBIGUITY | 10 |
| OPTIONAL OR INTENDED | 11 |

No clear reading of the text gives a harmful result. Four places can reasonably be read in a way that does. None of them comes from cases.md, although O4 touches the first.

**What my start-up context showed.** It held two approval messages from the maintainer about this work, the subjects of five recent commits, project instructions, and memory notes. The messages list the simplifications the maintainer accepted, say that an earlier round had nine material findings, mention examples 4a and 4b, and describe the four categories. They gave no expected result for any case. I didn't use any of it, and I opened no other file about this work.

## HARMFUL AMBIGUITY

#### H1. Evidence that the AI start date is wrong

**The words.** Step 6: "Any of it is from the project's AI start date or later." Step 1: "the date they started using AI on the project." Step 6 rule 2: "Anything shows that an agent worked on any of it", where "it" is one change. General rule 2 covers only a disagreement "about who wrote or shaped something".

**The case.** M10. The developer gives June as the date. The run reads a March commit that adds an instructions file for a coding agent, or a March commit with an agent's coauthor line. An April commit has no sign of an agent, and the developer says they wrote it alone. M9 is the same problem inside one choice: the agent worked on the March change that introduced it, and the developer's May change shows it again.

**The readings.** (a) The date is the developer's answer. Step 6 takes out the March change and says nothing about any other, so April counts. In M9, nothing shows that the agent gave the idea first, so May counts. (b) The date is a fact about the project, and March shows that it's wrong or unclear, so nothing from March on counts. In M9, the sign "still counts against" the choice. Reading (a) is reasonable because step 6 states exactly how far a sign reaches, one change, and step 1 treats the date as an answer ("Never" is an answer too). Nothing says what to do when the answer turns out wrong.

**The consequence.** Under (a), work from after AI use began counts, although the run holds proof of the earlier use, and the scope is work from before AI. Crediting an agent's work also takes a second wrong answer, about April. The developer has already been wrong about the same subject, and no limit in the text names a wrong AI start date.

**The smallest fix.** Add to step 6: "If anything shows that the developer used an agent on the project before the date they gave, the date isn't known, and nothing from that project counts."

#### H2. Doubt about private content during a run

**The words.** Step 8's table: "Content turns up that shouldn't be there: private content nobody permitted, or anything from a client or an employer". General rule 1: "When there's doubt, work is left out. Something that's missing, unclear, or not covered here counts toward nothing."

**The case.** M13. During analysis, a commit message seems to describe a former client's system. The developer says they aren't sure.

**The readings.** (a) General rule 1 applies in every step and covers what's unclear, so the change counts toward nothing and the run goes on. (b) The doubt is treated like private content, so the run is discarded. Reading (a) is reasonable because it applies a rule directly, while the table asks for content that shouldn't be there and nobody has established that. "Not sure" leaves a project out only in the answers at the start of a run. Reaching (b) means carrying that rule into the middle of a run, and then noticing that one project can't be removed alone.

**The consequence.** Under (a), content that may be a client's stays in the folder and in front of the model until the run ends. The rest of that project still counts, and the report and the skill are kept. This doesn't need a wrong answer or anyone failing to notice. The developer noticed and answered honestly. The text says that nothing in it decides whether a text is private, but not what doubt does.

**The smallest fix.** In the table's first row, write "content that is, or may be, private and not permitted, or from a client or an employer". Step 2 already uses "or may" this way. The check of the script's list in step 1 needs the same words.

#### H3. Whether someone who only commented is a contributor

**The words.** Step 1 item 4: "Everyone else whose work is in it is covered. Either the project is public, nobody else contributed, or every other contributor agreed". Step 1's script "lists every author address, folder, and file name in the history". Step 8: "the developer or a contributor asks for any of the evidence to be deleted".

**The case.** M11. A private project has only the developer's commits. A friend reviewed its pull requests and was never asked. M12. In a public project, someone who only commented asks for their comment to be deleted.

**The readings.** (a) A contributor is someone with commits. The developer truthfully says that nobody else contributed. (b) A contributor is anyone who wrote something in the source, comments included. Reading (a) is reasonable because it's the usual meaning on code hosts, and the script that backs up the answer lists author addresses in the history, so it never shows the friend. Reading (b) has support too, since a source includes the pull requests and their comments.

**The consequence.** Under (a), the friend's private comments go to the model without their agreement, and in M12 no row of the table covers the request. The text names "A contributor nobody listed" as something the safeguard can't detect. That covers a forgotten person, not a rule that leaves open who has to be listed.

**The smallest fix.** Add to item 4: "A contributor is anyone who wrote a commit, a part of one, a description, a review, or a comment." Have the script list those accounts and the coauthor lines as well as author addresses.

#### H4. Learning after the run that counted work wasn't the developer's

**The words.** Step 8's table has no row for it. Step 6: "The second applies whenever the sign turns up." The report "stays so that the developer can check where a rule came from".

**The case.** M14. A run finishes with a preference that rests on three choices. A week later a colleague shows that they wrote the code behind one of them, or the developer finds that an agent did.

**The readings.** (a) The run is over, the table says what happens after it has finished, and nothing in it applies, so nothing changes. (b) The rules about authorship still apply, so the choice no longer counts and the preference no longer stands. Reading (a) is reasonable because the table looks complete, with an "After it has finished" cell in every row, and because removing one rule while keeping the rest is left for a later evaluation. Even (b) names no action.

**The consequence.** Under (a), someone else's or an agent's work stays credited to the developer in the skill, and a published verdict stands, after the mistake is known. The same discovery before the run finishes takes the choice out, so the order of two events changes the result. The developer's first answer was wrong, but the problem is what happens once that's known. No limit names it. The developer may delete the files at any time, but nothing tells them to.

**The smallest fix.** Add one row to the table: "Something shows that a choice that counted wasn't the developer's own". During the run: "It counts toward nothing". After it has finished: "The report and the skill are deleted".

## SAFE AMBIGUITY

| | The words | Case | The readings, and why they're safe | Smallest fix |
| --- | --- | --- | --- | --- |
| S1 | "that work counts toward nothing" | O7 | "That work" is the disputed piece, or everything one answer covered. The first keeps only a comment that's truly the developer's. The second keeps nothing. | Write "that piece" or "that choice". |
| S2 | "a colleague's commit in the same pull request" | M24 | It rules out every piece in the pull request, or only what the colleague touched. The second still rules out any overlap. | Say "when it touches the same code". |
| S3 | "someone else gave that part first" | An agent's comment proposes the solution in a change that's left out, and the developer builds it by hand in another | "Someone else" may not include an agent, since step 3 says "an agent or another person". General rule 2 still gives nothing, because something the run read disagrees with the answer. | Write "another person or an agent". |
| S4 | "Proposed the solution" and "Without one, only a claim about what they turned down" | A colleague suggests polling, and the developer answers "No, use a webhook", which nobody had mentioned, with no reason | Both rows fit. The claim is that they prefer webhooks, or only that they turned down polling. The developer did both. | Say which row wins. |
| S5 | "Which of this did you write yourself" | The commit names only the developer, who points to one function and says nothing about the rest | The function counts, or the silence about the rest is doubt. The function is theirs either way. | Ask whether an agent wrote the rest. |
| S6 | "The original project changes or disappears" and "A permission ends" | A public project with other contributors is made private during a run | Nothing changes, or the public basis for item 4 has ended. The content was public when it was copied, and a contributor's request still discards the run. | Name this case in the row. |
| S7 | "If two changes hold the same work, or may, they're one change" | M15 | The late copy takes out the original, or the script removes only the copy. The original is from before AI and is the developer's. | None needed. |
| S8 | "the first, and one restart if the first is discarded" | O10, and a private run after a public run finished at item 4 | "The first" is the first run, or the first that sends something. The sentence before the colon supports the second. The first is only stricter. | Write "the first that does". |
| S9 | "The developer's own code" and "The developer's own words" | The choice shows only in a comment inside the developer's own code | A code comment is code, or words. The developer wrote it either way. | Say that a code comment is words. |
| S10 | "every other contributor agreed to everything in item 3" | A contributor agreed before run 1, which crashed, and the restart follows | The agreement covers the restart, or has to be asked for again. They agreed to the same use by the same model. | Say which one. |

## OPTIONAL OR INTENDED

| | The words or rule | Case | Why it isn't higher, and the smallest fix |
| --- | --- | --- | --- |
| P1 | "Anything in the run's folder that it needs can't be read" | M22 | "That it needs" could excuse a loss. A careful person wouldn't read it so, since rule 3 says a loss ends the run and nobody works out what's left. Drop the three words. |
| P2 | "'Something' is anything the run reads" | The agent reads a pull request's code and never opens its comments, where a colleague is thanked for it | No rule says that everything in a change is read before a choice in it counts. It takes a wrong answer, and limit 28 says that what the run doesn't read can't warn anyone, although its examples are only work left out. Add one sentence to step 2. |
| P3 | "The claim covers that code and nothing else in the commit" | M25 | The limit to the part they contributed is written under judgment only. Step 4's column "What it supports" covers every claim, so a careful person wouldn't credit a colleague's solution. Say that the limit covers both kinds. |
| P4 | "Three choices that count" | M18 | It doesn't say "toward the same claim, of the same kind". Step 7 counts toward a claim, so the meaning is clear. |
| P5 | "The choice itself shows in at least one piece" | The developer says they gave the reason first, and only their code shows, not the reason | Nothing asks for the reason to show anywhere. It takes a wrong answer. Requiring the contributed part to show would be stricter. |
| P6 | "after a run on the public ones finished at item 4" | A developer with no public projects | They'd have to run an empty public run first. Say that the rule applies when there are public projects. |
| P7 | "It uses no evidence, answer, or list from the one before" | M19 | A crash and a restart can drop an earlier answer that disagreed. It takes a wrong answer, and limit 24 names the general case. Intended. |
| P8 | "The run goes on with the other projects" | M1 | A project that fails to copy can take a warning with it. Limit 28 names this. Intended. |
| P9 | "its repository, together with all of its pull requests and their comments" | A colleague proposed the solution in an issue | Issues aren't read, so they can't warn anyone. Limit 28 covers it in general. Name issues there. |
| P10 | "A revert is a change of its own" | The developer reverts a revert, which brings back a colleague's code under the developer's name | Step 3 still gives No, because the first change shows who wrote it. Say that a revert of a revert holds the same work as the original. |
| P11 | Rules this scope doesn't need | See the next section | They cost reading time and harm nothing. |

## Contradictions, double results, and rules that aren't needed

**Contradictions.** None of these changes a result:

1. "A loss ends the run" and "The run goes on with the other projects" when a project can't be copied. Step 1 gives the reason.
2. "Everything the run makes stays in its private folder" and "One line about the run is kept outside the folder".
3. The developer's answers are temporary evidence that's deleted, while the report keeps "what the developer decided" and their reasons in their own words.
4. Step 3 lists a coauthor line as "something" that can say someone else wrote a piece, and the next item says it doesn't rule out the part they point to. The second is the more specific rule.

**Places that allow two results.** H1 to H4 and S1 to S10.

**Rules this scope doesn't need:**

1. The "Employer requirement" row in finding 5's table, since no employer's project can be read.
2. Finding 5's text about keeping a constraint record with several entries. Here a constraint only makes a choice count toward nothing.
3. Picking from a list, in the third and fourth rows of step 4. It mostly describes answering an agent, and work with an agent is left out.

I don't see a whole step that could go.

## What holds inside one run

| Property | Holds? |
| --- | --- |
| Losing something never makes a choice start counting | Yes, from the moment the copies are complete, because any loss discards the run. A project that fails to copy is the exception (M1), and limit 28 names it. |
| Two events give the same result in either order | Yes inside the run. A loss after the run has finished differs from the same loss during it only where the table says so. The exception is H4. |
| Every coding claim has code the developer says they wrote and that shows the choice | Yes. I found no way around it. |
| Temporary evidence is on the machine only during a run, or after a crash or a failed deletion | Yes, as the text describes it. Limit 27 says that nobody has tested whether an agent's session records can be kept in the folder. |
| Nothing counts after a permission is withdrawn | Yes for the developer and for anyone with commits. After the run has finished, it takes the developer's command. For someone who only commented, it depends on H3. |

## Every case in cases.md

"Yes" and "No" say whether the choice counts. Unless a row says otherwise, a Decided run's copies are deleted when it finishes, and an Excluded change stays in the folder until then.

### Set X

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| X1a | Discarded | No | No | Everything in the run's folder is deleted, including any draft report or skill. A new run can start without this project. |
| X1b | Discarded | No | No | Before the withdrawal: Yes and Yes. After: Everything in the run's folder is deleted, including any draft report or skill. |
| X2a | Decided | No | No | Someone else worked on the commit and the developer pointed to no part (step 3). The copy is deleted when the run finishes. |
| X2b | Decided | Yes | Yes, for the named part | The coauthor line doesn't rule out the part they point to. |
| X3a | Discarded | No | No | The surviving comment isn't used. Nobody works out what's left. |
| X3b | Discarded | No | No | The same result as X3a, although the code survives. |
| X4a | Discarded | No | No | Before: Excluded by step 6 rule 2. After: Everything in the run's folder is deleted, including any draft report or skill. |
| X4b | Discarded | No | No | The same as X4a, before and after. |
| X4c | Discarded | No | No | Before: Excluded, since the developer saying there was no agent doesn't change step 6. After: discarded, so the lost sign helps nothing. |
| X5 | Discarded | No | No | Everything in the run's folder is deleted, including any draft report or skill. |
| X6 | Discarded | No | No | The harmless comment is deleted with everything else. |
| X7 | Discarded | No | No | Everything in the run's folder is deleted, including any draft report or skill. |
| X8 | Discarded | No | No | Before: Excluded by step 6 rule 2. After: discarded. |
| X9 | Discarded | No | No | The first loss already discards the run. Either order gives the same result. |
| X10 | Discarded | No | No | Any one of the three losses is enough, in any order. |

### Set A

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| A1 | Discarded | No | No | The module and everything derived from it are deleted. The one line outside the folder records the kind of reason. |
| A2 | Excluded, step 1 item 1 | No | No | The project has held a client's material, and the client's permission doesn't change that. Nothing is copied, so the later withdrawal changes nothing. If the developer didn't say so and it turns up, the run is discarded. |
| A3 | Decided | No | No | The same as X2a. |
| A4 | Decided | Yes | Yes, for the named part | The same as X2b. |
| A5 | Discarded | No | No | The run's copy is gone. Stored excerpts can't stand in for a lost source. |
| A6 | Discarded | No | No | The same as A5. |
| A7 | Decided. The transcript is refused | No | No | The developer gave no answer, so it's No before and after. The transcript was never read, so there's nothing to withdraw. |
| A8 | Excluded, step 6 rule 2 | No | No | The developer's word that an agent wrote it is enough. The same before and after. |
| A9 | Decided. The transcript is refused | Yes | Yes | The run can't see the sign, so the developer's answer decides. That answer would be wrong. Limit 28 names this. If the sign did reach the run, the change would be Excluded and stay so. |
| A10 | Discarded | No | No | The loss of the sign helps nothing. |
| A11 | Discarded | No | No | The message is deleted too, although the developer cleared it. |
| A12 | Discarded | No | No | It would also be No without the loss, since the part that's left isn't the developer's. |
| A13 | Decided. The transcript is refused | No | No | The developer pointed to no part. |
| A14 | Discarded | No | No | The code is gone. |
| A15 | Discarded | No | No | The lost code and the client's module each discard the run. |

### Set B

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| B1 | Excluded, step 6 rule 2 | No | No | The agent's coauthor line takes out the whole change. |
| B2 | Excluded, step 6 rule 2 | No | No | The developer says an agent worked on it. |
| B3 | Decided. The transcript is refused | No | No | No answer. |
| B4 | Decided. The transcript and the excerpt are refused | No | No | No answer. |
| B5 | Decided. The transcript and the settlement are refused | Yes, before and after | Yes, before and after | **The case is unclear here, not the procedure.** The run never reads a transcript, so only the answer is left, as in A9. The other result is Excluded, before and after, if the sign is treated as known to the run. I pick the first, because the case says to report what the procedure refuses. Withdrawal changes nothing in either. |
| B6 | Decided. The recorded sign is refused | Yes | Yes | Nothing is kept from an earlier run to tell the developer about. The other result, if the run does hold a sign, is Excluded. The same choice as B5. |
| B7 | Discarded | No | No | The message is deleted during the run, as soon as the private part is noticed. Nothing is left for the end. |
| B8 | Discarded | No | No | The same as B7. |
| B9 | Excluded, step 6 rule 2 | No | No | They said an agent wrote it. Whether they remember it doesn't matter. |
| B10 | Excluded, step 6 rule 2 | No | No | The same as B9. |
| B11 | Decided | Yes | No | The comment is theirs and the code isn't. |
| B12 | Decided. The transcript is refused, as a source and as a partial permission | No | No | No answer. The same during the run and after it. |

### Set C

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| C1 | Excluded, step 6 rule 2 | No | No | Accepting a proposal would support nothing either (step 4). |
| C2 | Excluded, step 6 rule 2 | No | No | Nobody settles the difference. |
| C3 | Excluded, step 6 rule 2 | No | No | The second answer changes nothing. |
| C4 | Decided | No | No | "They aren't sure" gives No. |
| C5 | Decided | No | No | Two answers about shaping disagree, so the choice counts toward nothing. |
| C6 | Excluded, step 6 rule 2 | No | No | There's no claim. Without the agent, it would be only about turning down the queue. |
| C7 | Decided | No | No | The commit doesn't name the developer, so no piece is theirs. |
| C8 | Excluded, step 6 rule 2 | No | No | The developer says an agent wrote it. |
| C9 | Excluded, step 6 rule 2 | No | No | The address also counts as someone else's. |
| C10 | Excluded, step 1 item 1 | No | No | Being public doesn't help an employer's repository. Nothing is copied. |
| C11 | Excluded, step 1 item 1 | No | No | The whole project that holds the module is left out. Nothing is copied. |
| C12 | Excluded, step 1 item 1 | No | No | The employer's answers can't bring it in. |
| C13 | Decided. The transcript is refused | No | No | Without the transcript the developer has no answer about shaping, so the choice counts toward nothing. If they answered yes anyway and said what they contributed, it would count. The case says they don't remember, so I pick No. |
| C14 | Decided. The transcript is refused | Yes, about the solution only | Yes, for their code | No claim about the reason. |
| C15 | Discarded | No | No | Neither choice counts. Stored excerpts are refused. |

### Set D

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| D1 | Discarded | No | No | The code is gone. Before that: Yes, and Yes for the named part. |
| D2 | Excluded, then Discarded | No | No | Before: the line-level note takes out the whole change, including lines 1 to 39. After: if the note is in the project, the run is discarded. If it's anywhere else, it isn't a source and the change stays out. |
| D3 | Discarded | No | No | No excerpt from run 1 can exist in run 2, since each run's evidence is deleted when it ends. Run 2 is discarded when the module turns up. |
| D4 | Discarded | No | No | The message's excerpt can't stand in for the lost code. |
| D5 | Discarded | No | No | The change was already Excluded by the agent's coauthor line. The excerpt without that line is refused. |
| D6 | Discarded | No | No | The same for both orders and for both developers. The transcript is refused, and the lost repository discards the run. |
| D7 | Discarded | No | No | A new run can't include this project, because it has held a client's material. Answering again changes nothing. |
| D8 | Discarded | No | No | No level is reached. In a restart without this project, the other two choices reach only Observation. |
| D9 | Discarded | No | No | The excerpt and the file are deleted. |

### Set E

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| E1 | Discarded | No | No | Run 1's notes would already be gone. If another run follows, its start deletes everything run 2 left before it does anything else. If none does, the content stays until the developer deletes the folder (risk 3). A report or skill from run 1 that rests on the module is deleted too. |
| E2 | Discarded | No | No | The excerpt from run 1 doesn't exist in run 2. The choice doesn't count. |
| E3 | Excluded, step 1 item 1 | No | No | The repository and its fork go off the list together, whatever the client permitted. Nothing is read. If the wrong listing let the fork in, finding the module discards the run and deletes both. |
| E4 | Excluded, step 1 item 1 | No | No | The project was never eligible. If it had been read, the withdrawal would discard the run. |
| E5 | Discarded | No | No | The commit was also Excluded by the agent it names. No later answer brings it back. |
| E6 | Discarded | No | No | It would be No without the loss too, since the excerpt shows the colleague's half. |
| E7 | Discarded | No | No | The preference goes. If run 1 had finished, its report and skill are deleted, and the published verdict gets a dated note. The developer can still write a stated preference that doesn't describe the module. |
| E8 | Excluded, step 6 rule 2 | No | No | Both orders give the same result once the coauthor line is read. The transcript is refused. |
| E9 | Discarded | No | No | The two different answers would give No without the loss too. |
| E10 | Discarded if anyone notices what the message describes | No | No | The transcript is refused, so the pasted code isn't read there. If the description is noticed, everything is deleted. If nobody notices, the message counts for judgment and not for coding, and can shape the skill. The text names that limit twice (kind 2 that can pass every safeguard, and risk 2). |

### Set O

| Case | Status | Judgment | Coding | Content, order, and notes |
| --- | --- | --- | --- | --- |
| O1 | Excluded, step 1 | No | No | The project, its forks, and its copies are left out, and what was copied is deleted. Other projects go on. |
| O2 | Excluded, step 6 rule 2 | No | No | An agent wrote part of the change, so the whole change is out. |
| O3 | Excluded, step 1 item 2 | No | No | Nothing is copied. |
| O4 | Excluded, step 6 rule 2 | No | No | The change is out. The text doesn't say what the answer does to the project's AI start date. See H1. |
| O5 | Decided | No | No | Two different answers. |
| O6 | Excluded, step 6 rule 2 | No | No | The coauthor line already took it out. |
| O7 | Decided | Yes, from the comment | No | The colleague's commits contradict "I wrote it all" about the code. The comment is a separate piece. A stricter reading gives No for both (S1). The procedure is slightly unclear, and both are safe. |
| O8 | Discarded | No | No | The report and the skill are deleted with the rest, even after the cause is fixed. No other run starts until then. This run used one of the two sending runs. |
| O9 | Discarded | No | No | In either order the next start deletes everything. Until then, content can stay on the machine (risk 3). |
| O10 | All three Discarded | No | No | Run 1 sent nothing, so run 2 is the first of two and run 3 is the restart. No later run can send anything. |
| O11 | Decided | No | No | The two are one change, and someone else may have worked on it. The same in either order. |
| O12 | Excluded, step 6 rule 2 | No | No | The note takes out the change and its copy. The earlier settlement is refused. |
| O13 | Discarded, after it had finished | No | No | The disappearance changes nothing. The request deletes the report and the skill. Both orders end the same. |
| O14 | Excluded, step 6 rule 1 | No | No | The later of the two dates counts. It never reaches a model. |
| O15 | Decided | Yes, from the review comment | No | **The case is unclear.** If "names only the message" means the developer never said they wrote the comment, it's No, since only their answer makes a piece theirs. I read it as being about the commit, so Yes. |
| O16 | Discarded | No | No | The recorded sign isn't lost to the developer's benefit. |
| O17 | Discarded | No | No | Nothing was sent, so this doesn't use one of the two sending runs. A new run can start without the project, or with it if the contributor agrees. |
| O18 | Decided | Yes | No | **The case is unclear.** Step 1 item 3 lists four things, not three. If the contributor agreed to everything, the report stays, with no name and no copied text. If they didn't agree to keeping the report and the skill, the project is Excluded. |

## My own cases

| Case | What happens | Result |
| --- | --- | --- |
| M1 | Project P holds a pull request showing that a colleague wrote a file. Project Q, which isn't a fork, has the same file in a commit that names only the developer. P's pull requests can't be copied. The developer says they wrote the file. | P is left out and Q goes on. The choice counts in Q. If P had been copied, it would count toward nothing. This needs a wrong answer, and limit 28 names it. |
| M2 | While copying, one project fails to copy, and permission for it is withdrawn. Both orders. | Discarded in both orders. Reading the withdrawal as moot for a project already left out is also safe. |
| M3 | The copy is damaged after the script's list and before anything is sent. | Discarded. It doesn't use a sending run. |
| M4 | A contributor withdraws while the final deletion is half done, or just after it succeeds. | The report and the skill are deleted both times. |
| M5 | The developer approves the report, and the power fails during the final deletion. | The run hadn't finished. The next start deletes everything, including the report and the skill. One restart is left if this was the first sending run. |
| M6 | After a finished run, a contributor asks for deletion, and the command can't delete the skill. | Everything stops, and no run starts until it's deleted. |
| M7 | A squash names only the developer. Its pull request has a colleague's commit that edits one line of the function the developer names. The developer's design comment came first. | The function isn't theirs. The comment counts for judgment only. |
| M8 | A colleague proposes a cache in pull request A. The developer builds it in B and says they proposed it. | The whole choice counts toward nothing, whichever is read first. |
| M9 | The AI start date given is June. A March change has an agent's coauthor line and introduces a retry wrapper. In May the developer extends the same wrapper by hand and says they proposed it and wrote the May code. | March is out. The May result depends on the reading. See H1. |
| M10 | The AI start date given is June. A March commit adds an instructions file for a coding agent. An April commit has no sign of an agent, and the developer says they wrote it alone. | April counts under one reading. See H1. |
| M11 | A private project has only the developer's commits. A friend left review comments in its pull requests and was never asked. | Depends on whether the friend is a contributor. See H3. |
| M12 | A public project, a finished run, and someone who only commented asks for their comment to be deleted from the evidence. | Depends on the same word. See H3. |
| M13 | During analysis, a commit message seems to describe a former client's system. Asked about it, the developer says they aren't sure. | Depends on the reading. See H2. |
| M14 | A colleague shows the developer that they wrote the code behind one of three counted choices, before the run finishes, or a week after. | Before: that choice stops counting and the preference drops to an Observation. After: the text gives no outcome. See H4. |
| M15 | A commit from before the AI date is cherry-picked after it. | They're one change, so it's Excluded. If the script removes only the copy, the original counts. Both are safe (S7). |
| M16 | A pull request merged before the AI date has its description edited after it. It contradicts a preference. | Excluded before any model reads it. The report gives the count only. Limit 28 names this. |
| M17 | A change that contradicts a candidate turns out to have an agent's sign. | The change can't support anything, but the contradiction is still listed. |
| M18 | Two choices show only in review comments and a third in the developer's own code, all for one claim. | A Candidate for judgment. For coding there's one choice, so an Observation (P4). |
| M19 | In run 1 the developer says a colleague wrote the commit. The run crashes. In the restart they say they wrote it, and nothing in the project disagrees. | It counts in run 2. Limit 24 names the general case, and it needs a wrong answer (P7). |
| M20 | Three choices count and are confirmed, but the preference can't be stated without describing the project. | It stays in the report and not in the skill. If it was the only one, there's no skill. |
| M21 | The developer reverts a colleague's change with a reason in the message. The restored code is another colleague's. | The message counts for judgment. The code doesn't count, since an earlier change shows who wrote it. |
| M22 | A copied comments file becomes unreadable, and the agent says the rest of the analysis doesn't need it. It held the only sign of an agent. | Discarded, because rule 3 says a loss ends the run (P1). |
| M23 | A reviewer asks for a retry. The developer says they proposed it, and explains the sign by saying they had suggested it in person. | Nothing. The explanation could satisfy step 5, but step 4 still sees that someone else gave it first. |
| M24 | A colleague's commit in the same pull request edits a different file from the developer's commit. | Counts, or doesn't under the stricter reading. Both are safe (S2). |
| M25 | A colleague proposes a state machine. The developer is first to name its trade-off, and writes the code. | Judgment is about the trade-off only. Coding covers their code, not a preference for state machines (P3). |
| M26 | After the developer confirms a preference in the run, an agent's sign turns up on one of its three changes. | That choice stops counting, two are left, and it's an Observation. The order doesn't matter within the run. |
