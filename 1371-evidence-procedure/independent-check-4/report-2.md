# Independent check, part 2

I read phase-2.md in full after report-1.md was saved, and I haven't changed report-1.md. The same limits applied: I read no other files, ran no git, gh, or wfctl command, and used only made-up cases.

"M1" to "M9" are the earlier problems. My own problems from part 1 are "P1-M1" to "P1-M10" and "P1-N1" to "P1-N14".

## Result in short

- **Earlier problems:** seven of the nine are resolved. M6 and M9 are still possible, but only at the moment when the sources are copied, and both come from the same sentence (P1-M2).
- **Requirements:** the text breaks requirement 6 in three places and requirement 5 in one of them. It's also broader than requirement 8, which was decided after the text was written. It meets the other seven.
- **Problems that break a requirement:** P1-M1, P1-M2, P1-M4, and P1-N9. P1-M8 breaks one under one of its two readings.

## 1. The nine earlier problems

| Problem | Label |
| --- | --- |
| M1. A source taken off the list isn't checked | RESOLVED |
| M2. The developer answers only once | RESOLVED |
| M3. Content stays after a withdrawal | RESOLVED |
| M4. Content permitted once turns up in a second source | RESOLVED |
| M5. A kept fact is deleted and a colleague's code counts | RESOLVED |
| M6. Losing a later record moves a choice before the AI date | STILL POSSIBLE, at the copying stage only |
| M7. An answer about a constraint outlives its source | RESOLVED |
| M8. The question about other sources waits | RESOLVED |
| M9. A record is gone from one source and still in another | STILL POSSIBLE, at the copying stage only |

I didn't label any of them EXCLUDED. The scope does refuse stored excerpts and evidence from an earlier run, which several of the old cases needed. Each problem still has a version that fits one run and one restart, so I judged that version.

### M1. RESOLVED

**Version I tried.** Run 1 reads project P, whose commit message describes a client's module, and project Q. The run finds the module in Q and is discarded. The restart leaves Q out.

**Result.** Nothing from P is left to check. "Everything from the run" is "its whole private folder, including a draft report or skill", and "It uses no evidence, answer, or list from the one before." If run 1 had finished before the module was found, the table deletes the report and the skill, whichever project the rule came from.

**What's left.** If the restart lists P again, the developer has to notice that P describes the module. That's the open privacy risk and not this problem.

### M2. RESOLVED

**Version I tried.** Client material is added to a project between run 1 and the restart. In a second version, it's added a minute after the developer answers and before the script copies the source.

**Result.** The first version is covered by "The developer answers for every source at the start of each run." The second is covered by the order of the steps. The copy is made "at a fixed commit", the script's list is made from that copy, and "The developer sees what would be sent, and approves it." Nothing added after the copy can reach the model, because "the run reads only its own copies."

### M3. RESOLVED

**Version I tried.** A contributor to a private project says "delete everything the day I withdraw" and withdraws during the run, after the run, or while the machine is off after a crash.

**Result.** There's no storage time to wait for. During the run, everything goes "as soon as the run notices the loss or the developer reports it". After it has finished, the report and the skill are deleted with one command. After a crash, the next start deletes everything "before it does anything else", which is the one delay that requirement 3 allows.

### M4. RESOLVED

**Version I tried.** Permission for a repository is withdrawn while its fork is also on the list. In a second version, the restart lists only the fork.

**Result.** In the first version, the withdrawal deletes everything, "for any source", so the fork's copy goes too. There's no "set aside" anywhere in the text. In the second, "A project and its forks and copies go on or off the list together", so the fork can't be listed without the repository.

### M5. RESOLVED

**Version I tried.** The commit names a colleague, the developer names no part, and someone asks for the note that says "shared" to be deleted.

**Result.** "The developer or a contributor asks for any of the evidence to be deleted" discards the whole run. A restart reads the coauthor line again and calls the commit shared again.

**A nearby version that gives a wrong result.** The repository's commit names only the developer, and a clean copy in the pull requests names the colleague. If the pull requests can't be copied and the developer says they wrote everything, the colleague's code counts. I don't label M5 STILL POSSIBLE for this, because the old problem let the code count with no claim from the developer, and here it needs a wrong answer from them. It's the same gap as P1-M2, and the fix for P1-M2 closes it.

### M6. STILL POSSIBLE, at the copying stage only

**Version.** The code is from before the AI date. The developer's review comment about the same choice is from after it, and it's in the pull requests. The repository is copied, which starts the run. The pull requests then can't be copied.

**Result.** With the comment, the period is Unknown, because of "records from both sides of it". Without it, the period is Pre-AI. The deciding words are "If a source can't be copied, it comes off the list." The run goes on, and three such choices could be described as an original practice. The developer hasn't made any mistake.

**Where it's resolved.** Once the copies exist, losing the comment discards the run: "The run's own copy of a source can't be read". The problem also goes away if a failed copy takes the whole project off the list, but the text names only "its forks and copies", and I read pull requests as neither.

**It can be worse.** If a choice with an Unknown period counts toward nothing, which is one reading of P1-M6, this loss makes the choice start counting.

