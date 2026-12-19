A check-body speed test fails on CI's Python 3.13 job

## Goal

A contributor's CI run passes or fails on what the code does, and the `check-body` speed tests don't fail a linear reader.

## Context

`tests/test_sections.py::test_comments_closed_by_the_bang_closer_read_in_linear_time` failed the `test (3.13)` job twice on PR #1146, at a2a9b95 and 7c311bf, with `assert 33.6 < 8` and `assert 19.7 < 8`. The other 8653 tests passed.

The test times `visible()` on a body and on one four times as long, and fails when the ratio reaches 8. A linear reader gives about 4. Because `test (3.13)` is a required check, this failure blocks the merge of #1146.

## Visualization

No drawing: one test and its timing ratio.

## Scope

Covers the `_growth` helper in `tests/test_sections.py`, which every linear-time test there uses. Doesn't cover how the reader decides what is hidden, which is #1145.

The test is on the `1109-pr-value-evidence` branch and not yet on `main`.

## Decisions and constraints

Verified: the reader is linear on this input on 3.11 and 3.13, including with coverage on and with 2,000,000 extra objects in memory (measured locally, 2026-12-10).

Verified: the test passes when run alone on 3.13 with coverage (2026-12-10).

Assumed: a memory cleanup pause during the full 3.13 run skews the single timing. Not reproduced; a failure that remains with cleanup paused and the fastest of several timings would show it's wrong.

The maintainer decided on 2026-12-10 to fix this later.

## Acceptance criteria

- [ ] `test (3.13)` passes on a full CI run. Verified by the check on the PR.
- [ ] The linear-time tests still fail a quadratic reader. Verified by running them against a reader made quadratic on purpose.

## References

- PR #1146: where the test was added and failed.
