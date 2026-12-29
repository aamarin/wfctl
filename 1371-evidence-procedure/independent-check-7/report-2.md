# Targeted independent check, part 2

Checked: `procedure.md` (the text at `ba5eee4a`) against `phase-2.md` and the findings in part 1. Every example is made up. Part 1 is unchanged.

| Category | Part 1 | Now |
| --- | --- | --- |
| VIOLATION | 0 | 0 |
| HARMFUL AMBIGUITY | 0 | 0 |
| SAFE AMBIGUITY | 13 | 13 |
| OPTIONAL OR INTENDED | 4 | 4 |

**Blocking findings:** none. **K1 to K7:** all resolved. None is still possible in the form the last check found. K1 and K5 each have a nonblocking leftover (S8 and S1).

I decided each category again. None moved, but my reasons changed for S1, S7, and S8, and part 1 was wrong on one point in S7.

## 1. The problems the last check found

| Problem | Resolved? | The rule that resolves it |
| --- | --- | --- |
| K1 | Yes | Step 1 asks about the whole project before anything is read: "Nobody else wrote anything in it" and "No AI tool helped with any of its work". Step 3, item 3, handles a changed answer: "or isn't sure whether it did, the project is left out". It also handles a lapse of memory: "If they only can't remember the piece, and step 1's answers still hold, only the piece is left out". Nobody asks a second time why the rest of a commit isn't theirs (S8) |
| K2 | Yes | Step 1, condition 3: "Help includes writing code or text, suggesting a solution, and giving a reason that influenced an engineering decision". Step 4: "If it came from AI, the whole project is left out" |
| K3 | Yes | Step 6: "the whole project is left out, along with its forks and copies". Step 1: they "go on or off the list together" |
| K4 | Yes | Step 6: "It's also true if the date already leaves out the change with the sign, such as a commit from 2022 that was merged in 2023" |
| K5 | Yes | Step 8, item 1: the skill "names no other person, client, or employer, and says nothing private about any of them or about a project". What can't be written that way "stays out of the skill". Item 2 has the same rule for the report. A private fact found after the run fits the table's first row, and both files are deleted. A name alone is S1 |
| K6 | Yes | Step 1, condition 2, covers "issues". Item 2 lists the accounts on them, and "a project whose issues can't be listed is left out". If the list shows another person, "the run is discarded" before anything reaches a model |
| K7 | Yes | Step 7: "A choice counts once". Step 8's last row deletes the report and the skill when something "shows, or may show, that a choice shouldn't count", and covers "any rule in steps 2 to 7" |

## 2. The requirements

I found nothing in the text that breaks a requirement.

| Requirement | Met? | The words that meet it |
| --- | --- | --- |
| 1. Scope and refused sources | Yes | The four conditions in step 1, "agent transcripts are refused, and so is anything kept from an earlier run", "If any part of a project can't be copied", and "At most two runs can send anything to a model" |
| 2. Private content is deleted when found | Yes | Step 8's first two rows, "'not sure' is enough", and "the deletion happens by itself". S2 covers a sentence that the developer offers |
| 3. Automatic deletion | Yes | "the temporary evidence is deleted automatically", "A crash is the one exception", "If a deletion fails, everything stops", and "There's no scheduled cleanup" |
| 4. Kept on purpose, and unusable until the deletion succeeds | Yes | "Until then, the report and the skill can't be used" |
| 5. Only work the developer says they wrote | Yes | Step 3, item 4: "Only the developer's answer makes one theirs" |
| 6. Conflicts are left out | Yes | "Nobody settles a disagreement about who wrote or shaped something" |
| 7. The cutoff, AI, and bots | Yes | Step 1, condition 3, and step 6: "If anything shows, or may show, that AI helped with work from before the cutoff, the whole project is left out". For a bot: "A change is left out whole" |
| 8. Losses and order | Yes | "Leaving out a change or a project never helps a choice", and "the one that deletes more applies". G22 gives the same result in both orders. Limits 24 and 28 are the known exceptions |
| 9. Coding needs the developer's code | Yes | Step 7: "when one of those pieces is code", where those pieces show the choice and are the developer's own |
| 10. The skill and other models | Yes | Step 8, items 1 and 3. See S1 and S3 |
| 11. A mistake found after the run | Yes | Step 8's last two rows |
| 12. No relaxing to get more | Yes | "it's never a reason to relax a rule" |
| 13. The long-term goal stays apart | Yes | "The reusable skill's goal doesn't change", and the list of what waits |
| 14. Descriptions | Yes | "marked as the developer's statement with its date", "names the confirmed preferences it explains", and "Nothing says that the history proved it" |

