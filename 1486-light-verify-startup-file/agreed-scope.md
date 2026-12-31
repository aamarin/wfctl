Ensure light verification runs the entire test suite when shared test initialization changes

## Goal

When a branch changes `tests/__init__.py`, `wfctl verify --light` runs the whole test suite. A developer or agent who breaks the shared test setup finds out right after the fix, not at the full run before the PR.

## Context

Currently, the test step of a light run can pass without running any tests after a change that can affect all of them. `.github/scripts/changed_tests.py` picks the tests for a light run from the files a branch changed. Three files make it pick the whole suite: `tests/conftest.py`, `pyproject.toml`, and `uv.lock`. `tests/__init__.py` isn't one of them, although every test module loads it.

With only `tests/__init__.py` changed, the script exits 0 and prints:

```
no tests match the change
```

If the branch also changes `wfctl/_verify.py`, the script runs the tests named for that module and nothing else.

`tests/__init__.py` was empty until PR #1429 (#1384). It now points `XDG_STATE_HOME` at a temporary folder, which keeps test runs from writing fake measurements into a developer's private folder. A mistake there can affect any test, or let tests write to real data again.

This delays a failure rather than hiding it, since the full `wfctl verify` before the PR still runs every test. We have no evidence that a regression got past verification this way. The priority is low.

The gap came up while measuring #949, which stays closed as not planned. This issue doesn't depend on that proposal.

## Visualization

No drawing: the fix adds one file to a list of three, and a drawing would repeat that sentence.

## Scope

In scope:

1. Add `tests/__init__.py` to the files that select the whole suite.
2. Extend the selector's tests in `tests/test_changed_tests.py`.
3. Update the rule where it's written down: the script's docstring and `docs/architecture/design/935-light-list-matches-test-names.md`.
4. Repeat the inspection below against `main` when the work starts. Report anything new to the maintainer before adding it to this issue.

Out of scope:

1. Reopening #949, or picking tests from what changed since the last passing run.
2. Saved selection state, dependency analysis, caching, or a general way to discover shared test files.
3. Changes to the full verify or to the number of test workers.
4. Other selector improvements, including the two findings listed at the end of the next section.

Dependencies: none.

## Decisions and constraints

Verified on 2026-12-30 against `main` at b624f864, by running the script in a scratch repository:

| Change on the branch | What the script selects |
| --- | --- |
| `tests/__init__.py` modified, added, or deleted | nothing, exit 0 |
| `tests/__init__.py` and `README.md` | nothing, exit 0 |
| `tests/__init__.py` and `wfctl/_verify.py` | `tests/test_verify.py` only |
| `tests/__init__.py` and `tests/conftest.py` | whole suite |
| `tests/conftest.py`, `pyproject.toml`, or `uv.lock` | whole suite |

Verified: PR #1429 changed both `tests/__init__.py` (391328b4 and 614b07bb) and `tests/conftest.py` (292b3f79). The script compares the whole branch with `main`, and the `conftest.py` change came first in the branch's history.

Assumed: light runs on that branch therefore selected the whole suite after `tests/__init__.py` changed. This is inferred from the commits, not read from the output of those runs.

Verified: `light-verify-between-review-rounds` is accepted and lets each repository decide what its light run checks, so this fix fits it. The design record that lists the three files, `935-light-list-matches-test-names`, is still `proposed`. The maintainer decides whether to accept it with this correction.

Verified: a bounded inspection of `main` at b624f864 found no other startup file that every test loads and the script leaves out. `tests/conftest.py` is the only `conftest.py`. There is no `pytest.ini`, `tox.ini`, `setup.cfg`, or `pytest_plugins` entry, and pytest's settings are in `pyproject.toml`, which the script already lists.

The inspection found two related gaps. Neither is part of this issue unless the maintainer adds it:

1. Moving `tests/conftest.py` to another name selects no tests. Git reports the move as a rename, and the script reads only the new name. Moving `tests/__init__.py` would behave the same way after this fix.
2. A change to a helper that only some tests import, such as `tests/_review_rounds.py` or `tests/fixtures/finding_rows.py`, selects no tests.

## Acceptance criteria

- [ ] A committed change to `tests/__init__.py` alone selects the whole suite. Verified by a new case in `tests/test_changed_tests.py`.
- [ ] A change to `tests/__init__.py` still selects the whole suite when the branch also changes a file with matching tests or a file with none. Verified by a case for each.
- [ ] Adding, modifying, or deleting `tests/__init__.py` selects the whole suite. Verified by a case for each.
- [ ] The three existing whole-suite files and ordinary test selection behave as they do today. Verified by the existing tests in `tests/test_changed_tests.py`, unchanged.
- [ ] The new tests fail before the fix and pass after it. Verified by running them against both versions of the script, with both results in the PR.
- [ ] The script's docstring and the design record both list `tests/__init__.py` among the files that select the whole suite. Verified by reading both.
- [ ] The PR says whether the repeated inspection found any other shared startup file the script leaves out, with evidence and a recommendation for each. Verified by reading the PR.

## References

- [The closing comment on #949](https://github.com/aamarin/wfctl/issues/949#issuecomment-8231245576), which first reported the gap.
- #935, which added the light run and the test selector.
