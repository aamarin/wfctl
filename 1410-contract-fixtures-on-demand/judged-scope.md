Build the contract test repositories only for tests that use them

## Goal

A test run that doesn't check the status contract starts its first test without building the contract's sample repositories.

## Context

Every pytest process builds seven throwaway Git repositories before it runs a test. `tests/conftest.py` does this in `_build_contract_fixtures`, which runs when the file is imported. Only `tests/test_status_contract.py` uses the result.

I measured the build three times in one process, on `main`'s code at bcf5da09, on 2026-12-27:

| Measure | Per test process |
| --- | --- |
| Processes started | 801 |
| CPU time | 2.2 s (0.55 s in Python, 1.6 s in child processes, mostly Git) |

A run with `-n 4` pays this five times, once in each worker and once in the process that starts them. That's about 11 s of CPU, calculated from the figure above. A quick test file pays it too, and its own tests can take less time than the build.

Since #1414 merged on 2026-12-27, `wfctl verify --light` uses four workers whenever it picks two or more test files. Those runs used to build the repositories once and now build them five times, so each one spends about 11 s of CPU on the build instead of about 2 s. Agents run a light check after every review fix, which makes this fix worth more than it was before.

The function's docstring says the build runs at import because "a handful of `git init` calls is cheap". That no longer holds.

## Visualization

| Run | CPU spent on the build today | After |
| --- | --- | --- |
| One test file, no workers | 2.2 s | 0 |
| Several test files, `-n 4` | about 11 s (calculated) | 0 |
| A run that includes `test_status_contract.py` | the same as above | 2.2 s for each worker that runs a test needing it |

## Scope

In scope:

- When the contract's sample repositories are built.

Out of scope:

- What the status contract records, which #559 covers.
- pytest's shared temp folder, which #943 covers.
- How many workers a light run uses, which #1402 settled.

Dependencies: none.

## Decisions and constraints

- Verified: only `tests/test_status_contract.py` reads `CONTRACT_FIXTURES` and `CONTRACT_FIXTURE_PAYLOADS`, and it reads them inside tests, not while pytest collects them (searched `tests/` and `wfctl/`, 2026-12-27).
- Verified: `wfctl contract regenerate` builds the same repositories through `wfctl._contract.fixture_states`. Both callers have to keep using that one function.
- Assumed: a run finishes about 2 s sooner on a quiet machine. The CPU time is measured, but the elapsed time isn't. The timing in the last criterion would show it's wrong.

Correctness risks:

1. **The build could pick up a test's environment.** Today it runs before any fixture. If it runs inside a test, a changed environment variable, a changed folder, or an automatic fixture could change the payload it records.
2. **One test could change another's data.** The tests share one set of reports, so a later build has to keep them shared and unmodified, or give each test its own copy.
3. **Another test could depend on the build by accident,** such as on a module it imports. Running test files on their own would show it.

The implementer chooses the mechanism, such as a session-scoped fixture.

## Acceptance criteria

- [ ] Running `tests/test_plan_review_skill.py` alone never calls `fixture_states`. Verified by a test that fails if importing `tests/conftest.py` starts a process.
- [ ] `tests/test_status_contract.py` runs the same tests with the same assertions, and passes alone, in the full suite, and with `-n 4`. Verified by comparing the test lists and results before and after.
- [ ] The payloads built for the contract are the same before and after the change, apart from temporary paths and commit IDs. Verified by comparing both sets once and putting the result in the PR.
- [ ] Each process builds the repositories at most once. Verified by a test that counts the calls.
- [ ] A quick single-file run uses at least 1.5 s less CPU, and a quick selection with `-n 4` uses at least 7 s less. Verified by at least five alternating runs of each version, with CPU and elapsed times in the PR.
- [ ] If #1411 has already merged, the PR says whether the light-run cutoff still fits. It times a one-file, two three-file, and a five-file selection on one and four workers, at one and three worktrees, five times each. It recommends a cutoff of 5 if the three-file selections lose more than 5 seconds at one worktree, and no cutoff if the one-file selection gains. A change to the cutoff in `.github/scripts/changed_tests.py` gets its own issue. The same PR updates the timings in that script's docstring, and says how much slower a quick two- or three-file selection gets while other worktrees run tests. The docstring gives that figure only for a run alone. #1402 chose two files from evidence that supports it but doesn't prove it's the best. Verified by the timing table in the PR. If #1411 hasn't merged, its PR runs this check instead.
- [ ] The full `uv run pytest -q -n 4` passes.

## References

- #936 measured where the suite's setup time goes, and #942 made the fixes it recommended. Neither covers this build.
- #669 tracks how long `wfctl verify` takes locally.
- `docs/architecture/scans/936-evaluation.md` holds the earlier measurements.
