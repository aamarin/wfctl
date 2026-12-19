# Test plan: Compare two sizes in the check-body speed tests

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 0d69f29e7e262698b23cc549fa46f96865c4ac92 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits only
`tests/test_sections.py` and adds a release note, so it has no runtime or
agent-facing effect, and the policy's exemption from an additional behavioral
test covers it. The plan goes deeper than that, because the issue's two
acceptance criteria need evidence: the edited tests have to keep failing a
quadratic reader, and they have to stop failing a linear one on a slow
machine. Every existing check still runs: the test suite, `ruff`, `mypy`, the
release note check, and the import check.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | agreed-scope.md, Goal; Q1 answered (maintainer, issue #1152 comment) | Every speed test in `tests/test_sections.py` that times one read against a fixed limit compares two sizes with `_growth` instead, so a linear reader made uniformly slower still passes | unit | planned | C1 |
| O2 | agreed-scope.md, acceptance criterion 2 | Each edited speed test fails against a reader that is quadratic on its body | unit | planned | C2, C3, C4, C5 |
| O3 | agreed-scope.md, acceptance criterion 1 | `test (3.13)` passes on a full CI run | end-to-end | planned | C6, C7 |
| O4 | testing-policy.md, Rules | The five `verify` commands pass | integration | planned | C8 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `wfctl fault run` with a patch that makes `visible` read each body 10 times, against the edited speed tests; the same patch fails the fixed-limit tests on `main` | O1 | yes |
| C2 | new: `wfctl fault run` with `wfctl/_sections.py` reverted to 1a3cb127, the reader before a95f9e0b, against the spans-after-an-open-tag test | O2 | |
| C3 | new: `wfctl fault run` with `wfctl/_sections.py` reverted to 8dbecdff, the reader before adc8c7a1, against the unclosed-deep-fences test | O2 | |
| C4 | new: `wfctl fault run` with `wfctl/_sections.py` reverted to 1bfdb258, the reader before edcc2581, against the many-inline-tags test | O2 | |
| C5 | new: `wfctl fault run` with `wfctl/_sections.py` reverted to e6c9502d, the reader before b26c4926, against the escaped-pipes test and `tests/test_sections.py::test_many_summaries_read_in_linear_time` | O2 | |
| C6 | CI `test (3.11)` and `test (3.13)` on the PR | O3 | |
| C7 | new: the edited speed tests run 10 times each on 3.11, on 3.13, and on 3.13 with `COVERAGE_CORE=sysmon --cov=wfctl` | O3 | |
| C8 | `uv run wfctl verify` | O4 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2 - C5: each body shape gets the reader that was quadratic on that shape, not one planted quadratic for all of them |
| P2 silence reads as success | C3: `_growth` floors the small timing at 1 ms, which only lowers a ratio, so the smallest size has to keep a quadratic reader's small timing well above 1 ms |
| P3 presence stands in for the condition | no: nothing counts or checks a file's presence |
| P4 two components disagree | no: one helper computes the ratio for every speed test |
| P5 gate trusts an input the actor can change | no: no gate |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | C7: 3.11 and 3.13, with and without coverage |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the tests read no hand-edited value |
| P11 instructions contradict the code | no: no skill changes |

## Escalations

None.

## Assumptions

- The CI slowdown scales both sizes by about the same factor, so it leaves
  the ratio near 4. The issue's own failure (ratios 33 and 19 on a `_growth`
  test) came before `_growth` took the fastest of three timings with garbage
  collection off, and no `_growth` test has failed on CI since that change on
  2026-12-11. The cause of the slowdown is not reproduced locally.
- The fixed-limit summaries test reads the same body as
  `test_many_summaries_read_in_linear_time`, so it can be folded into that
  test once C5 shows the `_growth` test fails the reader it guarded.

## Completion criteria

- C1 fails `main`'s fixed-limit tests and passes the edited ones.
- C2 - C5 each report the edited tests failing.
- C6 passes on the PR, and C7 passes every run.
- C8 passes.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) C1 can't run the same patch against `main`'s tests, and no per-test factor shows each fixed limit would fail.
- TR-002 (MAJOR) Only a uniform slowdown is modeled and O3 rests on one CI run. Decides: maintainer.
- TR-003 (MAJOR) C2 - C5 pass on any failing test, not on the ratio assertion.
- TR-004 (MAJOR) Folding the line 1201 test into `test_many_summaries_read_in_linear_time` isn't shown by C5.
- TR-005 (MINOR) P2 names only C3, and no test size is recorded.
- TR-006 (MINOR) The issue and `exceptions/spec.md` aren't in `Inputs`, and the fifth test has no source.

