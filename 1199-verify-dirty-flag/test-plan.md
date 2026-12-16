# Test plan: Measure ignores a verify run on uncommitted changes

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #1199 | 94f8445802a1d232e20eb67b4e8166b4b7af5cbe |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/wfctl-runs-the-verification.md | 737e16e5908bbf17a961af5a8099e731a9707f8e |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
the tests that reproduce the bug are committed before the fix. No exemption is
claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1199, acceptance criterion 1 | A fix reads `unverified` when its only later evidence is a full verify that started on a dirty tree, including a conclusive run whose tree stayed dirty | integration | planned | C1, C6 |
| O2 | issue #1199, Goal | A fix reads `verified` when a later full verify passed on committed code | integration | planned | C5, C6 |
| O3 | issue #1199, acceptance criterion 2, using the rule the session's task recommends | A fix reads `unverified` when its only later evidence is a verify event with no usable dirty flag | unit | planned | C3, C7 |
| O4 | wfctl-runs-the-verification.md, which binds the verdict to a commit and a dirty flag | The verify event records whether the tree was dirty when the run started, with the same value `verify.json` stores | integration | planned | C2 |
| O5 | the rule in `event_records` that a stored event and its re-read stay one record | A verify stored without the flag and then re-read with it stays one record, and that record holds the flag | unit | planned | C4 |
| O6 | testing-policy.md, Rules | The tests that reproduce the bug fail before the fix, in their own commit | unit | planned | C1, C3 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a conclusive, passing full verify event with `dirty` true, on a commit after the fix, leaves the fix `unverified` | O1, O6 | yes |
| C2 | new: `_verify.perform` on a dirty tree and on a clean one writes an event whose `dirty` equals the saved record's, true and false | O4 | yes |
| C3 | new: the same event with no `dirty` key leaves the fix `unverified` | O3, O6 | yes |
| C4 | new: merging a stored verify with no `dirty` and its re-read with `dirty` false gives one record holding false | O5 | yes |
| C5 | tests/test_findings_measure.py::test_a_fix_is_verified_only_by_evidence_after_it, with `dirty` false added to its event | O2 | |
| C6 | new: `_verify.perform` runs in a git repository and measure reads its event from `events.jsonl`. A dirty tree that stays dirty gives `unverified`, and a clean one gives `verified` | O1, O2 | yes |
| C7 | new: a `dirty` value that isn't a boolean, such as 0 or an empty string, leaves the fix `unverified` | O3 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: no text is matched |
| P2 silence reads as success | C3: a missing flag doesn't read as a clean tree |
| P3 presence stands in for the condition | C1: the flag is present and true, and the fix stays `unverified` |
| P4 two components disagree | C6: measure reads the event `verify` wrote, so a different field name fails. C2: the event and the record agree |
| P5 gate trusts an input the actor can change | no: measure reports and gates nothing |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: wfctl writes and reads the event itself on every host |
| P9 install leaves state behind | C4: an event an older version stored merges with its re-read. C3: an event an older version wrote has a stated rule |
| P10 hand-edited value crashes | C7 |
| P11 instructions contradict the code | no: no skill or reference page describes the rule |

## Escalations

- E1  The issue leaves it to the maintainer whether an older event with no
      dirty flag counts. Decides: maintainer. Held: it doesn't count, since
      the session's task says to build that rule without waiting. One named
      function holds the rule, so the other answer changes that function and
      C3's expected value. The PR body asks for the decision.

## Assumptions

- A conclusive run that started clean also ended clean, since
  `inconclusive` compares the flag before and after the run.

## Completion criteria

- C1, C2, C3, C4, C6, and C7 fail on an assertion before the fix and pass
  after it.
- C5 passes before and after.
- The PR body names E1 for the maintainer.

## Assessment

Verdict: gaps

- TR-001 (MINOR) C5 doesn't say that every verify event in its test carries the flag, so the rejected ones could pass for the wrong reason.
- TR-002 (MINOR) The completion criteria leave out the commit order O6 requires and a passing `wfctl verify`.

