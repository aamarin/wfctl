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

**Acceptance criteria name the deliverable**, such as a scan file, a comparison
table, or a recommendation with the alternatives it rejected, and who reviews
it. Each criterion ends with how it's verified, which for research is usually a
person reading the findings.

**Decisions and constraints list what the research may not assume.** Mark the
premises the question rests on as verified or assumed, since a wrong premise
here sends the whole recommendation the wrong way.
