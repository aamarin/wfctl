# Result of the second independent check, 2026-12-28

The corrected procedure isn't ready for approval. The checker's judgment and coding results match `expected.md` on all 51 cases, going by the reading it picked. Its ten new cases found five material problems and ten minor ones. The maintainer's instruction is to stop here, so no rule has changed since `bb150d7d`.

## How it ran

- A fresh AI agent read two files: `procedure.md` (the text at `bb150d7d`) and `cases.md` (51 cases with no expected results). It says that it saw no expected result. Its start-up context did show commit titles and notes saying that an earlier check found four gaps in these two rules.
- It isn't a human review.
- One case differs in detail. For D8, it picked Candidate where `expected.md` leaves the level open because of known limit 14.

## The five material problems

The agent that wrote the correction checked each one against the text. All five are real.

| Problem | Example | Where it came from |
| --- | --- | --- |
| 1. After a crash with no later run, private content stays until the developer deletes it. Items stored outside the private folder have no cleanup rule | E1 | The first correction |
| 2. One sentence holds back anything that describes the private part, and another says items from other changes aren't affected. A commit made in a session with pasted private code is missed too | E2, E10 | The second correction |
| 3. New content read after a permission ended is deleted under one sentence and set aside under another | E3 | The second correction |
| 4. After a client withdraws permission, nothing says whether the developer's own message describing the client's code can still be used | E4 | The second correction |
| 5. A commit that names only a colleague isn't "coauthored", so a settled answer about half of it could credit all of it | E6 | The second correction |

The minor problems are 6 to 15 in `report.md`.

## Why another wording fix isn't recommended

Both rules sort content by how it arrived: found or listed, never permitted or withdrawn, this change or another, coauthored or not. Each correction adds a category, and the new problems are at the borders between categories. The recommendation is to replace the categories with one question for each rule:

1. **Private content.** Nothing is stored or used as evidence until the developer has cleared that item, wherever it came from. Whether content is deleted or set aside depends only on whether it was permitted when it was read.
2. **Shared authorship.** A commit can count in full only if the developer is its only human author. If it names the developer and someone else, or they say someone else wrote part of it, only what they name counts. A commit that doesn't name the developer counts for nothing.

A crash needs its own decision, because a program that has stopped can't delete anything.
