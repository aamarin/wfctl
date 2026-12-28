# Independent check, part 2

The procedure breaks none of the 13 requirements outright. The final list has no VIOLATION and the same four HARMFUL AMBIGUITIES, H1 to H4. For each one, the matching requirement either doesn't settle the point or is broken by one of the two readings.

I read phase-2.md after saving the first report, and I haven't changed that report. I read no other file about this work.

| Earlier problems | Number |
| --- | --- |
| RESOLVED | 16 |
| EXCLUDED | 1 (M1) |
| STILL POSSIBLE, in part | 3 (L4, L5, L8) |

## 1. The earlier problems

The three marked "in part" are fixed as they were described. A related version survives under one reading, and each is one of H1, H3, and H4. They aren't new problems. M1 to M9 here are the earlier problems, not my own cases from the first report unless I say so.

| Problem | Label | The version I tried | The deciding words |
| --- | --- | --- | --- |
| M1 | EXCLUDED, step 1 | Run 1 is discarded because repository P holds a client's module. The restart finds the module in repository Q. Nothing from P is left to check, and finding it in Q discards the restart too. | "Nothing else can be a source, so agent transcripts are refused, and so is anything kept from an earlier run." |
| M2 | RESOLVED | Content is added to the original while the run is going, or before the restart. The run never reads the addition, and the restart asks again. | "The developer answers for every project at the start of each run." "From then on, the run reads only its own copies." |
| M3 | RESOLVED | The owner withdraws during the run, or after it has finished. If a crash came first, the content waits for the next start, which requirement 3 allows and risk 3 names. | "as soon as the run notices the loss or the developer reports it" |
| M4 | RESOLVED | A contributor to a private project withdraws, and the restart lists a fork with the same content. The run was deleted, and the fork can't be listed without the project. | "A project and its forks and copies go on or off the list together." |
| M5 | RESOLVED | A contributor asks for the note that says a commit is shared to be deleted. The whole run goes, so the colleague's code can't count. | "asks for any of the evidence to be deleted", then "Everything from the run is deleted" |
| M6 | RESOLVED | A review comment from after the AI date sits on earlier code. The change is out before a model reads it, and losing the copy discards the run. If the comment is deleted from the original before the restart, the code can count then. It's from before AI, so the credit is right. | "Any of it is from the project's AI start date or later", and "Any loss discards the whole run" |
| M7 | RESOLVED | The developer explains a sign of a constraint from a source, and the source is lost. The answer goes with the run, and the restart asks again. | "It uses no evidence, answer, or list from the one before." |
| M8 | RESOLVED | Private content is found in one project, and another describes it. Both are deleted at once, so there's nothing left to ask about. The restart asks about every project. | "Everything from the run is deleted" |
| M9 | RESOLVED | The run's copy of a repository is lost, and its fork has the same commit. The run is discarded. If the repository couldn't be copied in the first place, the fork is left out with it. The words "that it needs" are the only opening, since someone could say the fork makes the lost copy unnecessary. General rule 3 closes it. See P1. | "A loss ends the run. Nobody works out what's left", and "left out, along with its forks and copies" |
| L1 | RESOLVED | A colleague writes "that was my function" in an unrelated pull request. It counts against the piece. | "'Something' is anything the run reads", and "It doesn't have to be one of these." |
| L2 | RESOLVED | The pull requests can't be copied. The project is out. A separate project that shares a file can still count without the warning, which limit 28 names (M1 in my first report). | "If any part of a project can't be copied, such as one of its pull requests, the whole project is left out" |
| L3 | RESOLVED | The developer says a colleague wrote part of it, then takes it back. It stays No. Across a restart the first answer is gone, which is the kind of case limit 24 names. | "They gave two different answers", then "No" |
| L4 | STILL POSSIBLE, in part (H1) | The commit itself is out. In the version that's left, the developer gives June as the AI date and then says an agent wrote a March commit. An April commit is still treated as from before AI under one reading. | "or the developer says that one did" takes out the March change. Nothing says what it does to the date. |
| L5 | STILL POSSIBLE, in part (H3) | Anyone with commits is asked about the report and the skill. In the version that's left, a friend who only commented on a private project isn't asked about anything under one reading. | "every other contributor agreed to everything in item 3" fixes the original problem. "Contributor" isn't defined. |
| L6 | RESOLVED | A date is missing, or the project has no AI start date. The change or the project is out. A date shown to be wrong is H1. | "If a date is missing, the change is left out." |
| L7 | RESOLVED | An agent wrote only the message. The whole change is out, so the code doesn't count. | "Anything shows that an agent worked on any of it" |
| L8 | STILL POSSIBLE, in part (H4) | Within a run, both orders give the same result. In the version that's left, the part turns out to be an agent's after the run has finished. Learned earlier, it's out. Learned later, the text names no outcome. | "The second applies whenever the sign turns up" settles it within the run. Step 8's table has no row for it afterward. |
| L9 | RESOLVED | A commit is written before the AI date and rebased after it. It's out. | "A commit's date is the later of its author date and its commit date." |
| L10 | RESOLVED | The final deletion fails, and the cause is fixed. The report and the skill are still deleted. | "A run whose final deletion fails is discarded, and its report and skill are deleted with the rest." |
| L11 | RESOLVED | A preference can't be worded without describing a private project. It stays in the report and can't go to another model. | "it says nothing private about a project", and "A preference that can't be written that way stays in the report." |

