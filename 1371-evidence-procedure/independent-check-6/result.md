# Result of the independent check of `0b7fd38e`, 2026-12-28

The check found no clear reading of the rules that causes harm, but four unclear rules that could. #1371 treats that as a failed check, so the procedure isn't ready and #1305 stays blocked. No rule, script, or test changed after the check.

One agent did the check in two parts. In the first, it worked out 114 made-up cases without the expected results and wrote 25 more. In the second, it got the 24 earlier problems and the 14 requirements. Its reports are `report-1.md` and `report-2.md`. The first part reported six unclear rules, H1 to H6, and the second lowered H3 and H6 to safe.

## The four that could cause harm

I checked each one against the text, and all four hold.

| | What's unclear | What could go wrong | How likely |
| --- | --- | --- | --- |
| H1 | When the developer wrote only part of a change, or can't remember, nobody asks who or what wrote the rest | An agent's sign never appears, and the project's other work counts | The question comes up often. An agent having written the rest is much less likely |
| H2 | Whether AI that gave only advice counts as an agent | A reason that came from ChatGPT in December 2022 is credited to the developer | Low |
| H4 | Which date matters when an agent's commit from 2022 was merged in 2023 | Only that change is left out, and the project's other work counts | Very low |
| H5 | The skill may hold "nothing private about a project", and the rule doesn't name people, clients, or employers | A private fact about someone goes to any model, and can't be taken back | Low, since the developer approves every word |

H2 and H4 became possible when the cutoff moved from 2021 to 2023, and so did the part of H1 about an agent. H5 comes mostly from letting descriptions of how the developer thinks into the skill. Both changes were made on 2026-12-28, just before this check.

## Smaller mismatches with the requirements

1. **Issues (S5).** Step 1 doesn't name issues that other people opened. Leaving the project out is the safe reading, and adding the word settles it.
2. **Duplicates (S7).** Step 8's last row names steps 3 to 6, so two choices that turn out to be one after the run may not be covered. "Steps 2 to 7" settles it.
3. **The number of runs (S6).** The checker calls this a break, because runs that send nothing to a model aren't limited. The maintainer accepted that counting on 2026-12-28, so the text is right, and the requirement I gave the checker was too short.

## Compared with the expected results

Every case that was compared matched. A9 and C14 give a Yes from what can still be read, and both are refused cases that `expected.md` leaves out of the comparison.

## The earlier problems

21 of the 24 are resolved or excluded. Three are still possible in part: old-H1 and L9 through H4, and L11 through H5.

## Is the remaining complexity needed?

The maintainer asked for this before any other rewrite. H1, H2, and H4 have one cause. The rules ask about AI one piece at a time, although any AI before the cutoff already leaves out the whole project. One question for each project in step 1 can replace that: "Did any AI tool help with anything in this project before 2023, including code, a solution, or a reason?" A yes or "not sure" leaves the project out. A sign found later contradicts that answer, whatever its date, so it leaves the project out too. Step 1 already asks the same kind of question about other people, which covers the rest of H1.

H5 needs one line: the skill names no other person, client, or employer, and says nothing private about anyone or any project.

None of this has been written into the rules or tested.

## Still open

The privacy risk and the cleanup of an agent's session records are still open, and nobody has accepted either.
