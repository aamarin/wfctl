Make the test suite safe for pytest-xdist and run it with -n 4

Running the suite with `pytest-xdist` at 4 workers makes a full run 3.2x faster, but three kinds of test aren't safe to run in parallel yet. This issue fixes those tests and then makes `-n 4` the local default. The evaluation in #936 measured it (`docs/architecture/scans/936-evaluation.md`, findings 6 and 7).

## Why

On an 8-core codespace, a serial full run took 372 s. Four workers took 117 s on a quiet machine and 127 s with another suite running beside it. Eight workers took about 95 s, but used 41% more CPU than a serial run against 22% for four. Each worker peaks at about 125 MB. If several worktrees run their suites at once, four workers leave cores for the others.

These tests block it:

1. `test_contract_regenerate` deletes and rewrites the shipped `wfctl/contracts/status-payload.json` and `wfctl/_pipeline.py` in place, inside `try`/`finally`. `test_status_contract` reads the same file. If the two run on different workers at the same moment, the read fails. If a run is killed partway through, the shipped file stays deleted until `git checkout` restores it. Both should work on a temp copy, or run on one worker with `xdist_group`.
2. `test_review_gate::test_many_names_with_no_accept_are_read_in_linear_time` and `test_a_long_case_substitution_is_read_in_linear_time` assert that parsing finishes within 2 s of wall time. They failed at 16 workers, and once at 8 workers under load. A budget measured in wall time fails whenever the machine is busy, with or without xdist.
3. `test_install_skills::test_doctor_errors_on_a_missing_bundle` asserts on wrapped output that contains the `bundle` temp path, so it passes or fails with the worker name's length. The `bundle` fixture change filed beside this issue fixes it.

## What this issue does

1. Makes the tests above safe to run in parallel.
2. Adds `pytest-xdist` to the dev dependencies and runs the suite with `-n 4` in `wfctl verify` and in CI.

How often `wfctl verify` runs the suite is #935's, so coordinate with it before editing the verify command. Test isolation is also part of #872's methodology.

## Also in this issue: Copy test repositories from templates and name the bundle folder from a counter

Moved here word for word from #941, which is closed. Both parts of #941 are in scope, with its "Done when". Its `bundle` fixture change is the one item 3 under "Why" above refers to.

Two fixture changes in `tests/conftest.py` and `tests/test_review_gate.py` cut a full test run by about 20%, with no change to what any test checks. The evaluation in #936 measured both (`docs/architecture/scans/936-evaluation.md`, findings 1 - 3).

### Why

Most of a full run goes to starting `git`, not to test logic. Fixtures alone start `git` 20,025 times per run, and the autouse `bundle` fixture gets slower as the run goes on.

1. The `bundle` fixture calls `tmp_path_factory.mktemp`, which lists the whole temp folder to pick the next number. Setup for a test that starts no process grows from 3.4 ms to 14 ms over the run. Replacing it cut a full run from 498.8 s to 440.8 s (12%).
2. Five fixtures build a fresh repository with `git init` and commits for every test: `init_git`, `git_repo`, `agent_dir`, `storyctl_dir`, and `test_review_gate`'s `repos`. Building a one-commit repository costs 18.6 ms, and copying one costs 4.6 ms. Copying each from a session-scoped template saved about 9% of a quiet full run and 31 - 38% of the review gate files.

### What this issue does

1. Names the `bundle` folder from a counter, such as `bundle0`, `bundle1`, instead of calling `mktemp`. A random suffix (`tempfile.mkdtemp`) is fast too, but it changes the folder name's length. That makes `test_install_skills::test_doctor_errors_on_a_missing_bundle` pass or fail depending on where its output wraps.
2. Builds each of the five repositories once per session and copies it with `shutil.copytree` for every test. `repos` also needs its worktree paths fixed after the copy, which `git worktree repair` does.
3. Exports the template fixture from `tests/test_review_gate.py` to `tests/test_pre_open.py` and `tests/test_record_gate.py`, since both borrow `repos`. Without it, those 42 tests error with `fixture '_repos_template' not found`.

The measurement edits from #936 are a working starting point, kept in that branch's state folder as `prof/fixtures.patch`.

### Done when

A full run's wall time and user plus system time, before and after, on the same machine, are in the PR body.

