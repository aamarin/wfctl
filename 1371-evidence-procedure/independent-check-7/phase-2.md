# Part 2: requirements, and the test for a blocking finding

Read this only after the first report is saved. Don't change the first report.

## What the last check found

The last check of an earlier version found these. Say for each one whether this text resolves it, and quote the rule.

| Problem | What went wrong |
| --- | --- |
| K1 | When the developer wrote only part of a change, or couldn't remember, nobody asked whether an agent or another person wrote the rest |
| K2 | AI that gave only a solution or a reason wasn't clearly an agent |
| K3 | An agent's sign left out a project, and nothing said that its forks and copies go too |
| K4 | An agent's commit from 2022 that was merged in 2023 could leave out only its own change |
| K5 | The skill could hold a private fact about a person, a client, or an employer |
| K6 | An issue that someone else opened didn't clearly leave out the project |
| K7 | If two choices that counted turned out to be one after the run, the report and the skill might stay |

## What the maintainer requires

1. The first evaluation covers only the developer's own projects, in one run, with at most one restart. The limit counts runs that sent something to a model. Client and employer sources, transcripts, evidence from an earlier run, a project where anyone else wrote anything, including an issue, a review, or a comment, a project that AI helped with before January 1, 2023 or may have, and a project that couldn't be copied in full are refused. A repository and its pull requests are one source.
2. Private content that nobody permitted is deleted when it's found, with everything else from the run. The same happens when the developer isn't sure whether content is private, and at once when a permission is withdrawn. The developer has nothing to run or remember while a run is going.
3. Temporary evidence is deleted automatically when a run finishes or is stopped. Cleanup may wait for the next start only after a crash, a forced kill, or a power loss, and it then comes before anything else. If a deletion fails, everything stops, the developer is told, and the run is discarded. There's no scheduled cleanup.
4. The report and the skill are kept on purpose. They can't be used until the deletion succeeds.
5. Work counts only if the developer says they wrote it. Nothing works out authorship from history or style.
6. Work with conflicting evidence about who wrote it is left out, and nobody settles the conflict in this evaluation.
7. Only work from before January 1, 2023 counts. Any sign that AI helped before that date, or may have, leaves out the whole project. AI assistance includes generating code, suggesting solutions, and providing reasoning that influenced an engineering decision. If the developer answers yes or is uncertain, the project is excluded. A sign of a bot leaves out the whole change. There's no fallback to AI-assisted work.
8. Within a run, losing something never makes a choice start counting, and two events give the same result in either order. Limits 24 and 28 are known exceptions.
9. A coding claim needs code the developer says they wrote, and that code shows the choice.
10. Using the finished skill with another model needs no new permission, provided that it contains only confirmed preferences, and descriptions of how the developer thinks, that they approved for that use. It must exclude names and private information concerning other people, clients, and employers. Permission to share the underlying evidence or private project information doesn't transfer between models.
11. If a choice that counted turns out after the run not to count, the report and the skill are deleted.
12. Losing valid evidence is acceptable, and so is ending with too little. Attribution and privacy requirements aren't weakened to get more.
13. The reusable skill's long-term goal is broader, including AI-assisted and professional work, and the text has to keep the two apart.
14. A description of how the developer thinks can be in the skill only as their own approved statement, with its date and the confirmed preferences it explains. Nothing may say that the history proved it.

Two points are open, and nobody has accepted either: the privacy risk in "What protects private content before a model reads it", and whether an agent's session records can be kept in the run's folder and deleted with it. Treat them as open. Don't call them resolved, and don't report the fact that they're open as a new problem.

## The test for a blocking finding

A finding blocks only if it's a VIOLATION or a HARMFUL AMBIGUITY. For each one you propose, establish all five:

1. **Which accepted requirement is affected,** by its number above.
2. **A concrete scenario inside the supported scope.** The scope is one developer's own projects that they answered step 1 for in good faith, in one run with at most one restart.
3. **How the procedure permits the harmful outcome.** Quote the words, and give each reading.
4. **Whether an existing safeguard prevents that outcome.** Look for one before you say no.
5. **Whether resolving it requires additional scope.**

A hypothetical scenario outside the supported scope doesn't establish a defect. Low likelihood alone doesn't excuse a demonstrated violation of a privacy or attribution requirement. If one of the five can't be established, the finding doesn't block.

Record every nonblocking limitation in a separate list: safe ambiguities, optional improvements, evidence left out on purpose, and findings that failed the test, with the point they failed on.
