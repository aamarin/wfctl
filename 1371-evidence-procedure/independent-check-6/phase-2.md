# Second part: earlier problems and requirements

Read this only after the first report is saved. Don't change the first report.

## Problems found in earlier versions

**In the version before last,** which kept evidence between runs:

| Problem | The case that showed it |
| --- | --- |
| M1. When private content is found, a source that was already taken off the list isn't checked for it | Run 1 keeps an excerpt from repository P that describes a client's module. P comes off the list. Run 2 finds the module in repository Q |
| M2. The developer says what a source holds only once, before the first read | The answer was right when given. Content added later reaches a model in the next run |
| M3. After a withdrawal, content stays until its storage time runs out, even if the owner asked for earlier deletion | The owner said "delete everything the day we withdraw", then withdraws |
| M4. Content that was permitted once, and later turns up in a second source, is either deleted or set aside | An owner withdraws permission for a repository. A fork with the same content is read afterward |
| M5. If a kept fact is deleted, such as "this commit is shared", a colleague's code can count | The commit names a coauthor, the developer names no part, and the fact that it's shared is deleted on request |
| M6. Losing a later record can move a choice into the period before AI | The code is from before the AI date, a review comment is from after it, and the comment is lost |
| M7. An answer about a constraint can outlive the source it rested on | The developer says a rule didn't apply because of something a source showed, and that source is lost |
| M8. The question about other sources can wait for the next run | Private content is found in one source. Another source describes it, and nobody asks until the next run |
| M9. A record that's gone from one source and still in another either counts or doesn't | A repository and its fork hold the same commit. The repository's copy is lost |

**In the version after that,** which had one run, but also had AI-assisted work and let the developer settle a disagreement:

| Problem | What went wrong |
| --- | --- |
| L1 | Evidence that a colleague wrote the code was ignored unless it took one of the listed forms |
| L2 | If the pull requests couldn't be copied, the run went on without them and without the warning they held |
| L3 | Nothing said whether "someone else wrote part of it" could be taken back |
| L4 | A commit the developer said an agent wrote could still be labeled as from before AI |
| L5 | Contributors to a private project weren't asked about the report and the skill that stay |
| L6 | Nothing said whether a choice with an unknown period counts |
| L7 | If an agent wrote only the commit message, nothing said whether the code still counts |
| L8 | If a part the developer named turned out to be an agent's, the result depended on the order of the answers |
| L9 | "From before the date" didn't say which date of a commit it meant |
| L10 | After a failed final deletion was fixed, the report was either kept or deleted |
| L11 | The skill could go to any model because it held no source text, even with private project information in it |

**In the last version,** which read projects that other people wrote in, and asked the developer when they started using AI on each one:

| Problem | What went wrong |
| --- | --- |
| H1 | When the run found proof that the AI start date was wrong, only the change with the proof was left out. Later work still counted |
| H2 | Nothing clearly said what happens when the developer isn't sure whether something is private |
| H3 | Nothing said whether someone who only reviewed or commented is a contributor |
| H4 | Nothing said what happens when counted work turns out, after the run, to be someone else's |

## What the maintainer requires

1. The first evaluation covers only the developer's own projects, in one run, with at most one restart. Client and employer sources, transcripts, evidence from an earlier run, a project where anyone else wrote anything, including a review or a comment, and a project that couldn't be copied in full are refused. A repository and its pull requests are one source.
2. Private content that nobody permitted is deleted when it's found, with everything else from the run. The same happens when the developer isn't sure whether content is private, and at once when a permission is withdrawn. The developer has nothing to run or remember while a run is going.
3. Temporary evidence is deleted automatically when a run finishes or is stopped. Cleanup may wait for the next start only after a crash, a forced kill, or a power loss, and it then comes before anything else. If a deletion fails, everything stops, the developer is told, and the run is discarded. There's no scheduled cleanup.
4. The report and the skill are kept on purpose. They can't be used until the deletion succeeds.
5. Work counts only if the developer says they wrote it. Nothing works out authorship from history or style.
6. Work with conflicting evidence about who wrote it is left out, and nobody settles the conflict in this evaluation.
7. Only work from before January 1, 2023 counts. Any sign of an agent or a bot leaves out the whole change, and a sign of a coding agent before that date leaves out the whole project. There's no fallback to AI-assisted work.
8. Within a run, losing something never makes a choice start counting, and two events give the same result in either order. Limits 24 and 28 are known exceptions.
9. A coding claim needs code the developer says they wrote, and that code shows the choice.
10. Using the finished skill with another model needs no new permission, provided that it contains only confirmed preferences, and descriptions of how the developer thinks, that they approved for that use. Permission to share the underlying evidence or private project information doesn't transfer between models.
11. If a choice that counted turns out after the run not to count, the report and the skill are deleted.
12. Losing valid evidence is acceptable, and so is ending with too little. Attribution and privacy requirements aren't weakened to get more.
13. The reusable skill's long-term goal is broader, including AI-assisted and professional work, and the text has to keep the two apart.
14. A description of how the developer thinks can be in the skill only as their own approved statement, with its date and the confirmed preferences it explains. Nothing may say that the history proved it.

Two points are open, and nobody has accepted either: the privacy risk in "What protects private content before a model reads it", and whether an agent's session records can be kept in the run's folder and deleted with it. Treat them as open. Don't call them resolved, and don't report the fact that they're open as a new problem.
