# Quickstart: Review rounds per delivery

Run each check from the worktree.

1. Run the tests for this change:

   ```bash
   uv run pytest -q tests/test_review_deliveries.py tests/test_review_authorize_cli.py \
     tests/test_review_notes.py tests/test_review_gate.py tests/test_prompted_rules.py
   ```

2. Follow #1079 in a scratch repository with its own `XDG_STATE_HOME`, so no real count
   changes. Use 8 rounds, open delivery 2, and start a review. It prints `delivery 2 ·
   round 1 of 4`.
3. In the same repository, use 4 rounds and add 2. The next start prints `round 5 of 6`.
4. Run `uv run wfctl install-skills`, and follow the changed steps in
   `fanning-out-code-review` and `opening-a-change`.
5. Run `uv run wfctl doctor` and `uv run wfctl verify`.

## After the shared tool is reinstalled

The maintainer runs `wfctl review authorize rounds 1 --delivery 1 --reason "Try the
prompt"` in Claude Code's default mode on a scratch issue, and declines the prompt.
Claude Code has to ask, and nothing is written. This can't run before then, since the
prompt covers the installed `wfctl`, and PFMS is using it.
