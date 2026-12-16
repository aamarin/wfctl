# Quickstart: check the accept by hand

## The tests

```bash
uv run pytest -q tests/test_arch_accept_many.py tests/test_arch_accept.py tests/test_arch_accept_dry_run.py tests/test_arch_accept_drawing.py tests/test_arch_drawing_fingerprint.py tests/test_arch_agent_accept.py tests/test_prompted.py
uv run ruff check wfctl/ tests/
uv run mypy
```

## The installed skill

```bash
uv run wfctl install-skills --agent claude
uv run wfctl doctor
```

`doctor` reports no drift. The installed `testing-strategy` skill prints `wfctl arch accept <slug> --yes` in its closing lines.

## The approval prompt

This needs the user, since an agent can't answer the prompt, and the guard refuses the command in auto mode.

1. Reinstall the tool from this branch, since the guard refuses `uv run wfctl` for this command.
2. In a Claude Code session in default mode, ask the agent to run `wfctl arch accept no-such-record-a no-such-record-b --yes`. Both names are made up, so approving it can't change a record.
3. Claude Code asks before it runs, and the prompt shows both names.
4. Approve it. wfctl reports both names as unknown and says nothing was accepted.

Afterwards, reinstall the released tool or leave the branch's build in place until the next release.
