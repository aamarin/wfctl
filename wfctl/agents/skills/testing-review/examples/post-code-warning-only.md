This report is illustrative. It reviews a change whose tests show every
obligation, but no verification is recorded at the head, so the one
`WARNING` that requires keeps the verdict at `Request changes`. The commit
ids and the plan identity are made up for the example, and a real report
writes the full ids the commands print.

## Testing review: 4-trim-the-summary

Reviewed: 1b2c3d4e5f6a
Plan: 6f0b2d4e8a1c3e5f7b9d0a2c4e6f8b1d3a5c7e9f
Policy: docs/architecture/testing-policy.md
Verification: none recorded at 1b2c3d4e5f6a

| Obligation | Status | Evidence | Finding |
| --- | --- | --- | --- |
| O1 | verified | C1 tests/test_summary.py::test_a_long_summary_is_trimmed, failed at 0a1b2c3 (`AssertionError: assert 412 == 200`, not replayed), passes at 1b2c3d4 | |
| O2 | exempted | testing-policy.md, Exemptions: O2 asks only for the CHANGELOG.md edit, which has no runtime effect, and the policy exempts a docs edit inside a larger change | |
| O3 | accepted risk | maintainer, issue comment on #4, read: "Fine to ship O3 without a test, I accept the risk" | |

### Requirements and risk coverage

Read the issue and `testing-policy.md` against the obligations. Each behavior
the issue states has an obligation. `testing-review.md` has no open finding,
and `Assessment` names the planned part at the head. Found nothing.

### Plan fulfillment

O1 is verified, and its test asserts the trimmed length. O2 is exempted, and
O3 is an accepted risk. The run's commits remove, skip, or change no existing
test. The `definition of done` fact reads unmet, so no suite run is recorded
at the head, and O1 rests on its own `passes at` row.

Residual risk: O2 is exempted as a docs-only change, and O3 is an accepted
risk the maintainer took on summaries in right-to-left scripts.

### Structural coverage

The plan's `Coverage` line reads branch coverage over
`tests/test_summary.py` against the diff, and every decision in the changed
lines has a case. The `Gaps` table is empty. No percentage threshold applies,
since the accepted policy sets none.

### Defect detection

C1's claim is `failed at 0a1b2c3`, and `git show` on that commit holds the
test without the code. Its failure line is an assertion about the trimmed
length, and the claim is not replayed.

No mutation or exploration evidence was recorded.

### Findings

WARNING  test-plan.md — no verification is recorded at the head, so nothing shows the suite passes at 1b2c3d4 → run `wfctl verify` at the head

Verdict: Request changes (no verification recorded at the head)
