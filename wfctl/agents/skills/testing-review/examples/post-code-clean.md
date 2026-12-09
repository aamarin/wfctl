This report is illustrative. It reviews a change whose tests show every
obligation the plan holds, so the reviewer finds nothing to report. The commit
ids and the plan identity are made up for the example, and a real report
writes the full ids the commands print.

## Testing review: 2-quote-the-key

Reviewed: 5e6f7a8b9c0d
Plan: 3a9c1e7f5b2d8046c1e3a5f7b9d0c2e4a6b8d1f3
Policy: docs/architecture/testing-policy.md
Verification: full pass at 5e6f7a8b9c0d

| Obligation | Status | Evidence | Finding |
| --- | --- | --- | --- |
| O1 | verified | C1 tests/test_report.py::test_a_key_with_a_space_is_quoted, failed at 4d5e6f7 (`AssertionError: assert 'a b' == "'a b'"`, not replayed), passes at 5e6f7a8 | |
| O2 | verified | C2 tests/test_report.py::test_a_plain_key_is_left_alone, can't fail before: the change keeps this behavior, passes at 5e6f7a8 | |
| O3 | exempted | testing-policy.md, Exemptions: O3 asks only for the docs/reference.md edit, which has no runtime effect, and the policy exempts a docs edit inside a larger change | |
| O4 | accepted risk | maintainer, review comment on PR #2, read: "Windows paths stay untested; I accept that risk for now" | |

### Requirements and risk coverage

Read the issue and `testing-policy.md` against the obligations. Each behavior
the issue states has an obligation, and the one failure family the plan marks
as applying, quoting, has a case. `testing-review.md` has no open finding, and
`Assessment` names the planned part at the head. No unchanged code calls the
quoting function outside the report. Found nothing.

### Plan fulfillment

O1 and O2 are verified, and each test asserts the printed line rather than a
stand-in. O3 is exempted, and O4 is an accepted risk. The run's commits
remove, skip, or change no existing test.

Residual risk: O3 is exempted as a docs-only change, and O4 is an accepted
risk the maintainer took on Windows paths, which no test covers.

### Structural coverage

The plan's `Coverage` line reads branch coverage over
`tests/test_report.py` against the diff, and every decision in the changed
lines has a case. The `Gaps` table is empty. No percentage threshold applies,
since the accepted policy sets none.

### Defect detection

C1's claim is `failed at 4d5e6f7`, and `git show` on that commit holds the
test without the code. Its failure line is an assertion about the quoted key,
and the claim is not replayed. C2 can't fail before, since the change keeps
the behavior it shows.

No mutation or exploration evidence was recorded.

### Findings

None.

Verdict: Approve
