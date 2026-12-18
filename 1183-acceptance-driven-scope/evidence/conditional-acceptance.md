# Retrospective: a limitation accepted on a condition that failed

Checked 2026-12-17, from the maintainer's message about #1175 and PR #1263. The message, the #1175 handoff, and the PR body are the sources. The #1175 session's own transcript wasn't read.

## What happened

1. The maintainer accepted intentional local filesystem redirection as a limitation, "where it cannot cause unauthorized publication or unrelated data loss".
2. The agent then showed that a link a user makes by hand could send a report backup to the folder wfctl syncs, and so publish it.
3. The agent still recommended accepting the limitation, because the case was unlikely and a fix wouldn't cover every external writer.
4. The maintainer refused. They authorized a fix to the one write wfctl controls, and asked for the external writers to be documented as a separate responsibility.

The agent asked before acting, as the skill requires. The recommendation was wrong, not the authority.

## What the findings skill says today

Read at 50826941, with the wording agreed after C26 (changes 1 to 4) counted as if it were in.

| Principle | Covered? | Where, or what's missing |
| --- | --- | --- |
| 1. A conditional acceptance holds only while its conditions do | No | Step 3 says who can accept a risk. Nothing says what happens when the condition fails |
| 2. New evidence against an assumption reopens the decision | No | Nothing covers a decision already made |
| 3. Low probability doesn't make a broken requirement nonmaterial | Partly | Step 2 calls a broken requirement material and doesn't mention likelihood. `delivery-convergence.md` asks whether a failure is "realistic", which an agent can read the other way |
| 4. A partial fix is justified when it protects what the code owns | No | Step 6 says how to record the cases a fix leaves open. It doesn't say the fix is still worth making |
| 5. Avoiding scope creep doesn't excuse an in-scope defect | Mostly | The table in step 2 sends a material finding in the agreed outcome to a fix on the branch |
| 6. Separate what the application owns from external behavior and user settings | No | The skill asks which component should own a rule, and never whether the application owns the behavior |

One more cause is possible and isn't confirmed. The agents' shared memory for this repository had a note, changed about two hours before the recommendation, that said to recommend leaving a finding that's reachable only through files planted by hand. It came from #1190, where the finding broke no stated requirement. It had no exception for one that does.

## The two #1175 cases together

| Case | The mistake | What the agent should recommend |
| --- | --- | --- |
| After round 4 (C69) | Hardening each push address separately | Support one push address, and keep every confidentiality rule |
| Redirected report backup | Accepting a publication wfctl's own write caused | Fix that write only, and document the external writers as a limitation |

A rule that fixes only the second case could bring back the first. The same question separates them: whether the code this application controls breaks an explicit requirement.