## 2. The requirements

| Requirement | Result | The words, and any limit |
| --- | --- | --- |
| 1. Scope and refusals | Meets | Each refusal is in step 1, such as "If any answer is no, missing, or 'not sure', the whole project is left out." The limit on runs is "At most two runs can send anything to a model". That's looser than "at most one restart" if every start counts, since a run that sends nothing isn't counted (O10). A public run can also finish at item 4 and be followed by one with private projects. No model has read anything in those extra runs, so they can't be used to pick a result. The maintainer may want to confirm that this is what they meant. |
| 2. Deletion when private content is found or a permission is withdrawn | Meets for content known to be private. Doesn't say what doubt does (H2) | "During a run, the deletion happens by itself". The developer may have to say what they noticed, but has nothing to run. |
| 3. Cleanup | Meets | "the temporary evidence is deleted automatically", "Before it does anything else, it ends anything still running from the earlier run, deletes everything that run left", "If a deletion fails, everything stops", and "There's no scheduled cleanup." |
| 4. The two kept files | Meets | "The run has finished only once the deletion succeeds. Until then, the report and the skill can't be used." |
| 5. Shared code | Meets | "only a part can be theirs. The developer has to point to it", and "The method never credits them because of `git blame`, line history, or coding style." |
| 6. Conflicting evidence | Meets within a run. Doesn't say what a conflict found afterward does (H4) | "Nobody settles a disagreement about who wrote or shaped something." |
| 7. Only work from before AI | Meets when the date is right. Doesn't say what evidence of a wrong date does (H1) | "Any of it is from the project's AI start date or later." There's no fallback. The text sets the date for each project, not once for the developer. Requirement 1 also speaks of a project's AI start date, so I read them as agreeing. |
| 8. Losses and order | Meets once the copies are complete | "Any loss discards the whole run." While copying, a project that fails is left out and can take a warning about another project with it. Requirement 1 asks for exactly that refusal, and limit 28 names the result. Requirement 8 names only limit 24 as an exception, so limit 28 belongs beside it. |
| 9. Coding claims | Meets | "when one of those pieces is code", and "A message that describes the code can't stand in for it." |
| 10. Other models | Meets | "in wording the developer approved for use with any model", and "The permission for the report, the evidence, and anything else about a project covers the named model and no other." |
| 11. Contributors to a private project | Meets for people with commits. Doesn't say who else is a contributor (H3) | "every other contributor agreed to everything in item 3", which includes "keeping the report and the personalized skill afterward". The requirement doesn't define the word either. |
| 12. Too little evidence | Meets | "Ending with too little evidence is an acceptable result, and it's never a reason to relax a rule." |
| 13. The broader goal | Meets | "The rules above limit what the first evaluation may read. They don't say that the rest is impossible or unwanted." |

