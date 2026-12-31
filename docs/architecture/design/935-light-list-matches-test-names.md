---
status: proposed
governs: consumer-repo
---

# wfctl's own light list picks tests by file name

## Context

wfctl doesn't choose which tests a light run covers. Each repository declares
its own `verify_light` list in `wfctl.json`, and wfctl runs it
(`light-verify-between-review-rounds.md`). This record decides what this
repository's own light list runs.

Most review fixes in this repository change skill text rather than Python. A
skill is a `SKILL.md` file under `wfctl/agents/skills/<skill>/`, and its tests
read that file, such as `tests/test_testing_strategy_skill.py` for the
`testing-strategy` skill. The full suite runs 5838 tests in about 17 minutes, so
running it after every review fix is the cost #935 removes.

The light list only has to catch most failures early. The full run before the
PR still catches the rest, so a test the light list skips delays a failure
rather than hiding it.

## Verified

- `wfctl.json` declares five `verify` commands: `pytest -q`, `ruff check
  wfctl/ tests/`, `mypy`, `check_release_note.py`, and `check_imports.py`.
- `tests/` holds 164 `test_*.py` files, and most of them are named for the
  module or skill they test, such as `tests/test_testing_strategy_skill.py` and
  `tests/test_cli_status.py`.
- The #893 branch was replayed one commit at a time, comparing pytest-testmon
  against matching test file names. Those 12 commits were mostly skill-text
  review fixes:
  1. testmon's traced baseline took 9m05s for 5779 tests, and each testmon run
     after it took about 10 seconds.
  2. On the six fix commits that changed only skill files, testmon reran the
     13 tests that already failed in the clone, plus 3 - 9 others. It skipped the
     42 - 60 tests in `tests/test_testing_strategy_skill.py` that read the
     changed `SKILL.md`.
  3. Name matching ran that whole test file in 1 - 2 seconds per commit, and
     caught every pinned failure (2 - 9 per commit).
- The #711 replay, which changes Python code, stopped after two commits when the
  machine restarted. On the commit that changed `wfctl/_review.py`,
  `wfctl/_review_config.py`, and `wfctl/cli.py`, testmon reran 783 tests in 3
  minutes. Name matching never ran on that commit.

## Assumed

- A change to a Python module has most of its tests in a file named for that
  module. If a module's tests live under another name, the light list misses
  them, and the full run before the PR is the first to fail. Many such misses
  would show up as full runs failing after a passing light run.
- Name matching on a change to `wfctl/cli.py` selects every `tests/test_cli*.py`
  file, which may be slow. Nobody has measured it, since the #711 replay
  stopped first. If it proves slow, `cli.py` gets a narrower rule.

## Direct baseline

The light list runs `pytest --testmon` instead of `pytest -q`, along with the
four other `verify` commands. pytest-testmon records which lines each test runs
during a traced full run, and on later runs it reruns only the tests that touch
changed Python code. This repository writes no selection code of its own.

## Decision

A new script, `.github/scripts/changed_tests.py`, picks the tests. It lists the
files the branch changed since it left `main`, and maps each one to test files
by name:

1. A file under `tests/` runs itself.
2. A file under `wfctl/agents/skills/<skill>/` runs
   `tests/test_<skill>*.py`, with dashes in the skill name turned into
   underscores. Any file under `wfctl/agents/` also runs
   `tests/test_skill_cross_references.py`, since most skills and every command
   have no test file named for them.
3. A module `wfctl/<path>/_<name>.py` or `wfctl/<name>.py`, or a script
   `.github/scripts/<name>.py`, runs `tests/test_<name>.py` and
   `tests/test_<name>_*.py`.
4. A change to `tests/__init__.py`, `tests/conftest.py`, `pyproject.toml`, or
   `uv.lock` runs the whole suite, since it can change any test.
5. Any other file selects no tests.

The script then runs pytest on the files it selected, or exits 0 when it
selected none. The `verify_light` list in `wfctl.json` holds this script plus
`ruff`, `mypy`, `check_release_note.py`, and `check_imports.py`, which already
take seconds.

The script measures from where the branch left `main`, not from the last
light run, so it needs no state of its own. Each run covers everything the
branch changed, which grows as the branch grows.

## Diagram

![The light list runs the tests whose file names match what the branch changed](../drawings/935-light-list-matches-test-names.svg)

The two graphs have the same shape, one selector that reads one input and runs
tests. They differ in what the selector reads. testmon reads coverage traced
from Python, so a change to skill text reaches no test, which the red edge
shows. The script reads the list of changed files, so any file with a matching
test name reaches it. The decision is built for a review fix that changes only
a skill's text, which the baseline misses and the decision catches.

## Considered

- The direct baseline, pytest-testmon. We didn't choose this because it doesn't
  track non-Python files, and most review fixes here change skill text. It also
  needs a 9-minute traced run to build its data before the first light run.
- testmon plus the skill-folder rule from the decision. This would catch both
  kinds of change. We didn't choose it because it keeps the traced run and the
  `.testmondata` file for a gain nobody has measured, since the #711 replay
  stopped before name matching ran on Python code.
- Measure from the last light run instead of from `main`. This selects fewer
  tests on a long branch. We didn't choose it because the script would need to
  keep state between runs, and a lost state file would make it select nothing.

## Consequences

- A light run after a skill-text fix takes seconds instead of the full 17
  minutes, and runs the tests that read the changed skill.
- A test whose file name matches nothing in the change is skipped until the full
  run before the PR. A full run that fails after a passing light run is the sign
  of that miss.
- The mapping is this repository's own code, so a new test naming convention
  needs a new rule in the script.

## Verification

- A test runs the script against a branch that changes only a `SKILL.md`, and
  checks that it selects that skill's test files.
- A test checks that a change to `tests/__init__.py` or `tests/conftest.py`
  selects the whole suite.
- A test checks that a branch changing only docs selects no tests and exits 0.
- On #935's own review rounds, `wfctl timings` shows each light run taking
  under a minute.

## Log

- 2026-12-02  proposed  — wfctl's own `verify_light` list needs a way to pick
  tests, and testmon misses skill-text changes (#935)
- 2026-12-31  amended   — #1486: rule 4 adds `tests/__init__.py`, which every
  test module loads and the light list skipped
