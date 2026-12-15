# Quickstart

## Checks

```bash
uv run pytest -q tests/test_rounds.py tests/test_rounds_measure.py tests/test_rounds_status.py tests/test_rounds_skill.py
uv run pytest -q tests/test_findings.py tests/test_findings_measure.py tests/test_status_facts.py
uv run wfctl verify
```

## Walkthrough (criterion 6)

1. In a scratch repository outside this worktree, run this branch's `install-skills --agent claude`.
2. Create a feature branch with a `spec.md`, a `plan.md` with one planted gap, and a `test-plan.md`.
3. Start a fresh agent that follows the installed `/plan-review` command through one round, with no mention of recording.
4. Check that `findings/plan-review/001.json` and `findings/testing-review/001.json` exist and hold every finding in their reports.
5. Run `wfctl status` and check the `plan findings decided` line.
6. Have the agent follow the revise run on the planted gap, and check that the round holds the fix with the plan's new identity.
7. Have an agent follow the installed design passes' testing review step on a no-spec branch, and check that `findings/testing-review/001.json` exists.

## Stored reports (SC-005)

Run the shipped reader over every `plan-review.md` and `testing-review.md` in the spec store, and record how many it reads and why it refuses each of the others.