The privacy risk before a model reads anything, and whether session records can stay in the run's folder, are both still open. I treat neither as resolved, and neither is a new problem.

## 3. The findings from part 1, through the test

### S1. A name found in the skill after the run (H8)

1. **Requirement:** 10. The skill "must exclude names". Requirement 2 applies too if the name is private.
2. **Scenario:** in scope. The developer approved a rule that names a former client, didn't notice the name, and finds it after the run has finished.
3. **How the text could permit the harm:** not established.
   - Reading A: the name is, or may be, private and not permitted, so the first row deletes both files.
   - Reading B: no row fits a name that's public knowledge. The table deletes nothing, but item 1 still says that the skill "names no other person, client, or employer", so the rule comes out.
   - For harm, the name has to stay and the skill has to stay in use. That needs a third reading, where item 1 stops applying once the skill is written. The text goes against it. Item 1 describes what the skill holds, not a check made once. It then says "That's why using it with another model needs no new permission". A skill with a client's name in it no longer has that reason, so the text doesn't allow another model to use it.
4. **Existing safeguard:** yes. Item 1's rule and the sentence that depends on it, the developer's approval of the wording, and the command that deletes both files. Nothing can take back what was already sent, under any reading.
5. **More scope needed:** no. A few words in the table would settle it.

**Result:** SAFE AMBIGUITY. It fails points 3 and 4. What's unclear is how much is deleted, not whether the name may stay. In part 1, I said that it would become harmful if item 1 were only a check at writing. That would still conflict with requirement 10, but the words don't support that reading.

### S8. The developer points to part of a commit and doesn't say where the rest came from (X5)

This is the second closest.

1. **Requirement:** 7, and 1 if another person wrote the rest.
2. **Scenario:** in scope. In step 1, the developer forgets that Copilot wrote half of a 2022 commit. In step 3, they say "only this function is mine", and give no reason.
3. **How the text could permit the harm:** partly established. Item 3 applies when the developer "now says that AI helped", and they haven't. On one reading, the answer "may show" AI help, and the project goes. On the other, step 1's answer stands, and the run goes on with a project that should have been left out. Even then, only what the developer says they wrote "without AI or another person" counts, so nothing AI wrote is credited to them.
4. **Existing safeguard:** yes. Step 1 asked about exactly this work in the same run, step 3's question names AI and other people again, and "aren't sure" is enough to leave out the project. What's left is a wrong answer in step 1, which limit 29 describes.
5. **More scope needed:** no. One follow-up question would do.

**Result:** SAFE AMBIGUITY. It fails points 3 and 4.

### S2. A sentence about an employer (H1, H2, H9, X9)

1. **Requirement:** 10 and 14, and possibly 2.
2. **Scenario:** in scope. The developer offers a sentence about something a former manager hid.
3. **How the text could permit the harm:** not established. On one reading, the first row ends the run. On the other, the sentence "stays out of the skill", and the run goes on with it in the notes until the end. Requirement 2 says that private content is deleted when it's found, so I checked whether the second reading breaks it. I don't think it does. Requirement 10 deals with wording for the skill by excluding it, and would have little to do for private information if every such sentence had to end the run. If the fact turns up in a project, the first row applies without any doubt.
4. **Existing safeguard:** yes. Neither kept file may hold it, no other model may receive it, and the notes are deleted automatically when the run ends. The named model has already received the sentence under both readings.
5. **More scope needed:** no.

**Result:** SAFE AMBIGUITY. It fails points 3 and 4. If the maintainer means requirement 2 to cover a sentence the developer offers, the text should say that the first row applies.

### S7. An AI's idea from one project, used in another (X4)

**Correction to part 1.** I said that step 4 stops the choice in the second project. That's true only if the developer added no reason of their own. If they did, step 4 allows a claim about that reasoning "even if the solution came from somewhere else".

1. **Requirement:** 7.
2. **Scenario:** in scope. Copilot suggested a design for project A in 2022. The developer used it again in B, gave their own reason, and typed B alone.
3. **How the text could permit the harm:** not established. Condition 3 covers "suggesting a solution, and giving a reason that influenced an engineering decision". Copilot's suggestion is the solution in B, so B is left out. Saying that AI helped only with A ignores that definition. Even then, the claim covers only the developer's own reasoning and the code they typed.
4. **Existing safeguard:** yes. Condition 3 and its "not sure" rule, and step 6 if a sign turns up.
5. **More scope needed:** no.

**Result:** SAFE AMBIGUITY. It fails points 3 and 4.

### The other findings

