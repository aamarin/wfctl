# A research issue

A research issue asks a question and expects findings and a recommendation,
not code. Read this file only when the issue is research, a spike, or an
evaluation.

**Scope opens with this line, as written:**

```
This issue asks for research and a recommendation. It doesn't approve code changes or new issues until the findings are reviewed.
```

Without it, an agent picking the issue up reads the question as a request to
build the answer, and files follow-up issues for options nobody chose.

**Goal states the question and the decision it feeds.** "Decide whether wfctl
reads Jira templates from the tracker", not "look into Jira".

**The issue names five things before the research starts**, since the agent
that picks it up has none of your context:

1. **Existing evidence.** Link the issues, scan files, records, and past
   evaluations that already answer part of the question, so the work starts
   from them rather than redoing them. Put them in Context.
2. **The baseline.** Say what happens today that the findings are measured
   against, such as the current search hit rate or the defects found in the
   last ten issues. If no baseline exists, say so, and say whether building
   one is part of the work.
3. **Evaluation criteria.** List the questions or measures the findings answer,
   in Acceptance criteria. They become the coverage rows of the scan file, so
   they're named before the research runs rather than after.
4. **The effort limit.** Say how much work the research may take, such as one
   session or three replays, and what to do when the limit is reached, which
   is usually to report what's known and mark the rest deferred. Put it in
   Decisions and constraints.
5. **The deliverable.** An evaluation scan, written and committed as
   [`writing-a-scan-file`](../../writing-a-scan-file/SKILL.md) describes, with
   a verdict, a coverage row per criterion, and a recommendation with the
   alternatives it rejected. Name who reviews it, usually the maintainer. If
   `wfctl arch-root` warns that the root is outside the working tree, that
   skill writes nothing, since no commit can carry the file. The deliverable
   is then the same scan posted as a comment on this issue.

**Decisions and constraints list what the research may not assume.** Mark the
premises the question rests on as verified or assumed, since a wrong premise
here sends the whole recommendation the wrong way.
