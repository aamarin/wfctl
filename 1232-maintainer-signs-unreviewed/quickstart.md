# Quickstart: check the change by hand

1. Run `uv run wfctl install-skills` in the worktree so the edited skills are installed.
2. In a scratch repository with `"review": {"rounds": 1}` in the trunk's `wfctl.json` and auto-approve on, run each review group once, then commit a fix.
3. Run `wfctl status --json`. The review step is `in_progress` and `attention` names `review` with kind `approval`.
4. Run `wfctl review start code`. It refuses with the cap message listing the unreviewed commit and the three choices, and names no `agent-sign-off`.
5. Run `wfctl review agent-sign-off --head HEAD`. It fails with the unknown-command error.
6. Have the maintainer run `wfctl review sign-off --head <sha>` in their own terminal. `wfctl status` then shows review done, and the guard lets `gh pr create` through.
