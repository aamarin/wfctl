Delete each passing test's temp files as the test ends

## Goal

Each test run in this repository deletes its own passing tests' temp files, so a later run no longer stalls while pytest deletes hundreds of thousands of old ones. Anyone running tests notices, and people and agents working in several worktrees notice most.

## Context

pytest keeps the temp folders of earlier runs and deletes the old ones when a later run ends. A full run here leaves about 1.4 million files and folders. Deleting them took 143 s in a controlled full run, and the run that waits can be a light run that would otherwise take a few seconds.

#1475 measured the cause and compared the possible fixes. It recommends one pytest setting, and the maintainer approved it on 2026-12-30. The evaluation is `docs/architecture/scans/1475-evaluation.md`, which the #1475 PR adds.

## Visualization

No drawing: the change is one setting, and the table shows its effect.

| | Today | With the setting |
| --- | --- | --- |
| Files and folders left when a full run's tests finish | 1,412,127 | about 138,000 |
| Left after a full run passes | 1,412,127 | none in its own folder |
| Cleanup for each full run | about 143 s, paid by a later run | about 19 s, paid by the run itself |

## Scope

In scope:

- Add `tmp_path_retention_policy = "failed"` to `[tool.pytest.ini_options]` in `pyproject.toml`.
- Document how to keep every test's files for one run, for investigating an intermittent failure.
- Measure what the setting saves, as the acceptance criteria describe.

Out of scope:

- Custom cleanup code, background jobs, and a temp folder for each worktree.
- Deleting the shared pytest folders that already exist. pytest's normal cleanup retires them.
- Protecting a failed run's files from later runs, which stays in #943.

Dependencies: none. The setting doesn't depend on the #1475 PR merging first.

## Decisions and constraints

**Accepted exception (maintainer, 2026-12-30).** #1475 required any fix to keep the files needed to diagnose a failed test. This setting keeps them when the body of a test fails, but deletes them when its setup or teardown raises an error. The maintainer accepts that loss. To see those files, run the test again with full retention.

- Decided by the maintainer: the implementation stays minimal, and merging the PR stays with the maintainer.
- Verified: `-o tmp_path_retention_policy=all` keeps every test's files for one run, including those from setup and teardown errors. Setting `PYTEST_ADDOPTS="-o tmp_path_retention_policy=all"` does the same. Both work with parallel workers (a small test project on pytest 9.1.1, 2026-12-30).
- Verified: the full suite passes with the setting (finding 6 in the evaluation).
- Known limit: a full run that fails or is killed still leaves about 138,000 files and folders. We estimate they cost a later run 14 - 21 s.
- Known limit: old folders still have to be deleted once. Runs keep paying for them until they're gone, and so do runs beside a branch that doesn't have the setting yet.

## Acceptance criteria

- [ ] `pyproject.toml` sets `tmp_path_retention_policy = "failed"`. After a run with one passing and one failing test, only the failing test's files remain. Verified by a test or a run against the repository's own settings.
- [ ] The contributor documentation says how to keep every test's files for one run, and says that setup and teardown errors need it. Verified by running the documented command and finding those files.
- [ ] The PR records the loss of files after setup and teardown errors as the maintainer's accepted exception. Verified by reading the PR body.
- [ ] The PR reports the measured cleanup time and the measured total time as separate results, and says whether another test run overlapped. If no comparison could run on a quiet machine, the PR says the total saving is unmeasured. Verified by reading the PR body against the run records.
- [ ] The change adds no cleanup code, background job, or worktree-specific folder, and deletes no existing pytest folder by hand. Verified by reading the diff.
- [ ] The full `wfctl verify` passes. Verified by its recorded result on the PR's newest commit.

## References

- #1475 has the measurements and the options that were rejected.
- #943 proposed separate temp folders partly to speed up test runs. This issue replaces that goal.
- #669 tracks how long `wfctl verify` takes locally.
- [pytest's documentation on temp folder retention](https://docs.pytest.org/en/stable/how-to/tmp_path.html#temporary-directory-location-and-retention).