| Finding | 1. Requirement | 2. In scope? | 3. Does the text permit harm? | 4. Safeguard | 5. More scope? | Result |
| --- | --- | --- | --- | --- | --- | --- |
| S3. The name of the developer's own private project | 10 | Yes | No. Permission "doesn't transfer" between models, but here the developer approved these exact words for any model. It names nobody else | The approval, and "nothing private ... about a project" | No | SAFE. Fails 3 |
| S4. A description the model drafted | 14 | Yes | No. The requirement is "their own approved statement", and they approved the exact words. It counts toward nothing | The approval, the mark, and the date | No | SAFE. Fails 3 |
| S5. AI that had no effect | 7 | Yes | No. A rejected suggestion is still "suggesting a solution", so the project goes. An explanation that influenced nothing isn't assistance under the requirement either | "Not sure" leaves out the project | No | SAFE. Fails 3 |
| S6. A sign in a fork | 7 | Yes | No. The original stays only on a narrow reading, and only if the AI's change isn't in it | "go on or off the list together", and step 2's rule that the same work is one change | No | SAFE. Fails 3 and 4 |
| S9. Published text copied in | 6 | Yes | No. The piece never counts, and the readings differ only in whether the run ends | Step 3's table | No | SAFE. Fails 3 |
| S10. A stranger's issue that was deleted before the run | 1 | Yes | No. The project should have been refused, but nothing the stranger wrote was read, kept, or credited | Step 3, item 3, discards the run for this, and the last row covers rules in step 3 | No | SAFE. Fails 3 |
| S11. A sign after the run in a project already left out | 11 | Yes | No. Nothing from that project counted | Step 6 already left it out | No | SAFE. Fails 3 |
| S12. A project named after a person, in the report | None. Requirement 10 is about the skill | Yes | No. The report's own rule leaves out names, and the report goes to no other model | "It names no other person" | No | SAFE. Fails 1 and 3 |
| S13. A run discarded before anything was sent | 1 | Yes | No. The requirement counts runs that sent something, and the text says "can send anything to a model". The other reading allows fewer runs | The maintainer checks the limit | No | SAFE. Fails 3 |
| O1. Limit 28 doesn't mention AI | 7 and 8 | Yes | Yes, in one case. If the developer is wrong about AI, and the only sign is in a message from 2024, AI's work could count as theirs | None that reads the message. But limit 28 is a known exception in requirement 8, and limit 29 covers the wrong answer | No | OPTIONAL. Fails 1, since it's a limit already listed, not a new breach |
| O2. A changed answer in a restart | 8 | Yes | No. The new answer makes the work count, not the loss. Requirement 8 covers what happens within a run | Step 1 asks again, and limit 24 is a known exception | No | OPTIONAL. Fails 1 and 3 |
| O3. The only confirmed preference can't be written | 10 | Yes | No. The skill is empty, or there isn't one | Not needed | No | OPTIONAL. Fails 3 |
| O4. Valid work left out | 12 | Yes | No. Requirement 12 accepts this | Not needed | No | INTENDED. Fails 3 |

## 4. Nonblocking limitations

**Safe ambiguities**

| Finding | Failed on | Smallest fix, if wanted |
| --- | --- | --- |
| S1. A name found after the run | 3 and 4 | Make step 8's last row cover a report or a skill that breaks a rule in this step |
| S2. A sentence about an employer | 3 and 4 | Say whether the first row covers what the developer offers |
| S3. The name of a private project | 3 | Say whether a private project may be named |
| S4. A description the model drafted | 3 | Say that approving the exact wording is enough |
| S5. AI that had no effect | 3 | Say that a rejected suggestion still counts as help |
| S6. A sign in a fork | 3 and 4 | Say "and the project it was forked from" |
| S7. An AI's idea used again | 3 and 4 | Say that it counts as help in each project that uses it |
| S8. A partial answer | 3 and 4 | Ask why the rest isn't theirs |
| S9. Published text copied in | 3 | Repeat step 1's exception beside the table |
| S10. A deleted issue | 3 | Say that a false answer in step 1 also deletes both files |
| S11. A project already left out | 3 | None needed |
| S12. A project named after a person | 1 and 3 | Use a label in the report |
| S13. A run that sent nothing | 3 | None needed |

**Optional improvements**

1. O1: add "or that AI helped with the project" to limit 28. Fails point 1.
2. O2: add a changed answer to limit 24's example. Fails points 1 and 3.
3. O3: say that there's no skill if no preference can go in. Fails point 3.

**Evidence left out on purpose**

O4: valid work in a project that AI helped with once before the cutoff, in a fork of one, in a bot's change, in a project whose issues can't be listed, and an explanation that's only in an issue. Fails point 3.

None of the fixes is needed for the text to meet the requirements.
