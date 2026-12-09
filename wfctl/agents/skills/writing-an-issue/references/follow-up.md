# A follow-up

A follow-up records what a review, an analysis, or a session left open, so
someone can act on it later. Read this file only when the issue is a
follow-up.

Most review and analyze follow-ups in the #1057 baseline never said when they
were done, and many went stale. Each follow-up has these three things:

1. **One verifiable outcome.** Findings that share a root cause go in one
   issue, since one fix resolves them all. Findings with separate fixes, each
   checked on its own, go in separate issues. A follow-up holding unrelated
   findings closes when the easiest one is fixed, and the rest are lost.
2. **When it's done.** The first acceptance criterion says what is true once
   the outcome is reached, and how that's verified. "Resolved" or "addressed"
   isn't a done condition.
3. **Who decides each open choice.** If the fix needs a choice the finding
   didn't make, name the choice and who makes it, such as the maintainer or
   the user, in Decisions and constraints.

**Context names where each finding came from**, such as the PR, the review
round, or the scan file, and quotes it as it was reported. When one issue
holds several findings, Context names the root cause they share.

**Keep it small.** A follow-up is usually one session of work. If the fix needs
design, say so and make it a research issue instead.
