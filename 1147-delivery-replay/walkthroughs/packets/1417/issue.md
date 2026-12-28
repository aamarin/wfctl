# 1413: A test can fail when Git is tidying the repository it copies

## Goal

A full test run doesn't fail because Git was working in the background while a test copied its practice repository.

## Context

The `test (3.13)` job on `main` failed at 5af45c4b with 14679 tests passed and 1 error ([run](https://github.com/aamarin/wfctl/actions/runs/52132315853)). The commit changed only documentation.

```
ERROR tests/test_console_plaintext.py::test_a_held_steps_remedy_reaches_the_console_escaped
shutil.Error: [('.../tests.conftest.build_ignoring_state/.git/objects/maintenance.lock', ..., "[Errno 2] No such file or directory: ...")]
```

`from_template` in `tests/conftest.py` builds a repository once per test process and copies it with `shutil.copytree` for each test (added by #942). The copy listed `maintenance.lock`, and the file was gone before it could be read. Any test that uses a copied repository can fail this way, and a failed run on `main` or on a PR has to be run again.

## Visualization

No drawing: one file disappears during one copy.

## Scope

In: every repository `from_template` builds or copies, and the worktree paths it rewrites afterwards.

Out: other causes of random test failures.

## Decisions and constraints

```
Verified: the error and the run result above (CI log, 2026-12-27).
Assumed: `git commit` in the builder started automatic maintenance that was still running during the copy. Turning automatic maintenance off in the templates and seeing the lock never appear would confirm it.
```

Ignoring `*.lock` in the copy would hide the file but could still copy a half-tidied repository, so stopping the background work is likely the better fix.

## Acceptance criteria

- [ ] A repository built by `from_template` starts no background Git maintenance. Verified by a test that fails without the fix.
- [ ] A copy succeeds when the template's Git maintenance would otherwise have run. Verified by the same test or a second one.

## References

- #942 added the copied repositories.