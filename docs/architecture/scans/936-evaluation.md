# Evaluation scan for #936

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It measures where a full run of the test suite spends its time, tries the cheapest fixes on the same tests, and recommends which ones to make. The coverage rows below come from the four items in the issue's "What this issue does" list and the handoff's request to measure under contention, and they were written down before any measurement came back. Nothing here changes the suite. Each fix it recommends is a proposal for the maintainer, filed as its own issue (#941, #942, and #943).

## Session 2026-12-02

- Verdict: satisfied
- Scope: full runs of `pytest -q -p no:cacheprovider` on `7cdd6e29`, plus single-file and single-fixture runs where a fix touched one place. Every timing wraps the run in `resource.getrusage(RUSAGE_CHILDREN)` for user time, system time, and peak memory.
- Ran against: 6067 tests. Two machines, since the codespace was rebuilt partway through: a 16-core host on 2026-12-01 and the morning of 2026-12-02, and an 8-core host with 32 GB after 05:43 on 2026-12-02. Every before and after pair below ran on the same host.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file. The fixture edits used for the measurements aren't part of this branch.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Profile a full run and split the time into fixture setup, subprocess launches, and test logic | Resolved (finding 1) |
| B | A prebuilt repository copied per test, measured on the slowest file and the full suite | Resolved (findings 2 and 3) |
| C | A session-scoped repository for tests that only read it | Deferred: bounded from finding 2's numbers, not measured on its own (finding 4) |
| D | Calling wfctl in-process where a test doesn't need a separate process | Deferred: estimated from finding 1's subprocess total, not measured on any file (finding 5) |
| E | What `pytest-xdist` costs and saves on this machine, and whether the tests are safe to run that way | Resolved (findings 6 and 7) |
| F | Each recommended change measured under contention as well as on a quiet machine | Partial: the copied fixtures and xdist were measured both ways, with a limit on the xdist contention numbers (findings 3 and 6). The `bundle` change was measured only under load (finding 1) |
| G | A recommendation, and the change it implies | Resolved (finding 8) |

### Findings

#### 1. Most of the time goes to starting `git`, not to test logic

On the 16-core host, a full run took 498.8 s of wall time, with 201 s of user time and 300 s of system time, and peaked at 180 MB. Of the 473 s spent inside tests:

1. `git` started from a test body took 206 s, over 76,423 calls. Most of those come from wfctl's own review code, which runs about 45 `git` commands each time a test invokes it.
2. `git` started by fixtures took 98 s, over 20,025 calls.
3. Other fixture setup took 63 s.
4. Python and wfctl subprocesses took about 37 s.
5. In-process logic took about 70 s.

A single `git` call costs about 2 ms, mostly in the kernel. That's why system time beats user time. For comparison, `/bin/true` takes 0.8 ms and `python -c pass` takes 20 ms. Building a one-commit repository costs 18.6 ms, and copying one costs 4.6 ms.

Two fixture costs grow as the run goes on rather than staying flat:

1. The autouse `bundle` fixture calls `tmp_path_factory.mktemp`, which lists the whole temp folder to pick the next number. Setup for a test that starts no process grows from 3.4 ms at the start of the run to 14 ms at the end. Replacing it with `tempfile.mkdtemp` cut a full run from 498.8 s to 440.8 s, which is 58 s or 12%. This was measured on the 16-core host under load 4 - 6, and it's the largest single saving found. It wasn't measured on a quiet machine. The quiet rounds in finding 3 include the change in both variants, so they don't isolate it either.
2. pytest keeps the last three runs' temp folders under `/tmp/pytest-of-vscode`, and every worktree shares that folder. Each run deletes the fourth-oldest. Deleting one full run's folder, about 300,000 entries, took 15 s, and that cost lands on whichever run starts next, in any worktree.

The three `test_guard_entry` failures seen from the `main` checkout on 2026-12-01 don't reproduce from this worktree.

#### 2. Copying a prebuilt repository saves 38% on the slowest file

`test_review_gate.py` builds a bare `origin`, a `main` checkout, and two worktrees for each test. A session-scoped template, copied per test and fixed up with `git worktree repair`, ran the file in 30.6 s against 49.1 s built. That's 18.5 s, or 38%, as the median of 3 rounds each on the 16-core host.

`test_pre_open.py` and `test_record_gate.py` borrow the same fixture. Together they ran in 10.6 s copied against 15.4 s built on the 8-core host, which is 31%.

#### 3. Across the full suite, the copied fixtures save about 9% on a quiet machine

The full-suite A/B copied five fixtures from templates (`init_git`, `git_repo`, `agent_dir`, `storyctl_dir`, and `test_review_gate`'s `repos`) and compared them with the same fixtures built. The `bundle` change from finding 1 was in both variants. Each round ran the copied variant first.

| Host and load | Copied | Built | Saved |
| --- | --- | --- | --- |
| 8-core, quiet (load 1.4 - 2.5), round 1 | 390.0 s | 411.4 s | 21 s (5%) |
| 8-core, quiet, round 2 | 376.5 s | 433.9 s | 57 s (13%) |
| 16-core, contended (load 4.4 - 8.0), round 1 | 387.3 s | 464.3 s | 77 s (17%) |
| 16-core, contended, round 2 | 444.0 s | 541.9 s | 98 s (18%) |

The contended rounds ran on the 16-core host, before the rebuild, while other worktrees ran their own suites. They also left 42 tests out of both variants, because `test_pre_open.py` and `test_record_gate.py` couldn't find the template fixture. Those are tests the template speeds up, so the contended numbers understate the saving on that count. However, load rose during each contended round, and the copied variant always ran first, which overstates it. That's why the quiet rounds are the number to plan on: about 39 s, or 9%. The copied variant also used less CPU in both quiet rounds, 377 - 389 s of user and system time against 413 - 435 s. On a machine shared by several worktrees, that saving matters more than the wall time.

#### 4. A session-scoped repository for read-only tests is worth at most a few seconds

This wasn't measured on its own. Copying a repository costs about 4.6 ms against 18.6 ms to build it. So once fixtures copy, sharing one repository across read-only tests saves only the remaining 4.6 ms per test. Even if every test that takes a repository fixture were read-only, that's well under the 21 - 57 s the copy already saves. Deciding which tests only read their repository would also mean auditing every one of them, and a wrong guess makes a test depend on the order tests run in. We didn't choose it for that reason.

#### 5. Calling wfctl in-process would save under 10 s, by estimate

This wasn't measured on any file. The figure is an estimate from finding 1's subprocess total. The two files that start wfctl most are `test_contract_regenerate` (10.8 s) and `test_evidence` (10.5 s). Both start a separate process on purpose, since the process is the behavior they test. Python and wfctl subprocesses take about 37 s across the suite, and most of that belongs to tests like these. So converting the rest would save under 10 s, and we didn't pursue it.

#### 6. `pytest-xdist` cuts a full run to under a third, and 8 workers is the ceiling here

These are full runs with the copied fixtures and `pytest-xdist` 3.8.0, on the 8-core host.

| Workers | Wall time | User + system | Peak per worker | Speed-up |
| --- | --- | --- | --- | --- |
| None (serial) | 372.1 s | 372 s | 143 MB | 1.0x |
| 4 | 117.4 s | 455 s | 129 MB | 3.2x |
| 8 | 90.4 - 103.6 s, 3 runs | 524 s | 123 MB | about 3.9x |
| 16 | 87.5 - 104.3 s, 2 runs | 587 s | 122 MB | no gain over 8 |

Memory isn't a constraint: 8 workers use about 1 GB in total. CPU is. Four workers use 22% more CPU than a serial run, and eight use 41% more. On a machine where several worktrees run their suites at once, that extra work comes out of everyone's time.

Under contention, with a serial full suite running beside each run, 4 workers took 126.6 s and 8 workers took 111.9 s. That's 8% and 8 - 24% slower than quiet. Both suites ran in the same worktree, which caused the failures described in finding 7, so these two numbers show the slowdown but not how many tests fail. Measuring that needs the second suite in another worktree.

#### 7. Three kinds of test aren't safe to run in parallel yet

Four quiet runs at 4 and 8 workers produced no failure that only shows up under xdist. But three kinds of test are at risk:

1. `test_contract_regenerate` deletes and rewrites the shipped `wfctl/contracts/status-payload.json` and `wfctl/_pipeline.py` in place, inside `try`/`finally`. `test_status_contract` reads the same file. Under xdist, the two can land on different workers at the same moment. That didn't happen in the quiet runs, but it did when two suites shared a worktree. And when a run was killed partway through, the shipped file stayed deleted until `git checkout` restored it. These tests need to work on a temp copy, or be pinned to one worker with `xdist_group`.
2. `test_review_gate`'s two linear-time tests assert that parsing finishes within 2 s of wall time. They failed at 16 workers on 8 cores, and once at 8 workers under contention. A budget measured in wall time fails whenever the machine is busy, with or without xdist.
3. `test_install_skills::test_doctor_errors_on_a_missing_bundle` asserts on wrapped output that contains the `bundle` temp path. It passes or fails depending on the path's length, which changes with pytest's run number and the xdist worker name. The `bundle` fix in finding 1 has to name the folder `bundle<counter>` so the length stays predictable.

#### 8. Recommendation: fix the `bundle` fixture first, then template the repositories, then adopt xdist at 4 workers

In order of cost against saving:

1. Replace `tmp_path_factory.mktemp` in the `bundle` fixture with a folder named from a counter. It's a few lines in `tests/conftest.py`, and it saved 58 s (12%) of a full run on the 16-core host under load. It also makes the wrapped-output test from finding 7 deterministic.
2. Copy the five repository fixtures from session-scoped templates. That saves about 9% of a quiet full run, 31 - 38% of the review gate files, and 6 - 13% of CPU time. The change stays inside `tests/conftest.py` and `tests/test_review_gate.py`, so moving modules under #768 doesn't touch it.
3. Adopt `pytest-xdist` with `-n 4` for local runs, once the tests in finding 7 are fixed. Four workers give 3.2x on a quiet machine and 2.9x under contention, both against a quiet serial run, while leaving half the cores free for other worktrees. Eight workers add only about 20 s more, and nearly double the extra CPU.

None of these touch how often `wfctl verify` runs, which #935 covers. #941 carries items 1 and 2, and #942 carries item 3 together with the test fixes it depends on.

### Follow-ups

All three are sub-issues of #669, which tracks how long `wfctl verify` takes locally.

1. #941: the `bundle` counter and the copied repository templates.
2. #942: the contract tests on a temp copy, wall-clock budgets that tolerate load, and `-n 4` as the local default.
3. #943: a separate pytest temp folder for each worktree, so one worktree's cleanup doesn't land on another worktree's run.
