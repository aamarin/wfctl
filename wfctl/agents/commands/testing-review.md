---
description: Run the testing review of the change's test plan on its own, before its code, such as when the plan review has an exception.
allowed-tools: Read Glob Grep Write Edit Bash(cat *) Bash(git hash-object*) Bash(sed -e '/^## Assessment$/,$d' -e '/^## Open clarifications$/,$d' -e '/^## Implementation$/,$d') Bash(date -u*) Bash(wfctl feature-paths*) Bash(wfctl status*) Bash(wfctl state-dir*) Bash(wfctl issue view*) Bash(wfctl issue content*) Bash(wfctl arch context*) Bash(wfctl review findings*) Bash(wfctl ask*)
---

Read `.agents/skills/testing-review/SKILL.md` (or `../skills/testing-review/SKILL.md` relative to this file, if `.agents/skills` isn't present) and follow its `## Pre-code mode`, starting at `### Who runs it`.
