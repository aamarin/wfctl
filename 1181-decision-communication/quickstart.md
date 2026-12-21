# Quickstart: Decision communication

1. Run `uv run pytest -q tests/test_asking_rules.py`. It passes on a finished branch.
2. To see the inventory catch a new skill, add an empty folder under `wfctl/agents/skills/` and run the test again. It fails and names the folder.
3. To see the ratchet, add `exception = "#9999"` to an entry `main` doesn't have an exception for. The test fails and says the exception has to be on `main` first.
4. Run `uv run wfctl install-skills --agent claude`, then open `.agents/skills/start-session/references/asking-the-user.md` and check the required items come before the defaults.
