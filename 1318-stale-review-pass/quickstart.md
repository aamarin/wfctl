# Quickstart

```bash
uv run pytest -q tests/test_review_cli.py tests/test_review_workflow.py tests/test_ruleset.py
uv run wfctl check reviews --base main --rules-commit origin/main --default-branch main
```

The second command ends with `Judged by the review rules at main <sha>.`
