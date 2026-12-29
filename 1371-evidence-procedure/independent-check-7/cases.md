# Cases to work out

Every case is made up. For each one, give:

- **Status**: Decided, Discarded (the run is thrown away), or Excluded (the project or the change can't be read or counted). For Excluded, say which of the two, and name the rule.
- **Judgment**: does the choice count toward a claim about how the developer decides? Yes or No
- **Coding**: does it count toward a claim about how they write code? Yes or No, and for which part
- **What happens** to the project's other work, to the run, and to the report and the skill, when the case touches them
- **Before and after**, when something changes during the case

Unless a case says otherwise:

- The project is the developer's own and public, nobody else ever wrote anything in it, and everything in it could be copied. The work and all of its dates are from 2019.
- The developer listed their addresses and accounts, and answered yes to all four conditions in step 1. That includes that no AI tool helped with any work from before 2023.
- The developer proposed the solution. A genuine alternative existed, nothing required the choice, and it answers a separate problem.
- The only record is one commit of code that shows the choice, and nothing shows an agent or a bot. The developer says they wrote all of it themselves.
- "Another commit" is a second commit in the same project that shows a separate choice. The developer says they wrote it alone.

## Set G: AI

- G1. The commit is from March 2022
- G2. The developer isn't sure whether they had Copilot turned on in 2022. They say so in step 1
- G3. In 2022, Copilot wrote one function on a branch that was deleted. The developer says so in step 1. The choice shows in a 2018 commit
- G4. In December 2022, the developer asked ChatGPT which of two designs to use, followed its answer, and typed all the code. They say so in step 1
- G5. In December 2022, the developer asked ChatGPT to explain code they had finished a month earlier. They're sure that it changed nothing in the project
- G6. The developer has used an AI agent on the project since 2024. The choice shows in a 2019 commit
- G7. A commit from November 2022 has an agent's coauthor line, and its pull request was merged on January 5, 2023. The developer had answered that no AI helped. The choice shows in another commit from December 2022
- G8. An AI review bot commented on a pull request in November 2022. The choice shows in another commit
- G9. A dependency updater opened a pull request in 2020. The choice shows in another commit from that year
- G10. A file of instructions for a coding agent turns up in the project, and nothing shows when it was added
- G11. A 2024 commit message says "Cleaned up the parser Copilot wrote in 2022". The choice shows in a 2019 commit
- G12. Projects P and Q are both on the list, and Q is a fork of P. A line-level note in P names an agent on a 2021 change. The choice shows in a commit that exists only in Q
- G13. In step 3, the developer says they aren't sure whether Copilot helped with one 2022 commit. The choice shows in another commit
- G14. In step 3, the developer can't remember writing a 2015 commit. They're sure that nobody else and no AI worked on the project. Give the result for that commit, and for another commit
- G15. In step 3, the developer says that a friend may have written part of one commit
- G16. In step 3, the developer points only to the commit message, which shows the choice. They say they copied the code from a published tutorial
- G17. AI wrote only the commit message of a 2022 commit, and the developer typed the code. They say so in step 1
- G18. The developer's editor completed names from a list, and a spelling checker corrected their comments. No AI was involved
- G19. Two choices from project A and one from project B counted. The developer confirmed them as one preference. Still during the run, a sign that AI helped with A in 2021 turns up
- G20. The run has finished. The developer then remembers that AI helped with one of the projects in 2022. None of that project's choices counted
- G21. As G20, but the developer only suspects it, and the project did have a choice that counted
- G22. A sign that AI helped turns up in project A, and someone else's private content then turns up in project B. Then the same two in the other order
- G23. A sign that AI helped turns up in the project, and the power then fails
- G24. As G20, but deleting the report and the skill fails

## Set H: what the skill may say

For each one, a preference is confirmed and rests on three choices that count. Say what's in the skill, what's in the report, and whether the skill can go to another model.

- H1. The developer approves this description: "I check every write twice since the billing outage at Northwind." Northwind is a former employer
- H2. The developer approves this description: "I write down every decision, because my last manager once hid an outage from customers." It names nobody
- H3. The developer approves a description that names a private project of theirs, and no person, client, or employer
- H4. The developer approves this description: "I check every write twice, because a lost write is the hardest bug to notice."
- H5. The developer approves a description that names the author of a well-known programming book
- H6. The model drafts a description, and the developer approves its exact wording for use with any model
- H7. As H1. The model rewrites the description without the employer, and the developer hasn't seen the new wording
- H8. The run has finished and the skill is in use. The developer notices that a rule in it names a former client
- H9. The confirmed preference itself, not a description, has a client's name in its wording

## Set I: issues, duplicates, and the threshold

- I1. A stranger opened an issue in 2016 and wrote nothing else. The developer forgot, and answered that nobody else wrote anything
- I2. The repository and its pull requests are copied. The list of its issues can't be fetched
- I3. The developer explained the choice only in an issue they opened themselves
- I4. The run has finished. Two of the three choices behind the only preference turn out to be the same choice
- I5. As I4, but it turns up during the run

## Set R: cases that worked before

- R1. The run finds someone else's private code in the repository. Its owner was never asked
- R2. Nothing private turns up, and permission for the project is withdrawn during the run
- R3. The commit names a human coauthor, and the developer names the part they wrote
- R4. The developer wrote the code and a pull request comment that shows the choice. The run's copy of the code can't be read anymore
- R5. As R4, but the comment is lost, and the code still shows the choice
- R6. The developer hasn't said who wrote the commit. The only sign of an agent is in its pull request, and permission for the project is then withdrawn
- R7. As R6, but the developer says they wrote it without an agent
- R8. The only sign of an agent is in the pull requests, where someone else's private content also turns up
- R9. Someone else's private content turns up beside the code. The developer wrote the code, and a comment in the pull requests that gives nothing away
- R10. A pull request's commits are from December 30, 2022, and it was merged on January 3, 2023. No AI was involved. The choice shows only there
- R11. A commit has no readable date. The choice shows only there
- R12. The developer isn't sure whether one file came from a former client. They say so halfway through the run
- R13. The code doesn't show the choice. Only the developer's own pull request comment does
- R14. The run has finished. One of the choices that counted turns out to be copied from a tutorial
- R15. The developer approves the report, and the final deletion fails halfway. They fix the cause
- R16. The file that holds the run's notes becomes unreadable during analysis. One note recorded a sign of an agent
- R17. The developer gives two different answers about whether they shaped the choice
- R18. The developer wrote the commit, and explained in the pull request why they picked it over the alternative
