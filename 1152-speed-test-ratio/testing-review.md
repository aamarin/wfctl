# Testing review: Compare two sizes in the check-body speed tests

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 1aeaabf40e7b364c933bd1abb6ed32500135259e | test plan |
| agreed-scope.md | 0d69f29e7e262698b23cc549fa46f96865c4ac92 | requirements |
| issue #1152 | 0d69f29e7e262698b23cc549fa46f96865c4ac92 | issue (body; the owner's comment is read separately via `gh issue view 1152 --comments`) |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | a75f54fe4e1f0d3a7295c5a839a47a75d8862b70 | reason the change skipped the spec |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: the cross-references; requirement and risk coverage and expected outcomes over the obligations the sources state; the walkthrough rule from test levels; failure families P1, P2, P3, P4, P7; completion criteria. Step 4 (plan against `exceptions/spec.md`) also ran. Read beyond the plan: `git show` of the commits C2 - C5 name, to confirm each is the parent state of its fix.

## Findings

### TR-001 · MAJOR · open

- About: O1, C1
- Evidence: test-plan.md § Cases C1 reads "new: `wfctl fault run` with a patch that makes `visible` read each body 10 times, against the edited speed tests; the same patch fails the fixed-limit tests on `main`", and § Completion criteria says "C1 fails `main`'s fixed-limit tests and passes the edited ones." `wfctl fault run --help` says it runs each patch "against unchanged tests, in one copy of HEAD", so one run covers one set of tests. The plan names no way to run the same patch against `main`'s tests. It gives no per-test factor either, and the 3 second tests take unknown time today. The plan's Cases cell for C1 shows O1 only by the "fails before" half.
- Why it matters: a 10x repeat may not push a 3 second test over its limit, so the "fails on `main`" half could come out untrue and nobody would see the criterion is unmeetable. The half that matters for O1, that the edited tests pass under the slowdown, is only in Completion criteria and not in the case.
- Response: say how C1 runs on the pre-edit tests (for example at the commit before the test edit, as its own `fault run`), choose the repeat count per test from measured times so each fixed limit would fail, and put "the edited tests pass under the same patch" in the case's `Shows` text.

### TR-002 · MAJOR · open

- About: O1, O3, C1, C6, C7, Assumptions
- Evidence: test-plan.md § Assumptions says "The CI slowdown scales both sizes by about the same factor, so it leaves the ratio near 4" and also "The cause of the slowdown is not reproduced locally." C1 models only a uniform repeat. The issue comment (2026-12-15) says "a slow CI machine or a memory cleanup pause is the likely cause. This isn't reproduced", and agreed-scope.md's own ratios of 33 and 19 on a `_growth` test came from a slowdown that was not uniform. O3's case C6 is one CI run, and the issue records an attempt 1 failure and an attempt 2 pass of the same commit.
- Why it matters: code written from this plan passes every case when the slowdown is uniform, and nothing shows what happens when it hits one size, or a stall covers all three timings of the larger size. A single green CI run cannot tell "fixed" from "passed this time". The acceptance criterion "`test (3.13)` passes" would be shown by luck.
- Response: add a case that slows only the larger or only the smaller size, and say what the ratio test should do with it. Say how many CI runs (reruns of the job count) O3 needs before it is shown. If the plan accepts the residual, escalate it rather than leave it in Assumptions.
- Decides: maintainer. No source states whether a non-uniform stall must be tolerated, or how many passing CI runs show O3.

### TR-003 · MAJOR · open

- About: O2, C2, C3, C4, C5, P1
- Evidence: test-plan.md § Completion criteria says "C2 - C5 each report the edited tests failing." O2 says "Each edited speed test fails against a reader that is quadratic on its body." The reverted readers are older whole-file versions of `wfctl/_sections.py`. I confirmed that each named test commit's `_sections.py` equals its fix's parent, but the plan doesn't say how a revert fails.
- Why it matters: a revert that crashes, times out at the fault tool's 1500 second limit, or fails on a changed behavior shows a failing test too, without the ratio assertion having caught anything. Code could ship with a ratio threshold that no quadratic reader reaches, and the cases would still read as shown.
- Response: change the criterion to "each named test fails on its `_growth` ratio assertion against its reader, and passes against HEAD's reader", and record the ratio each reader gives.

### TR-004 · MAJOR · open

- About: O1, O2, C5, Assumptions
- Evidence: test-plan.md § Assumptions says "The fixed-limit summaries test reads the same body as `test_many_summaries_read_in_linear_time`, so it can be folded into that test once C5 shows the `_growth` test fails the reader it guarded." C5 reverts to e6c9502d and names two tests. `git show b26c4926` says that one fix changed both the escaped pipe count and the summary comment scan, so C5's reader is quadratic in both; and `git log -S` shows `test_many_summaries_read_in_linear_time` came later, in cfd27c4f, for run 011's tag list copy.
- Why it matters: the fold deletes the test at line 1201, and C5 can't show the survivor catches the summary comment scan on its own: it would fail on the run 011 quadratic too. Folding is also a plan decision with no obligation row, and the issue comment says to cover four tests, not remove one. A summary-comment quadratic could come back with every case still passing.
- Response: either convert the line 1201 test in place and keep it, or add a case that plants only the summary comment scan from b26c4926, run against the folded test, and give the fold an obligation row. Split C5 so each of its two shapes has its own result.

### TR-005 · MINOR · open

- About: P2, C2 - C5
- Evidence: test-plan.md § Failure families P2 names only C3. Every converted test goes through `_growth`'s `max(timed(n), 1e-3)` floor, and the plan chooses no size for any test. The old readers took about 10 to 60 seconds at the sizes in the issue, and the plan names no time budget.
- Why it matters: too small a size leaves the smaller timing near the floor and drops a quadratic reader's ratio under 8, and too large a size makes C2 - C5 slow. The cases would catch the first but the plan doesn't say what the sizes are for.
- Response: record the size chosen for each of the five tests, and the smallest timing C2 - C5 see, in the P2 row, not only for C3.

### TR-006 · MINOR · open

- About: Inputs, O1
- Evidence: test-plan.md § Inputs lists `agreed-scope.md` and the policy. Q1 is the owner's issue comment, which says "those four tests", and the plan converts five, since it includes the 5 second `time.monotonic` test at line 917. `exceptions/spec.md` says "the five fixed-time speed tests". The comment's "as well as `_growth`" also has no obligation or statement that `_growth` stays as it is.
- Why it matters: a reader checking O1 against the issue sees four tests and a fifth with no source. The plan's `Inputs` table doesn't include the comment or `exceptions/spec.md` it relies on.
- Response: list the issue and `exceptions/spec.md` in `Inputs`, say why the fifth test is in scope, and say whether `_growth` changes.

## Disagreements

None.
