# Test plan: Pre-open import checks read the recorded commit, and a failed approval run is an error

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #973 | a5de3ff2eb2cbf6371a52223c68fe42ab5e11dc3 |
| issue #974 | ad5913b9b7e14b275a956ff9a23e4adc9cc07e4c |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/pre-open-runs-trunk-import-check.md | 792eb1a3fc79d706bae42530062eaac1e9d1f95c |
| docs/architecture/design/974-approval-reads-unapproved-line.md | f15b7aa1975fbf2abe7ae162a729e4e7dd12cf01 |

## Policy

`docs/architecture/testing-policy.md` applies. Both fixes alter behavior, so
each commits a failing test before the code that makes it pass, and no
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #973 | The rule check reads the recorded commit's files: a forbidden import at HEAD is reported even when the worktree copy of the file no longer has it | integration | planned | C1 |
| O2 | issue #973 | A file only the worktree has, such as an untracked module with a forbidden import, isn't read by the rule check | integration | planned | C2 |
| O3 | pre-open-runs-trunk-import-check.md, driver 1 | The branch can't hide a file from the rule check through its own `.gitattributes` (`export-ignore`) | integration | planned | C3 |
| O4 | issue #974; 974-approval-reads-unapproved-line.md, Verification 2 | The real script failing in its notes read after printing `merge base` gives an error, not a person problem | integration | planned | C4 |
| O5 | 974-approval-reads-unapproved-line.md, Verification 3 | A plain pass that prints the unapproved line and a traceback on stderr gives an error | integration | planned | C5 |
| O6 | 974-approval-reads-unapproved-line.md, Verification 1 and Assumed | The real script on an unapproved widening still gives the person problem, which pins the unapproved line's wording | integration | reused | C6 |
| O7 | pre-open-runs-trunk-import-check.md | An approved widening still reads as approved, and exit codes other than 0 and 1 are still errors | integration | reused | C7, C8 |
| O8 | testing-policy.md | C1, C4 and C5 fail on the code before the fix | integration | planned | C1, C4, C5 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: HEAD commits a forbidden import, the worktree file drops it uncommitted, and pre-open's recorded result still lists the `import-rules` problem | O1, O8 | yes |
| C2 | new: an untracked worktree module with a forbidden import doesn't make the rule check fail at a clean HEAD | O2 | yes |
| C3 | new: a committed `.gitattributes` marking the bad module `export-ignore` still gets the `import-rules` problem | O3 | |
| C4 | new: real script, unapproved widening, notes ref pointed at a non-commit so the notes read fails, gives an error | O4, O8 | yes |
| C5 | new: stub plain pass prints `✗ This branch adds …` and writes a traceback to stderr, exit 1, gives an error | O5, O8 | yes |
| C6 | tests/test_pre_open.py::test_an_unapproved_widening_needs_a_person | O6 | |
| C7 | tests/test_pre_open.py::test_a_widening_a_person_approved_at_head_is_not_reported | O7 | |
| C8 | tests/test_pre_open.py::test_an_outcome_the_check_cant_read_is_an_error | O7 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5: the marker alone isn't enough when stderr carries a traceback; C6 pins the real wording |
| P2 silence reads as success | C4: a failed notes read must not read as an answer; C8 keeps unknown exits as errors |
| P3 presence stands in for the condition | C4: output on stdout no longer stands in for "unapproved" |
| P4 two components disagree | C1: pre-open and CI's `lint` job read the same commit's files |
| P5 gate trusts an input the actor can change | C1, C3: the worktree and the branch's `.gitattributes` can't change what the rule check reads |
| P6 fallback inherits another's state | C2: worktree-only files don't leak into the commit's check |
| P7 shipped step can't be invoked | no: no step or skill changes; `uv run wfctl pre-open` is run on this branch before the PR |
| P8 second host behaves like the first | no: the export uses git plumbing that behaves the same on every supported host |
| P9 install leaves state behind | no: the export goes in a temporary directory removed after the run |
| P10 hand-edited value crashes | no: no user-edited value is read |
| P11 instructions contradict the code | no: no skill text changes |

## Escalations

None.

## Assumptions

- `import_approval` reads only git, not the working files, so it keeps
  `session.root` as its working directory (issue #973's last paragraph, and
  `approval_check` reads every file through `git ls-tree` and `git cat-file`).
- The script reads nothing outside the repository's committed files, so an
  export of the commit holds everything it needs.

## Completion criteria

- C1, C2, C4 and C5 fail on the code before the fix and pass after it.
- C3 and C6 - C8 pass after the fix.
- `uv run wfctl pre-open` on this branch records a result with no error.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.
