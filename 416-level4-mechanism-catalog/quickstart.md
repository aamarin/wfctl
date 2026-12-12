# Quickstart: checking the change

From the worktree root:

1. Run the checks:

   ```bash
   uv run pytest -q tests/test_skill_cross_references.py tests/test_install_skills.py
   uv run ruff check wfctl/ tests/
   uv run mypy
   ```

2. Install and read the skill as an agent would:

   ```bash
   uv run wfctl install-skills --prune --yes --agent claude
   ls .claude/skills/pattern-selection .agents/skills/pattern-selection/references
   ```

   Open `.claude/skills/pattern-selection/SKILL.md`, follow the route table for
   a Python file to `references/python.md`, and check each path and command it
   names exists.

3. Check the bob layer's ignore entries:

   ```bash
   git check-ignore -v .bob/skills/pattern-selection .bob/commands/pattern-selection.md
   ```

4. Check the upgrade path in a scratch git repository under the scratchpad:
   install from `main` (which ships the old skill), then run this branch's
   `install-skills --prune --yes --agent claude` there, and confirm no
   `python-pattern-selection` path remains under `.agents/` or `.claude/`.

5. Before the PR, run `wfctl verify` once in full.
