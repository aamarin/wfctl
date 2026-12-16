# Replays of C3, C11, and C16

The testing policy asks for a committed failing test before the code that makes it pass. These three cases don't have one. On 2026-12-15, the maintainer accepted that exception, provided each test fails on the previous code for the intended reason and passes on the corrected code. Each one does. The PR body has to name the exception. The commit history and the testing policy stay as they are.

## Why each case needs the exception

- C3: the test was committed first, in `950b2845`, but it failed there for the wrong reason. Its `verify` value was invalid, so `wfctl verify` stopped with "'verify' entry 1 must be a non-empty list of strings, got a string". `affac8e1` corrected the value in the same commit as the fix.
- C11 and C16: the tests were written after `affac8e1`, which already made them pass.

## Commits tested

| Code | Commit |
| --- | --- |
| Previous code, the parent of the fix | `950b2845146c7a0641e74ad924167cfc362503d8` |
| The fix | `affac8e18399274561d17e8a238f93f07a0c28f4` |
| The branch head, which the test files come from | `d4422d3ec9dc4529b24eb0657aa931195285f827` |

## Results

C11 and C16 each run twice, on an old folder one branch used and on one both branches used. Both runs gave the same result.

| Case | Failure on `950b2845` | What the failure shows | `affac8e1` | `d4422d3e` |
| --- | --- | --- | --- | --- |
| C3 | `assert not (other / "verify.json").exists()`: `assert not True` | A verify on `11-aaa` left its result where `22-bbb` reads its own | passes | passes |
| C11 | `assert json.loads(status.output)["auto_approve"] is False`: `assert True is False` | The old auto-approve at the top of the folder still counted | passes | passes |
| C16 | `assert top_of(shared.folder) == before`, after `review start code` on `11-aaa` | The command added an event to the old `events.jsonl` and added two more files to the old state | passes | passes |

C11 checks three things and stops at the first failure, so each check was also run alone. All three fail on `950b2845` and pass on `affac8e1`:

1. Auto-approve: `assert True is False`. The old approval still counted.
2. Sign-off: the signed-off commit wasn't in `pending`, which was empty. The old sign-off still covered it.
3. Verify: `pr_verification_block` returned `None`. The old result still let the PR through.

## How they ran

1. `git archive` copied each commit into its own folder, and `PYTHONPATH` pointed at that copy. Importing `wfctl` from each copy confirmed which code ran.
2. The two earlier commits kept their own test setup. Only `tests/test_shared_state_folder.py` and `tests/test_old_shared_state.py` came from `d4422d3e`.
3. `tests/test_old_shared_state.py` imports `BRANCH_ID`, which the earlier setup doesn't have. The copies define a placeholder for it, and only C26 uses it.

The full output is in `late-test-replays/`.
