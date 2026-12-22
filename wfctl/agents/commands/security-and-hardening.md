---
disable-model-invocation: true
description: Harden code against vulnerabilities while building it, and get a person's approval before the changes the skill lists under "Ask First".
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Read `.agents/skills/security-and-hardening/SKILL.md` (or `../skills/security-and-hardening/SKILL.md` relative to this file, if `.agents/skills` isn't present) for the complete workflow.

The skill is upstream-derived, so its link to the shared rules is here. Its "Ask First (Requires Human Approval)" list names changes a person approves before you make them. Before you ask for that approval, read `.agents/skills/start-session/references/asking-the-user.md` (or `../skills/start-session/references/asking-the-user.md` relative to this file, if `.agents/skills` isn't present) and follow it for each question.
