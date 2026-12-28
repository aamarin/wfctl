# Second part: earlier problems and requirements

Read this only after the first report is saved. Don't change the first report. Say so in the second one if anything here changes your mind.

## The nine problems found in the previous version

An earlier checker found these in a broader procedure, which kept evidence between runs and tried to work out what was left after a loss.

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

## What the maintainer requires

1. The first evaluation covers only the developer's own projects, in one run. Client and employer sources, transcripts, evidence from an earlier run, and a private project whose contributors haven't all agreed are refused.
2. Private content that nobody permitted is deleted when it's found, with everything else from the run. The same happens at once when a permission is withdrawn. The developer has nothing to run or remember while a run is going.
3. Temporary evidence is deleted automatically when a run finishes or is stopped. Cleanup may wait for the next start only after a crash, a forced kill, or a power loss, and it then comes before anything else. If it fails, everything stops and the developer is told. There's no scheduled cleanup.
4. The report and the skill are kept on purpose. They can't be used until the deletion succeeds.
5. Code with another human author counts only for the part the developer names. Nothing works out authorship from history or style.
6. Missing or contradictory evidence is Unknown. Within a run, losing something never makes a choice start counting, and two events give the same result in either order. Between runs, limit 24 is a known exception.
7. A coding claim needs code the developer says they wrote, and that code shows the choice.
8. Using the finished skill with another model needs no new permission, provided that it contains only approved guidance that's authorized for that use. Permission to share the underlying evidence or private project information doesn't transfer between models. The maintainer decided this after the text was written.
9. Losing valid evidence is acceptable. Leaving out more than necessary isn't a violation by itself.
10. The reusable skill's long-term goal is broader, and the text has to keep the two apart.

Two points are open, and nobody has accepted either: the privacy risk in "What protects private content before a model reads it", and whether an agent's session records can be kept in the run's folder and deleted with it. Treat them as open. Don't call them resolved, and don't report the fact that they're open as a new problem.
