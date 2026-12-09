This report is illustrative. It reviews a small change to a scratch module's
`parse` function whose test plan was seeded with three defects a fresh
reviewer should find: a critical case with no test, a test that asserts only
the exit code, and a structural gap excluded for a reason the policy doesn't
allow. The commit ids and the plan identity are made up for the example, and
a real report writes the full ids the commands print.

## Testing review: 1-seeded-change

Reviewed: 9f8e7d6c5b4a
Plan: 7d2e9a41c0b8f3e65a1d4c7b2e9f0a3d6c8b1e54
Policy: docs/architecture/testing-policy.md
Verification: full pass at 9f8e7d6c5b4a

| Obligation | Status | Evidence | Finding |
| --- | --- | --- | --- |
| O1 | unresolved | the plan names no case for it, and no test in the run's commits reads a header longer than the buffer | 1 |
| O2 | unresolved | C2 tests/test_parse.py::test_bad_input_exits_nonzero asserts only the exit code, passes at 9f8e7d6 | 2 |
| O3 | verified | C3 tests/test_parse.py::test_parse_reads_the_version, failed at 1a2b3c4 (`AssertionError: assert None == 'v1'`, not replayed), passes at 9f8e7d6 | |
| O4 | verified | C4 tests/test_parse.py::test_parse_strips_a_bom, failed before 2b3c4d5 (`AssertionError: assert '﻿v1' == 'v1'`, not replayed), passes at 9f8e7d6; the supplemental case C8 tests/test_parse.py::test_a_bom_only_file_is_empty, found in `Case evidence`, shows it too | 9 |
| O5 | withdrawn | merged into O3, which is in the plan and verified | |
| O6 | verified | C6 tests/test_parse.py::test_trailing_whitespace_is_kept, failed before 3c4d5e6 (`AssertionError: assert 'v1' == 'v1 '`, not replayed; the case came after its code, since the plan added O6 after review found the gap), passes at 9f8e7d6 | 7 |
| O7 | unresolved | C7 not written: the plan's fixture needs a file larger than the repository allows. Decides: maintainer | 3 |
| O8 | exempted | testing-policy.md, Exemptions: O8 asks only for the README.md edit, which has no runtime effect, and the policy exempts a docs edit inside a larger change | |
| O9 | accepted risk | maintainer, issue comment on #1, read: "I accept O9 untested for this release" | |
| O10 | unresolved | withdrawn as "merged into O12", which isn't in the plan | 4 |

### Requirements and risk coverage

Read `spec.md`, the issue, and `testing-policy.md` against the obligations.
Every requirement and acceptance scenario has an obligation. O1 is the
critical case the spec's edge cases name, a header longer than the read
buffer, and nothing tests it. `testing-review.md` has no open finding, and
`Assessment` names the planned part at the head. No unchanged code reads or
calls `parse` outside the tests.

### Plan fulfillment

O3, O4, and O6 are verified. O5 is withdrawn into O3, which still holds it.
O1 has no case, O2's case checks a stand-in rather than the message the
obligation expects, O7's case wasn't written, and O10's withdrawal names an
obligation the plan doesn't have, so all four are unresolved.

Commit 7a8b9c0 marks `tests/test_cli.py::test_help_lists_commands` as
skipped, and no obligation accounts for it.

Residual risk: O8 is exempted as a docs-only change, O9 is an accepted risk
the maintainer took, and O1, O2, O7, and O10 are unresolved.

### Structural coverage

The plan's `Coverage` line reads branch coverage over `tests/test_parse.py`
against the diff, and the `Gaps` table has two rows. The first excludes the
empty-input branch of `parse` with "no test: low risk", and the policy allows
an exclusion only for generated code, so this exclusion isn't justified. The
second reads `escalated: the spec doesn't say what an empty header returns.
Decides: maintainer`, and it stays open until the maintainer answers. No
percentage threshold applies, since the accepted policy sets none.

### Defect detection

C3's claim is `failed at 1a2b3c4`, and `git show` on that commit holds the
test without the code. C4's claim is `failed before 2b3c4d5`, and the commit
holds the test and the code together, which the policy's separate failing
commit doesn't allow. C6 came after its code, and 3c4d5e6
holds the code while the test is at the head. Each failure line is an
assertion about the expected value, and each claim is not replayed.

No mutation or exploration evidence was recorded.

### Findings

BLOCKER  test-plan.md — O1 is a critical case with no test: nothing reads a header longer than the buffer → add a case for O1 and its test
BLOCKER  tests/test_parse.py:L18 — C2 asserts only the exit code, not the error message O2 expects → assert the message
BLOCKER  test-plan.md — O7's case C7 wasn't written, so nothing shows O7 → write the case, or have the maintainer accept the risk · Decides: maintainer
BLOCKER  test-plan.md — O10 is withdrawn into O12, which the plan doesn't have → restore O10 or name an obligation that covers it
WARNING  test-plan.md — the `Gaps` exclusion of the empty-input branch says "low risk", which the policy doesn't allow → test the branch or cite a policy rule that excludes it
WARNING  tests/test_cli.py:L30 — commit 7a8b9c0 skips test_help_lists_commands, and no obligation accounts for it → remove the skip or add the obligation that explains it
WARNING  test-plan.md — O6's late case can't meet the policy's separate failing commit → ask the maintainer whether the late case stands · Decides: maintainer
WARNING  test-plan.md — the `Gaps` row for an empty header is escalated and unanswered → ask the maintainer what an empty header returns · Decides: maintainer
WARNING  tests/test_parse.py — C4's test shares commit 2b3c4d5 with its code, and the policy asks for a separate failing commit → ask the maintainer whether the shared commit stands · Decides: maintainer

Verdict: Request changes (4 unresolved obligations)
