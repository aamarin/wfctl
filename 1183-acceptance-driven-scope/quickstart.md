# Quickstart: Acceptance-driven scope

Run these in a throwaway repository with an issue you can edit, after `uv run wfctl install-skills --agent claude`.

1. Run `/test-planning`. `agreed-scope.md` appears, and the plan's `Inputs` list it.
2. Fix a typo in the issue, then run `wfctl scope check`. It prints the two lines and exits 1.
3. Let the agent go on. It records the edit as editorial, asks nothing, and starts no review.
4. Add an acceptance criterion and let the agent go on. It asks before doing anything else, with auto-approve on too.
5. Answer that the change belongs here. The agent records `amended` with your name and where you said it, and lists what the change affects.
6. Add two criteria in one edit and say you want only the first. The agent asks you to take the second out of the issue, and records `amended` only after that.
7. Edit the issue once more and start a new session. `Notices` names the change.
8. Run `wfctl pre-open`. The change is listed under `to fix` until it has an outcome.