### M7. RESOLVED

**Version I tried.** The developer says a rule didn't apply because of something a pull request showed, and the pull requests are then lost or withdrawn. In a second version, the restart asks again.

**Result.** The loss discards the run, answer included. The restart "uses no evidence, answer, or list from the one before", so the developer has to answer again. A failed copy can't cause this one, because the constraint question comes after the sources are copied.

### M8. RESOLVED

**Version I tried.** Private content is found in project Q, and project P describes it. Nobody thinks of P until the restart.

**Result.** Nothing waits, because P's content is deleted at the same moment as Q's: "Any loss discards the whole run." Before the restart reads anything, the developer answers for P again, including that it "has never held their material".

**What's left.** Nobody is told to ask whether P describes what was found in Q. That depends on the developer recognizing it, so it's part of the open privacy risk.

### M9. STILL POSSIBLE, at the copying stage only

**Version.** The repository and its pull requests hold the same commit. The repository can't be copied, and the pull requests can.

**Result.** The text gives two results. By "If a source can't be copied, it comes off the list", only the repository goes, and the commit in the pull requests counts. If "A project and its forks and copies go on or off the list together" covers pull requests, both go, and the commit doesn't count. The version that counts has also lost anything only the repository would have shown, such as a line-level note from an agent.

**Where it's resolved.** For a repository and its fork, the same sentence takes both off, so there's one result. For any loss after the copies are made, the run is discarded.

## 2. The ten requirements

| Requirement | Verdict | Deciding words |
| --- | --- | --- |
| 1. Own projects, one run, refusals | Meets it | "It's the developer's own project", "every other contributor agreed", and "Agent transcripts are refused, and so is anything kept from an earlier run". Finding 1 still describes external repositories and transcript folders, but "Where a finding seems to differ, this section applies" |
| 2. Private content and withdrawals delete everything at once | Meets it | "During a run, the deletion happens by itself, as soon as the run notices the loss or the developer reports it" |
| 3. Automatic cleanup, with the crash exception | Meets it | "deleted automatically", "A crash is the one exception to cleaning up at once", "If a deletion fails, everything stops", and "There's no scheduled cleanup" |
| 4. The report and the skill are kept, and wait for the deletion | Meets it | "The run has finished only once the deletion succeeds. Until then, the report and the skill can't be used" |
| 5. Another human's code counts only for the named part | Breaks it in one case. Meets the second half | The rule for shared commits is right. But a commit is shared only when it names the other person or the developer says so, and it otherwise counts for "All of it", even when a pull request shows a colleague's work (P1-M1). For the second half: "The method never works out who wrote what" |
| 6. Contradictory evidence is Unknown, a loss never helps, and order doesn't matter | Breaks it in three places | "If a source can't be copied, it comes off the list" (P1-M2). The closed list of conflicts in group 2 (P1-M1). "none has a sign of an agent", which ignores the developer's own answer (P1-M4). For the order of events, all losses meet it, and one reading of P1-M8 doesn't |
| 7. A coding claim needs the developer's code, which shows the choice | Meets it | "one record is code, is human-authored, and shows the choice itself. A message that describes the code can't stand in for it" |
| 8. Using the skill with another model | Meets part of it. The rest is too broad or missing | "Since it holds no source text, using it with another model needs no new permission". See below |
| 9. Losing valid evidence is acceptable | Meets it | "When there's doubt, evidence is left out" |
| 10. The broader goal is kept apart | Meets it | "The reusable skill's goal doesn't change" and "They don't say that the rest is impossible or unwanted" |

**Requirement 8 in detail.** The maintainer decided it after the text was written, so this is an update the text needs and not something its author overlooked.

1. The text's reason is that the skill "holds no source text". The requirement asks for more: the skill may contain only approved guidance that's authorized for that use. A rule can contain no source text and still give away private project information, such as "In the payroll importer, retry when the ledger is locked". The text lets that rule go to any model, and the requirement doesn't.
2. The text doesn't say that permission for the evidence, or for private project information, stays with the named model. The report has project names, commit IDs, and the developer's reasons, and it's in the same folder as the skill.

## 3. My ten MATERIAL problems, with the requirements in hand

