# `spec` does not apply

No behavior change in wfctl's code: the worktree-handoff skill writes the handoff to the same state dir in the same order, now as separate commands the worktree guard already lets through, so a branch held in a variable no longer trips it (#937). No significant design decision: the guard, its tests and the prompt-approves-person-commands threat model are back to main and unchanged. No ownership change: wfctl state-dir still owns resolving the path, and the skill only stops putting it inside a substitution.
