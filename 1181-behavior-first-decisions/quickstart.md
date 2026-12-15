# Quickstart: check that the rules work

## Automated

```bash
uv run pytest -q tests/test_asking_rules.py
git diff --exit-code origin/main -- wfctl/agents/skills/speckit-clarify wfctl/agents/skills/brainstorming
uv run wfctl verify --light
```

## Evaluation

Run the ten situations in plan.md § Evaluation, each once with the rules and once
without. The maintainer reads the rules first (contracts/asking-rules.md).
