Live scenario runner tests pass in any order

## Goal

The tests in `tests/test_live_scenarios_runner.py` pass in any order, whether a contributor runs a few of them or the whole suite. A contributor no longer sees dozens of failures that their change didn't cause.

## Context

Many runner tests can fail at once with `FileNotFoundError`, depending on which test runs first. In one local run with `-n 4`, 105 tests failed. Nothing was wrong with the runner.

These two tests fail in this order:

```bash
uv run pytest -q \
  "tests/test_live_scenarios_runner.py::test_a_check_that_breaks_never_stops_the_run" \
  "tests/test_live_scenarios_runner.py::test_a_stop_before_a_session_starts_none"
```

The first test passes, and the second one fails:

```
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-<user>/pytest-2575/test_a_check_that_breaks_never0/temporary/small-8s4sp40v/attempt'
```

It happens in this order:

1. The `temporary` fixture points Python's temporary folder at the first test's own `tmp_path`.
2. That test calls `build_small`, which uses `_small()` in `tests/live_scenarios_support.py`. `_small()` builds a small repository once for each test process, and every later test copies it. Because of the fixture, it's built inside the first test's folder.
3. The first test passes, so pytest deletes its folder, and the shared repository with it.
4. Every later test in that process that needs the repository fails.

If a test without the fixture needs the repository first, nothing fails. The problem therefore shows up only when `-n 4` hands out the tests in an unlucky order, or when someone runs a subset. CI is passing on `main`, but it runs the same tests and could fail this way on any PR.

## Visualization

No drawing: the failure is one short sequence, and the numbered steps above show it.

## Scope

In scope:

1. Where `_small()` builds the shared repository.
2. `tests/test_live_scenarios_cli.py`, which uses the same helper.

Out of scope:

1. The runner and the scenario checks, which behave correctly here.
2. The timing problem in the file log test, which #1478 covers.

**Dependencies:** none.

## Decisions and constraints

- Verified: the two tests above fail in that order at 2a1356c9, and the test code is the same on `main` at 69602266 (2026-12-31).
- Verified: with the shared repository built before any test ran, all 327 runner tests passed (2026-12-31).
- Verified: `_small()` and the `temporary` fixture both came from 1bc52227 (#1392, 2026-12-24).
- Recommended: create the shared folder when the module is imported, before any test can redirect it. `tests/conftest.py` already does this for `_TEMPLATES`, for the same reason. The repository can still be built on first use.
- Assumed: no other shared test helper has this problem. A cached helper that creates a temporary folder on first use, in a process where a test redirects that folder, would show it's wrong.

## Acceptance criteria

- [ ] The two tests above pass in that order. Verified by running the command, which fails before the fix.
- [ ] The shared repository still exists after a test that used the `temporary` fixture ends, whichever test needed it first. Verified by a test that fails before the fix.
- [ ] The shared repository is still built only once for each test process, and its folder is removed when the process ends. Verified by reading the helper.

## References

- #1478: a different random failure in the same test file.
- #1424: the recheck of this issue's work found the problem. That work didn't cause it.