Reviewed: test-plan.md (planned part) 1aeaabf40e7b364c933bd1abb6ed32500135259e on 2026-12-19T18:29Z

## Open clarifications

- Q1 answered: maintainer: "The fix here should cover those four tests as well
  as `_growth`" (issue #1152 comment by aamarin, the repository owner).

## Implementation

Coverage: none: the change edits only `tests/test_sections.py` and a release note, so no line under `wfctl/` changed; decisions read from the diff

Sizes chosen, as the smaller of the two bodies `_growth` times (TR-005). Timings are the fastest of three on this machine, 3.13, at the smaller and larger size:

| Test | n | Current reader | Reader before its fix |
| --- | --- | --- | --- |
| spans after an open tag | 2000 | 0.012 s, 0.045 s | 0.15 s, 2.2 s (1a3cb127) |
| unclosed deep fences | 500 | 0.0018 s, 0.0065 s | 0.32 s, 5.1 s (8dbecdff) |
| many inline tags | 500 | 0.023 s, 0.061 s | 0.14 s, 2.3 s (1bfdb258) |
| escaped pipes in a cell | 1000 | 0.018 s, 0.072 s | 0.10 s, 1.4 s (e6c9502d, 3.11) |
| summaries between comments | 500 | 0.019 s, 0.076 s | 0.06 s, 0.77 s (e6c9502d) |

The fold that `Assumptions` describes was dropped after TR-004: the summaries-between-comments test stays, converted to `_growth` like the other four, so no test was deleted. `_growth` itself is unchanged apart from its docstring (TR-006).

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | fault `slow-linear.patch`: `visible` reads each body 25 times, which matches CI's 2.0 s against 0.09 s locally on the spans body | failed at 769d2afd (`main`, fault F2): 4 of the 5 fixed-limit tests failed on their limit, such as `assert (197946.63 - 197944.06) < 1` for spans; the 5-second fences test passed. A 10-times version (F1) passed all five, since 10 times 0.09 s stays under 1 s. Passes at 2483d3e5 (fault F3): all 6 ratio tests passed with the same 25-times patch |
| C2 | tests/test_sections.py::test_a_long_line_of_spans_after_an_open_tag_reads_in_linear_time | against 1a3cb127's whole package: `AssertionError` on the ratio, 15.6, in 7.2 s (scratch `run_against.py`, the test function from 2483d3e5). Fault F4 at 2483d3e5 swapped only `_sections.py` and failed with `AttributeError: 'Line' object has no attribute 'raw'`, which is not evidence (TR-003), so the whole old package was used instead; passes at 2483d3e5 |
| C3 | tests/test_sections.py::test_a_body_of_unclosed_deep_fences_reads_in_linear_time | against 8dbecdff's whole package: `AssertionError` on the ratio, 16.5, in 17.0 s. Fault F5 failed with the same `AttributeError` and is not evidence; passes at 2483d3e5 |
| C4 | tests/test_sections.py::test_a_body_of_many_inline_tags_reads_in_linear_time | fault F6 at 2483d3e5 (1bfdb258's `_sections.py`): `assert 15.73 < 8` from `_growth`, in 6.9 s; passes at 2483d3e5 |
| C5 | tests/test_sections.py::test_a_cell_of_many_escaped_pipes_reads_in_linear_time, tests/test_sections.py::test_many_summaries_between_comments_read_in_linear_time, tests/test_sections.py::test_many_summaries_read_in_linear_time | fault F7 at 2483d3e5 (e6c9502d's `_sections.py`): `assert 15.01 < 8`, `assert 13.59 < 8`, and `assert 20.38 < 8`, each from `_growth`; the spans, fences, and inline tags tests passed against this reader, as expected, since it already had their fixes; passes at 2483d3e5 |
| C6 | CI `test (3.11)` and `test (3.13)` on the PR | not run yet: the PR isn't open. Decides: maintainer, under TR-002, how many CI passes show O3 |
| C7 | scratch `repeat.sh`, the six ratio tests 10 times per configuration | 10 of 10 passed on 3.11.18, 10 of 10 on 3.13.18, and 10 of 10 on 3.13.18 with `COVERAGE_CORE=sysmon --cov=wfctl --cov-branch`, at 2483d3e5 |
| C8 | `uv run wfctl verify` | not run yet; runs before the PR |

After the code review, 76afc588 and then 0e7c543c corrected the `_growth` docstring, which now states no timing figure, and changed no test. The cases' tests pass at 0e7c543c (`uv run pytest -q tests/test_sections.py`, 251 passed).

### Gaps

The analysis ran and found no uncovered decision in the changed lines. Each changed test is one `assert` on `_growth`, and C2 - C5 take both its passing and failing outcome.