| Problem | Against the requirements | Where it comes from | Label now |
| --- | --- | --- | --- |
| P1-M1. Evidence of another writer is ignored unless it takes a listed form | **Breaks 6**, because contradictory evidence isn't Unknown. **Breaks 5** as a result, because a colleague's code counts without a named part. The text's own default says the opposite, so it also contradicts itself | Any version | MATERIAL, could cause harm. Unchanged |
| P1-M2. A source that can't be copied is dropped and the run goes on | **Breaks 6.** The run "starts when the first source is copied", so a later failed copy is a loss within a run | Any version that treats a repository and its pull requests as two sources. In this scope, it's the only loss that doesn't discard the run | MATERIAL, could cause harm. Unchanged, and it now also explains M6 and M9 |
| P1-M3. "Someone else wrote part of it" can or can't be taken back | Every result meets the requirements | Any version | MATERIAL, but **both results are safe**. My earlier label was too strong |
| P1-M4. A commit the developer says an agent wrote is labeled Pre-AI | **Breaks 6**, for the period only. The start date and the answer contradict each other, so the period should be Unknown. Judgment and coding don't change | Any version that sorts by a start date | MATERIAL, could cause harm. Unchanged |
| P1-M5. Contributors aren't asked about the two kept files | Breaks none. Requirement 1 says that contributors must have agreed, and not to what. Requirement 4 keeps the files on purpose | Any version that keeps a report and allows contributors | **Lowered.** It's a question for the maintainer, not a defect. If contributors should agree to the kept files, it's MATERIAL again |
| P1-M6. Whether an Unknown period counts | Every result meets the requirements, once P1-M2 is fixed | The clash between the default and step 7 would be in any version. The coverage rule makes it matter more here | MATERIAL, both safe. Unchanged |
| P1-M7. One record or the whole commit | Every result meets the requirements. The developer says they wrote the code, so requirement 7 holds | Any version | MATERIAL, both safe. Unchanged |
| P1-M8. A named part turns out to be an agent's | One reading **breaks 6**: the same fact counts or doesn't, depending on whether the developer first claimed the part. The reading I'd pick meets it | Any version | MATERIAL. No one else's work is credited either way |
| P1-M9. Which date a commit has | Every result meets the requirements | Any version. The narrower scope makes the date decide whether a commit is read at all | MATERIAL, both safe. Unchanged |
| P1-M10. The report after a failed deletion is fixed | Every result meets requirements 3 and 4 | The narrower design, which ties finishing to the deletion | MATERIAL, both safe. Unchanged |

None of the ten is something the narrower design leaves out on purpose. Known limit 24 comes closest to P1-M2, but it covers a project that's off the list in a new run, not a source that fails during a run.

**Labels I changed:**

1. **P1-M3 goes down, from harmful to safe.** The only evidence of a colleague is the developer's own earlier answer. If they see that answer and correct it, trusting the correction is what the procedure does everywhere else, such as in C3. The text still allows two results, so it stays MATERIAL.
2. **P1-M5 goes down to a question.** I had assumed that contributors must agree to the kept files, and no requirement says so.
3. **P1-N9 goes up, from MINOR to MATERIAL.** Requirement 8 makes the text's rule about other models too broad, and following it could send private project information to a model that wasn't permitted to have it. P1-N8 is part of the same fix, since the skill should hold only confirmed preferences.

None of these changes is because the scope is narrow.

## 4. What the scope doesn't need, and what the problems point to

**Rules this scope doesn't need:**

1. The second table in step 7, for shared commits (P1-N11).
2. A separate group for an unrecognized identity (P1-N12).
3. Four rows of the discard table that have one outcome (P1-N13).
4. The sentence about one period corroborating another (P1-N14).
5. In finding 1, the side, transcript folders, external repositories, and branches for each source (P1-N6).
6. In finding 5, a preference record that's kept and linked to decisions. In one run, the report's list of candidates does the same job.

Removing these changes no result.

**Wording gaps or too much design?** Mostly wording gaps, with one part that's still too complicated.

- **Step 8 is the right size.** "Any loss discards the whole run" is what resolves the earlier problems about loss, and every loss I tried after the copying stage gives one result. P1-M2 is one sentence in step 1 that doesn't follow that rule.
- **P1-M2, P1-M4, P1-M6, P1-M9, P1-M10, and P1-N9 are wording gaps.** One or two sentences fix each one, and no new rule is needed.
- **Step 3 is still too complicated.** Four of my ten problems come from it: P1-M1, P1-M3, P1-M7, and P1-M8. It sorts by commit in two tables and by record in seven groups, and the two don't always agree. One question for each record, with four outcomes (human-authored, AI-assisted, in conflict, and Unknown), would settle P1-M7 and leave fewer places for the other three. Each of the four can also be fixed with a sentence, but that adds to the part that's already the heaviest.

## Final list: problems that break a requirement

| Problem | Requirement | Smallest fix |
| --- | --- | --- |
| P1-M1. Evidence of another writer is ignored unless it takes a listed form | 6, and 5 as a result | Add to group 2: "or anything else in a source that says another person or an agent wrote it" |
| P1-M2. A source that can't be copied is dropped, which leaves M6 and M9 possible | 6 | "If a source can't be copied, its whole project comes off the list, including the repository and the pull requests" |
| P1-M4. Pre-AI ignores the developer's answer that an agent wrote it | 6 | Add "or an answer that an agent wrote any of it" |
| P1-N9. The rule about other models is broader than the maintainer's decision | 8 | "Using the skill with another model needs no new permission if it holds only confirmed preferences and no private project information. The report and the evidence stay with the named model" |
| P1-M8, under one reading only | 6 | "If they settle it by saying that an agent wrote any of the part, the part is no longer named" |

**Still open, and not counted here:** the privacy risk in "What protects private content before a model reads it", and whether an agent's session records can be kept in the run's folder and deleted with it. Nothing in this check resolves either one.
