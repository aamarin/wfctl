# Pull Request

## Summary

wfctl's tests copy a prepared Git repository instead of building one each time. `test (3.13)` failed twice on `main` because Git was still running maintenance in one of those repositories while a test copied it. The copy listed Git's lock file, and Git deleted the file before the copy could read it.

The prepared repositories now have Git's automatic maintenance turned off, so nothing changes them during a copy. This stops a failure that could hit any PR's required test check at random.

### Before / After

```
Before
  git commit ──▶ returns ──▶ test copies the repository ──▶ lock file is gone, copy fails
       └──▶ maintenance keeps running, then deletes its lock file

After
  git commit ──▶ returns ──▶ test copies the repository ──▶ copy succeeds
       (no maintenance starts)
```

## Limitations and decisions

- Three other tests copy a repository with maintenance still on: two live scenario ones and one in `tests/test_checkout_marks.py`. A failure there is unlikely, since a slower step runs before each copy. #1416 covers them.
- The branch also fixes the state repository `tests/test_store_terminal.py` copies, which #1413 didn't list. Q1 answered: the maintainer: yes, where the fix fits well within this branch's scope (in the session on 2026-12-27). The state repository fits. The live scenario repositories don't, since their fix belongs in `live_scenarios/`, so they go to a follow-up issue.
- The testing review of the plan left four findings open:
  - TR-001: the plan says a copy holds the same files as its template, and the tests only compare one copy with another. Nothing here changes how the copy is made.
  - TR-002: the plan doesn't say that the test's list holds every repository `from_template` builds.
  - TR-003: the plan's completion criteria don't name `wfctl verify`.
  - TR-004: the plan doesn't ask the state repository test to prove its trace isn't empty. The test looks for the push in its trace, but the Git that pushes writes that word too. The test still failed before the fix, so it does see what the push starts. #1416 covers the stricter check.

## Validation

- A repository built by `from_template` starts no background maintenance: met. `tests/test_shared_fixtures.py::test_git_never_tidies_a_repository_a_test_copies` traces Git while each of the five repositories is built and copied, and fails if Git starts maintenance. It was committed before the fix, where it fails for the four repositories that make a commit. It passes for all five with the fix. Both results are the same on Git 2.43.0 and on Git 2.56.1, the version CI runs.
- A copy succeeds when maintenance would otherwise have run: met by the same test, since it makes the copy too.
- `test_git_never_tidies_the_state_repository_a_push_reaches` does the same for a push to the state repository. It also fails before its fix and passes after it, on Git 2.43.0.
- Removing only the setting on the bare `origin` makes the `repos` case fail, so the first test covers both settings.
- To confirm the cause, I made 100 commits in new repositories on Git 2.56.1. The lock file was still there after 70 of them, and after none with maintenance turned off.
- `wfctl verify` passed in full: 14,698 tests, `ruff`, `mypy`, the release note check, and the import check.
- Not checked: the original failure wasn't reproduced through the test suite, only its cause.

## Engineering details

- The tests check that maintenance never starts, rather than waiting for the lock file. A test that waited would pass whenever Git finished first.
- We didn't skip lock files in the copy, because that could still copy a repository Git is halfway through changing.
- The bare repositories need their own setting, `receive.autogc`. A push starts maintenance in the repository it reaches, and an older Git ignores `maintenance.auto` there.

### Needs a spec?

No. No behavior change: only the test fixtures change, so a user of wfctl sees nothing new and no state is saved between runs. No significant design decision: a few lines turn off Git's automatic maintenance in the repositories the tests build, and one commit undoes it. No ownership change: the same builders still make the same repositories, and nothing moves between components.

### Moves a boundary?

No. The change edits only test fixtures, and nothing moves between components.

Contexts: none

## Related work

- Closes #1413
- #942 added the copied repositories.
- #1416 (filed) turns maintenance off in the three copies this PR leaves, and tightens the state repository test's trace check.
