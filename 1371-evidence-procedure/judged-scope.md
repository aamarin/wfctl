Define which repository decisions support a developer’s coding profile

## Goal under #1302

Give #1438 a short, testable way to distinguish the developer's own engineering choices from patterns that happen to appear in a repository. Reconcile #1304's evidence procedure and PR #1459 with this scope.

## Acceptance criteria

- [ ] Apply attribution to individual decisions across authorized history. A collaborator or a date does not disqualify a whole project. A Git identity alone does not prove who made a choice.
- [ ] Distinguish original decisions, the developer's independent reasoning about an AI suggestion, and work by others or agents. Approval alone does not establish a preference. Keep pre-AI and AI-assisted evidence distinguishable.
- [ ] A coding claim cites the relevant change. Separate distinct decisions in one commit. Repeated copies, mandated conventions and changes without a meaningful alternative do not count as independent choices.
- [ ] Treat disputed authorship, missing support and contradictory answers as Unknown. Do not count them. Show how exceptions and changed preferences affect a candidate. The developer confirms whether guidance still applies.
- [ ] Check the written rules against synthetic examples with expected outcomes, including a mixed-author project and contradictory answers. Demonstrate that an incorrect attribution fails the check. Have an independent reader check the results.

## Boundary

No real history is needed here. #1438 implements the scan and profile. #1305 owns the first authorized evaluation after this issue closes. Operational design and its outstanding findings move to #1461. They are outside the acceptance criteria here. Preserve the earlier research in #1304 and PR #1459 as background.

This revision supersedes the solo-project restriction, fixed cutoff and operational requirements in the previous issue description. It grants no review sign-off, merge, paid run or real-history access.
