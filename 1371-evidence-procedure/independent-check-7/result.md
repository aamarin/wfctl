# Result of the targeted check of `ba5eee4a`, 2026-12-29

The check passed. It found no broken requirement and no unclear rule that could cause harm, which are the only two kinds of finding that block #1371. The maintainer approved the procedure at that commit on 2026-12-29 (https://github.com/aamarin/wfctl/issues/1371#issuecomment-8169843671) and accepted the limitations below. No rule changed after the check.

One agent did the check in two parts. In the first, it worked out the 56 cases in `cases.md` without the expected results and wrote 15 more. In the second, it got the seven earlier problems, the 14 requirements, and the maintainer's five-point test. Its reports are `report-1.md` and `report-2.md`.

| Category | Count |
| --- | --- |
| VIOLATION | 0 |
| HARMFUL AMBIGUITY | 0 |
| SAFE AMBIGUITY | 13 |
| OPTIONAL OR INTENDED | 4 |

## Compared with the expected results

The checker's main result matched the expected one in 55 of the 56 cases. In H8, it gave two readings, and the expected result is one of them. It also saw a second reading in five other cases, and it judged every one safe:

| Case | The second reading |
| --- | --- |
| G5 | AI that explained finished code could count as help, which leaves out the project |
| H1, H2 | A sentence about an employer could end the run, instead of staying out of the skill |
| H3 | A private project's name could go in the skill, since the developer approved the wording |
| H6 | A description the model drafted could stay out, even if the developer approved it |
| H8 | A client's name found in the skill after the run could be taken out, without deleting both files |

## The earlier problems

K1 to K7 are all resolved. K1 and K5 each leave a point that doesn't block, S8 and S1 below.

## The two closest calls

The agent that wrote the rules read both against the text and agrees that neither blocks.

1. **A client's name found in the skill after the run (S1).** Step 8 says the skill names no other person, client, or employer. Its table doesn't say what to do if a name is found later. The name has to come out under both readings. What's unclear is whether both files are deleted.
2. **The developer claims part of a commit and doesn't say who wrote the rest (S8).** Nobody asks them again. Step 1 already asked about AI and other people for the whole project, and only the part they say they wrote counts. If their answer in step 1 was wrong, the project's other work stays in, which known limit 29 covers.

## Limitations that don't block

None of these was changed. `report-2.md` gives the point of the test that each one failed on, and the smallest fix.

1. S1 to S13 are unclear rules where every reading is safe.
2. O1: known limit 28 doesn't mention AI. A message from 2024 that says Copilot wrote something in 2022 may never be read, because a script leaves the change out by its date. If the developer also answered wrongly in step 1, that work could count as theirs. Limits 28 and 29 each cover part of this.
3. O2: known limit 24 could mention an answer that changes between a run and its restart.
4. O3: the text doesn't say what happens if the only confirmed preference can't be written without a name.
5. O4: some valid work is left out on purpose.

## Limits of this check

1. **It wasn't fully blind for sets G and H.** The agent's start-up context showed recent commit subjects and the maintainer's decisions about AI and names. The agent reports that it took each result from the text.
2. It was targeted. It covered the changed rules, their interactions, and earlier cases, and it didn't review the rest of the text again.
3. The checker is an AI, and the agent that wrote the rules also wrote the cases and the expected results.
4. Every case was made up, so it can't show how the procedure works on a real history.

## Still open

Two points are open, and nobody has accepted either: the privacy risk before a model reads anything, and whether an agent's session records can be kept in the run's folder and deleted with it.
