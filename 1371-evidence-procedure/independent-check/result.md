# Result of the independent check, 2026-12-28

The corrected procedure isn't ready for approval. The checker's judgment and coding results match the expected ones on all 42 cases, but the checker's own cases found four gaps in the wording that can give a wrong result. #1371 allows one correction and one check, so no rule has been changed since.

## How it ran

- A subagent that hadn't seen the corrections read two files: `procedure.md` (the procedure's text at `08e9f664`) and `cases.md` (42 cases with no expected results). It reports that it opened nothing else and saw no expected result.
- It's an AI agent, like the one that wrote the corrections, so it isn't a human review.
- It added nine cases of its own, O1 to O9. Its full report is `report.md`.

## Differences from the expected results

- **Judgment and coding:** none in the 42 cases, going by the reading the checker picked each time.
- **A15 (issue #1371's example 10):** the checker picked the expected No, and found a second reading that gives Yes. It also put the message in the shared authorship group, where the script has it in conflict. That doesn't change the result.
- **C12:** the checker picked No and found a second reading. The cause is known limit 16.

## The four confirmed gaps

The agent that wrote the corrections checked each one against the text and ran O4, O9, and A15 through the script.

| Gap | Example | What can go wrong | What the script does |
| --- | --- | --- | --- |
| 1. The held-back rule covers only words | O9: a comment inside the developer's own code explains how a client's private module works | The description of the client's code is kept and can go to a model | Holds the code back if it's labeled as beside a private part. The text never asks for that label on code |
| 2. The held-back rule doesn't mention excerpts from an earlier run | O3: a message was stored in one run, and the private module it describes turns up in the next | The description is kept because it was read first | Doesn't model a second run |
| 3. A coding claim on shared code doesn't have to rest on the developer's part | O4: only the colleague's part shows the choice, and the developer wrote the message | By step 7's table, the colleague's habit is credited to the developer | Gives No |
| 4. A coauthor line belongs to a commit, and nothing says which of its records it covers | A15 and O5: the line could cover the code, the message, or both | Judgment is Yes or No depending on the reader | Takes the answer as a label |

The first, second, and fourth come from wording the correction added. The third is an incomplete correction of problem 2.

## The checker's other findings

- **Material 2 and 3** (who "the author" is when a record has two people, and a sign about someone else's lines): the wording is unclear. The reading the checker picked gives No, and no reading it lists credits someone else's work to the developer. They're in the same rule as gaps 3 and 4.
- **Material 7 and 8** (the side of an unlisted part, and results from an earlier approved run): these are known limits 14 and 16, which this issue decided to keep.
- **Minor 9 to 18:** none changes a count. They're listed in `report.md`.

## What a second correction would change

1. The held-back rule covers everything from the same change, including code, code comments, and excerpts stored by an earlier run.
2. A coauthor line covers every record of its commit until the developer says otherwise.
3. A coding claim on shared code needs the developer's part to be what shows the choice, and step 7's table says so.
4. Steps 1 and 3 say what "the author" and a sign of an agent mean when a record has two people.

Each one gets a test first. Then a new checker works through every case again, with O1 to O9 added.
