# Test plan: Keep Git from tidying a repository while a test copies it

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 235c800bba9008cf7160265dd80245d431a6fd06 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change fixes a bug in the
test fixtures, so it commits a failing test that reproduces the cause before
the fix, and no exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1413, AC1 | Building each repository `from_template` makes starts no `git maintenance` and no `git gc`, in the repository or in the bare `origin` it pushes to | integration | planned | C1 |
| O2 | issue #1413, AC2 | The copy `from_template` returns is made with no Git maintenance started, on commits and pushes that start it without the fix | integration | planned | C1 |
| O3 | testing-policy.md, Rules | The test reproducing the bug fails before the fix | integration | planned | C1 |
| O5 | Q1 answered (maintainer, in the session on 2026-12-27) | A push to the bare state repository that `make_env` in `tests/state_repo.py` makes starts no `git maintenance` and no `git gc` in it, since `tests/test_store_terminal.py` copies it right after a push | integration | planned | C4 |
| O4 | issue #1413, Scope "In" | The copy still holds the same files as the template, and its worktree paths still lead only to the copy | integration | reused | C2, C3 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: for each repository in `_REPOSITORIES`, build and copy it through `from_template` with an empty template folder and `GIT_TRACE` on, and find no `git maintenance` or `git gc` in the trace | O1, O2, O3 | yes |
| C2 | tests/test_shared_fixtures.py::test_a_change_to_one_copy_never_reaches_the_next | O4 | |
| C3 | tests/test_shared_fixtures.py::test_the_review_repositories_lead_only_to_their_own_copy | O4 | |
| C4 | new: commit and push to the state repository `make_env` makes, with `GIT_TRACE` on, and find no `git maintenance` or `git gc` in the trace | O5 | yes |

C1 runs once per repository. `init_git` makes no commit, so Git starts no
maintenance there and its run passes before the fix too. The other four fail.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: Git 2.43 runs `git gc` after a push where Git 2.56 runs `git maintenance`, so the test looks for both. It must not match `git config maintenance.auto`, which the fix itself runs |
| P2 silence reads as success | C1: an empty trace would pass, so the test first asserts the trace shows `git init` |
| P3 presence stands in for the condition | C1: checks that maintenance didn't start, not that a setting is present |
| P4 two components disagree | no: one setting, read by Git alone |
| P5 gate trusts an input the actor can change | no: no gate |
| P6 fallback inherits another's state | C1: a template an earlier test built would leave the trace without a build, so the test uses its own template folder |
| P7 shipped step can't be invoked | no: nothing ships |
| P8 second host behaves like the first | C1: runs on Git 2.43 locally and Git 2.56 in CI |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: no input is read |
| P11 instructions contradict the code | no: no instructions change |

## Escalations

None.

## Assumptions

- The CI failure needs Git 2.47 or later, where maintenance keeps running
  after `git commit` returns. On Git 2.56.1, the version CI ran,
  `maintenance.lock` was still there right after a commit in 70 of 100
  repositories, and in 0 of 100 with automatic maintenance off. C1 checks that
  maintenance doesn't start, rather than waiting for the race, so it gives the
  same answer on every Git version.

## Completion criteria

- C1 fails on an assertion naming the maintenance command before the fix, for
  the four repositories with a commit, and passes for all five after it.
- C4 fails on an assertion naming the maintenance command before its fix, and
  passes after it.
- C2 and C3 still pass.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) C2 compares one copy with another, so it doesn't show O4's "same files as the template".
- TR-002 (MINOR) The plan doesn't say `_REPOSITORIES` holds every `from_template` builder C1 has to cover.
- TR-003 (MINOR) The completion criteria leave out the policy's required `wfctl verify` checks.
- TR-004 (MAJOR) C4 passes on an empty trace, since it asserts nothing the trace has to show.

Reviewed: test-plan.md (planned part) 5c37b106449511a3f3c8f81d87fb0ca580cc9699 on 2026-12-27T18:30Z

## Open clarifications

- Q1  Does this branch also fix the repository copies outside `from_template`
  that can fail the same way: the bare state repository
  `tests/test_store_terminal.py` copies, and the repositories the live scenario
  tests copy? Asked in the session on 2026-12-27. Decides: maintainer.
- Q1 answered: the maintainer: yes, where the fix fits well within this
  branch's scope (in the session on 2026-12-27). The state repository fits. The
  live scenario repositories don't, since their fix belongs in `live_scenarios/`,
  so they go to a follow-up issue.

## Implementation

Coverage: none: the change edits only test fixtures and adds no decision, so the changed lines were read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_shared_fixtures.py::test_git_never_tidies_a_repository_a_test_copies | failed at `a43a9673` for `git_repo`, `agent_dir`, `storyctl_dir`, and `repos`: `AssertionError: assert ['git mainten...o --no-quiet'] == []`; passes at `f8a592f3`. Both results were the same on Git 2.43.0 and on Git 2.56.1, the version CI runs |
| C4 | tests/test_shared_fixtures.py::test_git_never_tidies_the_state_repository_a_push_reaches | failed at `a233a3d6` on Git 2.43.0: `AssertionError: assert ['git gc --au...auto --quiet'] == []`; passes at `88489a39`. It first asserts that the trace shows `receive-pack`, so an empty trace can't pass |
| C2 | tests/test_shared_fixtures.py::test_a_change_to_one_copy_never_reaches_the_next | reused, unchanged; passes at `f8a592f3` |
| C3 | tests/test_shared_fixtures.py::test_the_review_repositories_lead_only_to_their_own_copy | reused, unchanged; passes at `f8a592f3` |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. The two
fixes add settings and no branch.
