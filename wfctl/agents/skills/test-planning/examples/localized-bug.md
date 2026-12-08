This plan is for wfctl commit `3d967c6f`, which shell-quoted the issue key in
the session report's pointer line after a review on PR #712 for issue #699.
It's planned against wfctl's testing policy as it stands today. The code and
test files the fix edits get no row, as the contract says.

# Test plan: Shell-quote the key in the session report's pointer line

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #699 | b78f273cfc98e5bd8499b3f82a830e4bcc833781 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
it commits a failing test that reproduces the bug before the fix, and no
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | review on PR #712 | A key containing `$(…)` prints shell-quoted in the pointer line, so the command it names doesn't run the substitution | unit | planned | C1 |
| O2 | issue #699, Scope 1 | A numeric key prints unchanged in the pointer line | unit | reused | C2 |
| O3 | testing-policy.md, Rules | The test reproducing the bug fails before the fix | unit | planned | C1 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the pointer line shell-quotes a key that a shell would expand, such as `$(touch$IFS/tmp/pwn)` | O1, O3 | yes |
| C2 | tests/test_session_report.py::test_a_report_with_a_handoff_prints_the_header_and_leaves_out_the_body | O2 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: the key `$(touch$IFS/tmp/pwn)` is the form a plain f-string passes through |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: nothing counts or checks presence |
| P4 two components disagree | C1: the pointer line prints the exact command step 8 of `start-session` runs |
| P5 gate trusts an input the actor can change | no: the line is printed, not used as a gate |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: `shlex.quote` produces POSIX quoting, which bash and zsh read the same way |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the key is passed through `str()` before quoting |
| P11 instructions contradict the code | no: `start-session` step 8 still names the command the line prints |

## Escalations

- E1  The sources don't say whether a custom `key_pattern` should refuse a key
      like `$(…)` when the branch is created, rather than every printer
      quoting it. Decides: maintainer. Held: the plan quotes at this one
      printer only.

## Assumptions

- No other printer hands the key to a shell. The plan checks only the pointer
  line.

## Completion criteria

- C1 fails on the code before the fix and passes after it.
- C2 still passes.
- E1 is answered, or the maintainer, who decides it, defers it to its own
  issue.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

This section is illustrative. The fix this plan is for committed its test and
its code together, so its history has no failing commit to name. The rows show what the
implementing agent would have recorded, with placeholder ids such as
`<commit-1>` in place of real ones.

Coverage: branch, `uv run pytest --cov=wfctl --cov-branch tests/test_session_report.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_session_report.py::test_the_pointer_line_quotes_a_key_a_shell_would_expand | failed at `<commit-1>`: `AssertionError` showing the key printed unquoted; passes at `<commit-2>` |
| C2 | tests/test_session_report.py::test_a_report_with_a_handoff_prints_the_header_and_leaves_out_the_body | reused, unchanged; passes at `<commit-2>` |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. The fix
changed one f-string inside an existing `if`, and C1 takes that branch.
