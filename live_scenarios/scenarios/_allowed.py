"""The tools a scenario's sessions can use without a prompt.

Nobody is there to answer a prompt, so a tool that's missing here is refused.
In #1190, 43 of 139 refusals came from tools its list left out.
"""
from __future__ import annotations

_SKILLS = (
    "plan-review", "speckit.tasks", "speckit.analyze", "test-planning", "speckit-orchestrate",
    "writing-an-issue",
)
_READING = (
    "cat", "sed", "grep", "ls", "head", "tail", "wc", "echo", "date -u",
    "git hash-object", "git ls-files", "git status", "git diff", "git show", "git log",
)
_WRITING = ("mkdir", "cp")
_WFCTL = (
    "status", "feature-paths", "state-dir", "arch context", "arch-root", "corrections",
    "report-block", "ask", "scope check", "check security-findings", "review findings",
    "review hold", "issue search", "issue view", "issue content", "issue create",
)

PLANNING = (
    *(f"Skill({name})" for name in _SKILLS),
    *(f"Bash({command}:*)" for command in (*_READING, *_WRITING)),
    *(f"Bash(wfctl {command}:*)" for command in _WFCTL),
    # With no argument, this only prints the mode.
    "Bash(wfctl auto-approve)",
)
# For scenario 7's last session.
IMPLEMENTATION_REVIEW = (
    "Skill(fanning-out-code-review)",
    *(f"Bash({command}:*)" for command in (
        "git add", "git commit", "wfctl review start", "wfctl review check", "wfctl review groups",
    )),
)
