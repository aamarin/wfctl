# Quickstart: exercising the change

1. Install the branch's skills: `uv run wfctl install-skills`.
2. In a scratch feature folder, write a `plan.md` and a `plan-review.md` whose report has no open BLOCKER, one open MAJOR, and a family where `PR-005` carries `Repeats: PR-002` and both are `fixed`, plus a new open finding that repeats `PR-005`.
3. With auto-approve off, run `/plan-review`. The agent shows the MAJOR table, with a reassessment row for the family, and edits nothing until you answer.
4. Answer "defer" for one MAJOR. The handoff gains a `deferred` line, `plan.md` is unchanged, and `wfctl status` reads the pass done.
5. Turn auto-approve on with `wfctl auto-approve on` and repeat with a fresh report. The agent writes `## Reassessment` before it edits `plan.md`, and the pass reads stale.
6. Add an unanswered item to the plan's "Open for the maintainer" section and run `/plan-review` with auto-approve on. The review grades it a BLOCKER, the agent doesn't answer it, and `wfctl status` keeps the pass `in_progress` after a session restart.
7. Run `uv run pytest -q tests/test_plan_review_skill.py`.