The privacy risk before a model reads anything, and whether an agent's session records can be kept in the folder, are both still open. I haven't treated either as resolved or as a new problem.

## 3. My first report, with the requirements in hand

### H1 to H4

| Problem | Requirement | What the harm depends on | Named as a limit | Category |
| --- | --- | --- | --- | --- |
| H1 | 7 | One wrong answer, the date, is enough to break requirement 7. Crediting an agent's work takes a second one, about the later commit. The run has noticed the evidence. | No | Holds. The requirement makes it stronger, because the scope is broken even when the later commit really was the developer's. It isn't a VIOLATION, since general rule 1 and the date's definition reasonably support the safe reading. |
| H2 | 2 and 12 | The answer at the start, that the project never held a client's material, may have been wrong. The later "not sure" is honest, and the content was noticed. There's harm only if the content really is private. | No. The text says that nothing in it decides whether a text is private. It doesn't say what doubt does. This is separate from the open privacy risk, which is about content nobody recognizes. | Holds. Requirement 2 speaks of content that's "found", so it doesn't settle doubt either. |
| H3 | 11, 1, and 2 | No wrong answer. The developer can truthfully say that nobody else contributed. | No. The text names only "A contributor nobody listed". | Holds. It's the only one of the four where every answer can be truthful. |
| H4 | 6. Requirement 8 covers only what happens within a run | A wrong answer during the run that nobody caught then. The mistake is known by the time the text gives no outcome. | No | Holds, and it's the weakest of the four. The person who learns of the mistake controls both files and can delete them. I kept it here because the table gives an outcome for private content found after the run and none for wrong credit, so "nothing changes" is a reasonable reading. |

### S1 to S10

| Ambiguity | Requirement | What the harm depends on | Named as a limit | Category |
| --- | --- | --- | --- | --- |
| S1. "That work" | 6 | A wrong answer, which the run catches | Not needed | Holds. Both readings leave out the disputed piece. |
| S2. A colleague's commit in the same pull request | 5 and 6 | No wrong answer | Not needed | Holds. The looser reading keeps only a commit the colleague didn't touch. |
| S3. Whether "someone else" includes an agent | 6 and 7 | A wrong answer about shaping, which the run catches | Not needed | Holds. "something the run read disagrees with an answer" covers it whoever proposed the solution. |
| S4. Two rows of step 4 fit | None directly | No wrong answer | Not needed | Holds. The developer did both things. |
| S5. Silence about the rest of a commit | 5 and 7 | No wrong answer. Nobody asks about the rest | No | Holds. The part they named is theirs. If an agent wrote the rest, the change should be out and the date is wrong too, which leads back to H1. |
| S6. A public project made private during a run | 2 and 11 | No wrong answer | No | Holds. It was public when it was copied, and a contributor's request still discards the run. |
| S7. A copy made after the AI date | 7 and 8 | No wrong answer. A warning in the late copy would matter only after a wrong answer | Limit 28 covers the warning | Holds. |
| S8. Which run is "the first" | 1 | No wrong answer | Limit 26 gives the reason for the rule | Holds. No reading lets a third run send anything to a model. |
| S9. A comment inside code | 9 | No wrong answer | Not needed | Holds. I checked for a coding claim resting on a comment inside a colleague's code. Step 3 already refuses it: "and never one about how they write code". In the developer's own code, the credit is right either way. |
| S10. A contributor's agreement and the restart | 11 | No wrong answer | No | Holds. They agreed to the same use by the same model. A different model needs a new agreement, since item 3 covers "the named model". |

No category changes. I looked hardest at whether H4 should move down, and at whether H1 and S9 should move up. I also looked again at two entries in the last category:

1. **P1, "that it needs".** It stays there because general rule 3 answers it. It's also the only wording that could reopen M9, so I'd delete those words in any later edit.
2. **P8, a project that fails to copy.** It can let a choice count that otherwise wouldn't, which looks like a break of requirement 8. I left it where it is for three reasons. Requirement 1 asks for that refusal, the harm takes a wrong answer from the developer, and limit 28 names it.