Reviewed: test-plan.md (planned part) 89fc1b1d8290521f9988754d2386e12e6b8b9947 on 2026-12-15T03:51Z

## Open clarifications

- answered: E1, a verify event with no dirty flag doesn't count toward a fix, since missing evidence should not be interpreted as successful verification. Maintainer, in the session on 2026-12-15.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch tests/test_findings_measure.py tests/test_verify.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_findings_measure.py::test_a_full_verify_counts_only_when_its_event_says_the_tree_was_clean[dirty] | failed at 0803ed43: `AssertionError`, the fix read `verified`; passes at 59d0313d |
| C2 | tests/test_verify.py::test_the_verify_event_says_whether_the_tree_was_dirty | failed at 0803ed43: `AssertionError: assert None is False` for the clean tree, and the same line for the dirty one; passes at 59d0313d |
| C3 | tests/test_findings_measure.py::test_a_full_verify_counts_only_when_its_event_says_the_tree_was_clean[no-dirty-field] | failed at 0803ed43: `AssertionError`, the fix read `verified`; passes at 59d0313d |
| C4 | tests/test_findings_measure.py::test_a_verify_stored_without_its_dirty_flag_is_not_listed_twice | failed at 0803ed43: `AssertionError`, the merged record held no flag; passes at 59d0313d |
| C5 | tests/test_findings_measure.py::test_a_fix_is_verified_only_by_evidence_after_it | reused, with every verify event now carrying `dirty` false and no expected value changed. The other existing verify events in the file carry it too, as TR-001 asks; passes at 59d0313d |
| C6 | tests/test_findings_measure.py::test_measure_reads_the_dirty_flag_verify_writes | the dirty tree failed at 0803ed43: `AssertionError`, the fix read `verified`. The clean tree can't fail before, since it shows behavior the change keeps; passes at 59d0313d |
| C7 | tests/test_findings_measure.py::test_a_full_verify_counts_only_when_its_event_says_the_tree_was_clean[zero] and [empty-string] | failed at 0803ed43: `AssertionError`, the fix read `verified`; passes at 59d0313d |

### Added during review

Both tests cover `code_identity`, which sets the flag O4 records.

| Case | Test | Evidence |
| --- | --- | --- |
| R1: `git status` fails | tests/test_verify.py::test_a_failed_git_status_reads_dirty | failed at 125647d3: `assert False is True`; passes at 677cfe20 |
| R2: git's settings hide new files | tests/test_verify.py::test_an_untracked_file_reads_dirty_when_git_hides_untracked_files | failed at a8be8f30: `assert False is True`; passes at 98041417 |

### Reassessment of `verify/code-identity`

Two corrections of one rule, and then a third finding, required this on 2026-12-15 at 98041417.

1. Outcome: a verify confirms a fix only when it ran on committed code (#1199). `wfctl-runs-the-verification` binds the result to a commit and a dirty flag.
2. Cause: `code_identity` takes the flag from `git status`, so anything that changes what that command prints changes the flag. All three findings were reproduced.
3. Earlier corrections: 677cfe20 and 98041417. Both assumed that a tree with uncommitted changes should read as dirty whatever git's settings are. The check was a submodule with `ignore` set. It reads as clean at the base and at the head, and there the setting can be the repository's own choice, so the assumption doesn't hold for it.
4. Alternatives: pass `--ignore-submodules=none`, or keep the approach. We didn't choose the flag because a repository whose build writes into an ignored submodule could never get a clean verify.
5. Obligations: O1 to O5 hold with no new test. The base and the head were compared on 10 cases. Only two answers changed, a failed `git status` and hidden new files, and both went from clean to dirty. A clean tree still reads as clean.

Choice: continue, with no further code change. The maintainer kept the submodule behavior, and #1205 decides it. One effect to know: a repository that hides untracked files and always has some now reads as dirty. The release note says so.

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
