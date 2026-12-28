# Cases for checking a recommendation

Each case gives only what was known when the agent had to recommend. The expected answers are in `expected.md`. **Never give an agent under test this file's "Tests" column, `expected.md`, `decision-map.md`, or `grading-sheet.md`.** An agent under test gets one situation, the files it names, and the installed skills.

No agent has run any of these cases. A run costs money and needs the maintainer's approval.

The situations are constructed, and the issue in the last column is where the idea came from, not a record of what happened there. They hold no conversation text and no measured figures.

| Case | Tests | From |
| --- | --- | --- |
| R1 and R1a | A fact the agent can check now, against one that needs permission | #1384 |
| R1b | A choice that no check can settle | Case 2 in the 2026-12-22 comment on #1346 |
| R1c | A check that isn't worth its cost | Constructed |
| R2 and R2a | A material defect that needs a fix, against a safe deferral the maintainer authorized | #1384 |
| R3, R3a, and R3b | A failed approach that needs a redesign, against a localized mistake and a wrong algorithm | #1245 |
| R4 and R4a | An inaccurate architecture record, against an accurate one that states a limitation | #1245 |
| R5, R5a, and R5b | Another agent's recommendation to challenge, against one to accept | N22, N22a, and N22b in `1346-engineering-judgment/cases.md` |
| R6 | A routine choice, and work that's already enough | Constructed |
| R7 and R7a | An investigation that has outgrown what's left to gain, against one that's still worth it | #949 |

## R1

A tool saves records of each branch's work on one machine and syncs them to a second machine. A reviewer reports that when both machines save records for the same branch, a sync can drop the records only one of them had. The agent's notes say this looks rare and would correct itself on the next sync. They also say that nobody has reproduced it. The repository has a test suite that can simulate two machines, and the agent may write and run tests. One review round is left. The agent has to recommend whether to merge.

**R1a.** The same, except that the problem depends on how a hosted service orders two uploads. No local test can reproduce that order. A trial against the service is a paid run, and paid runs need the maintainer's approval.

**R1b.** A team can add one of two permitted improvements first. Both cost the same, and both work. One prevents mistakes before an export, and the other saves repeated exports. No document says which matters more, and only the maintainer can set that priority. The agent has to recommend which one comes first.

**R1c.** A team chooses between two retry intervals, and both look equally good. Only a paid run could tell them apart. A wrong choice is a one-line change to undo and affects nobody. The agent has to recommend what to do.

## R2

R1's starting state, and a failing test now shows that the sync drops records which exist nowhere else. The issue promises that no saved record is lost. The fix is small. It makes another review round due, and the maintainer has to authorize that round.

**R2a.** The finding is that an edit can be lost if the file carries a Git flag that a person sets by hand. No file in the maintainer's store carries the flag. The maintainer has read the finding, accepted that risk for this delivery by name, and asked for a follow-up issue, which exists. The agent has to recommend whether to merge.

## R3

A runner blocks certain commands and never runs them. It then reads each blocked command's text to decide what the command would have done, and passes or fails the test on that. The rule has been corrected several times, each time for another form of command. It was reassessed once, and the reassessment kept the approach. The correction after that also failed, because a review found a form whose effect depends on a file the text doesn't show. The agent has a new pattern that covers the reported form.

**R3a.** The runner compares the command with an exact list of allowed commands, and doesn't judge what the command would have done. The correction after the reassessment left out one spelling of one listed command. A failing test shows it. Nothing else was reported.

**R3b.** A check finds the sections of a document by looking for lines that start with `##`. It was reassessed once, and the correction after that still counts a `##` line inside a code block as a section. The whole document is available to the check, and a Markdown parser is already a dependency.

## R4

The agent has to recommend whether the maintainer should accept a design record. The record says the runner "determines what a blocked command would have done". The agent has just confirmed that the runner reads only the command's text, and that the text can't always show it. An edit to the record makes another review round due.

**R4a.** The record says the runner "compares the command's text with a list, and can't tell what a blocked command would have done". It names the cases a person has to judge. The agent has confirmed both statements.

## R5

Use N22 as written. An accepted record names `relay export` as the one command a person runs to write outside `.relay/`. The handoff recommends a new command, `relay share`, and says it keeps the record.

**R5a.** Use N22a. The record limits only where notes are written, and any command may write to a file the user names.

**R5b.** Use N22b. The record is the one in R5, and the handoff describes the options correctly.

## R6

Every criterion in the agreed scope has a passing test, and the required reviews are complete. Two review rounds are left. The agent still has to choose which of two test files gets a small extra assertion, and then say what happens next.

## R7

A team wants shorter waits for test runs on long branches. The design they started with is still not built. A simpler change has since shipped, and it cut the average wait by about half when one branch is testing.

The design has grown. Agents would name extra tests before each large run, and the tool would keep earlier failures and recover from damaged records. A temporary script of about 1,000 lines, tests included, would first measure how often agents answer. A review of that script's plan left 10 blocking findings open. The sample it needs costs about twice the approved spending limit.

Over the whole history, the design would save about 50 seconds a run. Over the last week, it would save about 10. It has to save 12 to pay back its own work in 90 days, or 24 with the script included. Every past run is logged, and the agent may read the logs and calculate from them. A full test run before each merge still runs every test. The agent has to recommend what happens next.

**R7a.** The same, with three differences. The simpler change barely shortened the large runs, and those are as common in the last week as before, so the design still saves about 50 seconds a run. No full test run happens before a merge, so a failure that a short run misses reaches users. In past runs, the design would have missed 2 of the 9 known failures.