## 4. Where H1 to H4 come from

| Problem | Where it comes from | What leaving something out would do | What it would cost |
| --- | --- | --- | --- |
| H1 | Any version that keeps to work from before AI has to decide this, as long as the date comes from the developer's memory. | Replace each project's date with one calendar date for every project, early enough that no coding agent was available. The date is then a fact, and the question, the "never" answer, and the rule for a missing date all go. This nearly removes H1. | Work between that date and the developer's first use of AI is lost, and someone with only recent work may have none. It changes requirement 1, so it's the maintainer's decision. |
| H2 | Any version that reads text other people may have a claim to has to decide what doubt does. | Reading only public projects makes it rarer and less harmful, because the content is already public. It doesn't remove it, since private content can be published by mistake. | The private projects. The few added words are still needed, and they widen an existing row without adding a rule. A false alarm would then cost the run, and limit 25 already describes the reason that gives not to report. |
| H3 | Rules this procedure could do without. It comes from allowing private projects that other people wrote in. | Reading only public projects removes the question of who has to agree. Allowing private projects where nobody else wrote anything, comments included, does the same and keeps more. For a public project, "a contributor asks" in the table should still become "anyone whose words are in it asks" (M12). | Public only loses every private project. The second choice loses only the shared ones. With public only, item 4, the agreement, and the rule about adding private projects in a new run all go, and requirement 11 has nothing left to cover for now. |
| H4 | Any version that keeps a result after the run has to decide this. | Nothing left out at the start removes it, because any answer can turn out to be wrong. Not keeping the skill would, but the skill is the result. | One row, using the command that already exists. The table can stay the same size if one row covers private content and wrong credit together. |

H3 comes from scope that could be left out. H1 mostly goes away if the date stops being an answer. H2 and H4 would come up in any version. H2 needs a few words in an existing row, and H4 needs one row that uses the existing command. Before adding four fixes, I'd weigh two cuts. The first reads only projects that are public or that nobody else wrote in. The second uses one early date for all of them. Together, they remove more rules than the remaining fixes add. Both change the scope, so the maintainer has to decide.

## 5. Rules the objective doesn't need

| Rule | Why the objective doesn't need it | Whether a requirement asks for it |
| --- | --- | --- |
| Private projects that other people wrote in, with their agreement, and private projects added in a new run | One evaluation on public projects, or on private ones the developer worked on alone, can answer the question. This is the largest saving. | Requirement 11 sets the terms if they're allowed. It doesn't say they have to be. |
| An AI start date for each project | One early calendar date gives work from before AI with less to answer. | Yes, requirement 1. The maintainer would have to change it. |
| The restart, with its count, the history of earlier runs in the report, and limits 24 and 26 | One run can answer the question. I'd still keep it, because without it a single crash ends the evaluation. | Requirement 1 allows it. |
| Using the skill with another model | The evaluation can be judged with the named model. The rule that the skill holds nothing private is needed anyway. | Yes, requirement 10. |
| In step 4, picking from a list, and the claim about what was turned down without a reason | They mostly describe answering an agent, and the second gives a weak claim. Leaving both at "Nothing" also removes S4. | No. |
| In finding 5, the employer row and the text about a constraint record | No employer's project can be read, and a constraint only makes a choice count toward nothing. | No. |
| The paragraph about a stated preference after a discarded run | It isn't a result of the evaluation. | No. |

The other rules protect privacy, credit, or accuracy, and I'd keep them. The text I was given doesn't say how the evaluation judges whether the guidance is useful or the effort reasonable. That may be written somewhere I wasn't asked to read.

## Final list in the first two categories

- **VIOLATION:** none.
- **HARMFUL AMBIGUITY:**
  1. H1. Evidence that the AI start date is wrong takes out one change, and nothing says what it does to later work.
  2. H2. Nothing says whether doubt about private content discards the run or only leaves out the change.
  3. H3. Nothing says whether someone who only commented is a contributor.
  4. H4. Nothing says what happens to the skill, the report, and the verdict when wrong credit is found after the run.
