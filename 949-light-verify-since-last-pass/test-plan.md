# Test plan: A light verify picks tests from changes since its last pass

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | e22d10879d769698cf03fbed716e7c94a41ac763 |
| spec.md | 64a4a49e1659562cb977d9e992f90ff12734e41b |
| agreed-scope.md | e9f9518a506aa136235f5d400bd5228d21860d41 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/design/935-light-list-matches-test-names.md | 0b77df98b97babe9e2ade350f36e8b0a9d5d27e0 |
| docs/architecture/light-verify-between-review-rounds.md | f2306063e3703162636bdb6a71e999dc146e9f67 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters which tests
this repository's light run picks, so it commits a failing test before the
code. No exemption is claimed.

## Obligations

The terms are the ones `spec.md` defines: a usable pass is its counted pass, and a
declaration, a wider run, and a finished run mean what they mean there. A kept failure is
a test file that a finished light run saved as failing.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; issue #949, "The light run selects tests from what changed since the last clean, passing light run" | After a usable pass, the next run selects the tests for files changed since that run's commit, and no other tests when the declaration is `none` and nothing has failed | integration | planned | C1 |
| O2 | FR-001; issue #949, fallback case 1 | With no light run logged and no sign of an earlier one, the run selects the tests for every file changed since the branch left `main` | integration | planned | C2 |
| O3 | issue #949, fallback case 2 | After a failed light run, the run measures from `main` | integration | withdrawn (Q1 answered: replaced by O10) | — |
| O4 | issue #949, fallback case 3 | After a passing light run on a dirty tree, the run measures from `main` | integration | withdrawn (Q1 answered: replaced by O11) | — |
| O5 | issue #949, fallback case 4; Q1 answered (maintainer, session of 2026-12-26) | When the latest pass's commit isn't an ancestor of HEAD, the run measures from an older usable pass, or from `main` when there is none | integration | planned | C5, C25 |
| O6 | FR-002; issue #949, "A merge from `main` counts the files the merge brought in" | After a usable pass, merging `main` selects the tests for the files the merge brought in | integration | planned | C6 |
| O7 | issue #949, "A missing or unusable record can fall back to `main`"; Q1 answered (maintainer, session of 2026-12-26) | A pass that is inconclusive, lacks any one field the script reads, holds a field of the wrong type, names a commit git doesn't have, or ran a different command list is never the starting point | integration | planned | C7 |
| O8 | issue #949, "That's harmless if `wfctl verify --light` refuses to count a pass on a dirty tree, but that should be confirmed" | A light pass doesn't count while the tree has uncommitted changes | unit | reused | C8 |
| O9 | testing-policy.md, Rules | The test for the new selection fails before the code | integration | planned | C1, C6 |
| O10 | Q1 answered (maintainer, session of 2026-12-26) | After a usable pass and then a failed run, the run measures from that pass | integration | planned | C9 |
| O11 | Q1 answered (maintainer, session of 2026-12-26) | A pass on a dirty tree doesn't move the starting point past an older usable pass | integration | planned | C10 |
| O12 | Q2 answered (maintainer, session of 2026-12-26) | A test that failed because of another file still runs after the branch reverts the file that selected it | integration | planned | C11 |
| O13 | Q2 answered (maintainer, session of 2026-12-26) | A failure in a file merged from `main` stays selected in the next run, whether the run measures from a pass or from `main` | integration | planned | C12, C13 |
| O14 | FR-013; Q2 answered (maintainer, session of 2026-12-26); Q13 answered (maintainer, session of 2026-12-26) | While the event log is present and readable, every test file a finished light run saved as failing is selected by every later light run on the branch, whatever passes in between and whatever happens to the failing commit | integration | planned | C11, C14, C17, C26, C27, C28, C29, C34, C49, C50, C51 |
| O15 | FR-001; Q7 answered (maintainer, session of 2026-12-26) | A test that uncommitted edits break isn't skipped: the run selects the tests for changed and new files in the working tree | integration | planned | C15 |
| O16 | FR-005; Q4 answered (maintainer, session of 2026-12-26) | When `changed_tests.py` changed since the starting point, committed or not, the run is the whole suite | integration | planned | C16 |
| O17 | Q4 answered (maintainer, session of 2026-12-26) | When a failed run still to be covered lacks a field, holds a field of the wrong type, or names a commit git doesn't have, the run is the full suite | integration | withdrawn (Q9 answered: replaced by O14 and O27) | — |
| O18 | FR-015, item 1; Q4 answered (maintainer, session of 2026-12-26) | When a line in the event log can't be read, or one of this feature's lines has a missing or malformed field, the run is the whole suite until a whole-suite light run finishes or a full pass counts | integration | planned | C18, C59 |
| O19 | Q5 answered (maintainer, session of 2026-12-26) | A pass that selected no tests is told apart in the output, and can be the starting point, since every earlier failure is selected again anyway | integration | planned | C19 |
| O20 | Q7 answered (maintainer, session of 2026-12-26) | Every run that isn't the whole suite includes `tests/test_architecture_view.py` | integration | withdrawn (Q12 answered: replaced by O51) | — |
| O21 | FR-003; Q7 answered (maintainer, session of 2026-12-26) | A changed helper under `tests/` selects the test files that import it, directly or through another helper | integration | planned | C21 |
| O22 | FR-017; Q4 answered (maintainer, session of 2026-12-26) | The run prints the commit it measured from and why, and how many test files came from the changes, the declarations, the kept failures, and a wider run, apart from the list `--dry-run` prints | integration | planned | C22 |
| O23 | FR-019; Q6 answered (maintainer, session of 2026-12-26) | The `verify` list still runs every test, and never through `changed_tests.py` | unit | planned | C23 |
| O24 | Q2 answered (maintainer, session of 2026-12-26) | When a failed run still to be covered ran on a dirty tree, the run is the full suite, since the log doesn't say which files had uncommitted edits | integration | withdrawn (Q9 answered: replaced by O14, since the list names the tests) | — |
| O25 | TR-009 answered (maintainer, session of 2026-12-26) | A light run can pass while a new change breaks a test that only an earlier light run covered. Today's selection would repeat that test. In the replay, the chosen rules miss 6 of the 23 failed runs with known tests, 2 if uncommitted edits work as expected. Of the 11 failed runs with unknown tests, 8 could be misses. The full run before the PR covers it | integration | accepted risk (maintainer, session of 2026-12-26) | — |
| O26 | Q9 answered (maintainer, session of 2026-12-26); Q12 answered (maintainer, session of 2026-12-26) | The script saves a failing file as soon as its first test fails, so a run stopped partway keeps every failure it had reached | integration | withdrawn (FR-014: replaced by O52, since a stopped run repeats its whole selection) | — |
| O27 | FR-015, item 2; Q9 answered (maintainer, session of 2026-12-26) | When wfctl logged a failed light run whose tests failed, and no finished run names a failing file for it, the run is the whole suite | integration | planned | C31 |
| O28 | FR-015, item 3; Q9 answered (maintainer, session of 2026-12-26) | When the event log is missing or holds no light run although `verify-light.json` shows there was one, the run is the whole suite | integration | planned | C33 |
| O29 | Q9 answered (maintainer, session of 2026-12-26) | When a rebase, a squash, an amend, or a reset drops the commit of a pass, that pass is no longer the starting point, and no saved failure is lost | integration | planned | C29, C34 |
| O30 | Q9 answered (maintainer, session of 2026-12-26) | A saved failure whose test file no longer exists is skipped and named in the output of every run, and it runs again if the file comes back | integration | planned | C35 |
| O31 | Q9 answered (maintainer, session of 2026-12-26) | After a full-suite run that isn't a usable pass, the next run is the full suite | integration | withdrawn (Q12 answered: the files that failed are saved one by one, as O14 says) | — |
| O32 | Q9 answered (maintainer, session of 2026-12-26) | When two runs on one branch overlap because the worktree couldn't be locked, the failures of both are selected by the next run | integration | planned | C32 |
| O33 | FR-016; Q9 answered (maintainer, session of 2026-12-26) | When the run's result can't be saved, the script prints the failing files on stderr and exits 2 | integration | planned | C37 |
| O34 | FR-018; Q9 answered (maintainer, session of 2026-12-26) | `--dry-run` and `--base` save nothing, since neither one is a light run | integration | planned | C22 |
| O35 | SC-002, SC-003; Q11 answered (maintainer, session of 2026-12-26); Q12 answered (maintainer, session of 2026-12-26) | The benchmark in the design record's Verification section saves at least 40% weighted to all runs and 20% weighted to the better-logged runs, with four workers and this change together against today's script (`main` at bcf5da09), with a range across branches. Every group that got slower is reported | end-to-end | planned | C38 |
| O36 | SC-004, SC-005; Q11 answered (maintainer, session of 2026-12-26) | The benchmark counts missed failing tests and wrongly passing runs for all three scripts, each with the number they're out of. The new script drops no failure an earlier finished run saved, and any other miss goes to the maintainer | end-to-end | planned | C38 |
| O37 | FR-010; Q12 answered (maintainer, session of 2026-12-26) | The files named by every declaration since the starting point are selected as well as the tests for the changed files, even after a newer declaration replaces an older one | integration | planned | C39, C44 |
| O38 | FR-009; Q12 answered (maintainer, session of 2026-12-26) | With a change since the starting point and no declaration that counts, the run is wider and prints the command that saves one. A person running it with no agent gets the same result | integration | planned | C40 |
| O39 | FR-009; Q12 answered (maintainer, session of 2026-12-26) | A declaration of `none` selects the tests for the changed files and the kept failures, isn't a wider run, and is reported in the output | integration | planned | C41 |
| O40 | FR-008; Q12 answered (maintainer, session of 2026-12-26) | The declaration command refuses and saves nothing when a name isn't a test file in the current commit, when `none` comes with a name, or when the tree has uncommitted edits. Nothing it's given reaches pytest as an option | integration | planned | C42 |
| O41 | Edge Cases, deleted file; Q12 answered (maintainer, session of 2026-12-26) | A declared file that a later commit deleted is skipped and printed. One that a later commit renamed runs under its new name | integration | planned | C43 |
| O42 | FR-007; Q12 answered (maintainer, session of 2026-12-26) | A declaration counts only while its starting point and its code both still match | integration | planned | C44, C56, C58 |
| O43 | FR-009, FR-008; Q12 answered (maintainer, session of 2026-12-26) | With uncommitted edits, the run is wider, since no declaration can cover them | integration | planned | C45 |
| O44 | FR-011; Q12 answered (maintainer, session of 2026-12-26) | No declaration removes a test the changed files or the kept failures select | integration | planned | C41, C44 |
| O45 | Q12 answered (maintainer, session of 2026-12-26) | A test file that declares the repository files it reads is selected when one of them changes, and not otherwise. A declaration the script can't read fails the suite | integration | withdrawn (spec.md, Out of Scope: replaced by O51) | — |
| O46 | FR-013; FR-015, item 3; Q2 answered (maintainer, session of 2026-12-26); TR-017 | After the branch is renamed, the failures saved under its old name are still selected. When that log or git's reflog can't be read, the next light run is the whole suite | integration | planned | C47 |
| O47 | Q12 answered (maintainer, session of 2026-12-26) | A full `wfctl verify` that passes can be the starting point, by the same conditions as a light one | integration | planned | C48 |
| O48 | FR-009; Q12 answered (maintainer, session of 2026-12-26) | With nothing changed since the starting point, no declaration is needed and the run isn't wider | integration | planned | C41 |
| O49 | SC-007; Q12 answered (maintainer, session of 2026-12-26) | The added time and tokens of saving declarations are measured in ordinary work, along with how often agents save one | end-to-end | planned | C57 |
| O50 | SC-008; Q12 answered (maintainer, session of 2026-12-26) | After ten branches, the total cost of a branch is compared with earlier ones: agent time and tokens, light runs, full runs, and review rounds | end-to-end | planned | C53 |
| O51 | FR-004 | A changed module under `wfctl/` or a changed architecture view selects `tests/test_architecture_view.py`, and other changes don't | integration | planned | C54 |
| O52 | FR-012, FR-014; User Story 2, scenario 2 | When a run saved its selection and didn't finish, later runs repeat that selection until one of them finishes with all of it. Any failure the run did save is kept | integration | planned | C30, C55 |
| O53 | User Story 3, scenario 2 | A declaration saved after a documentation commit covers the code commit before it, and the command shows the files of both | integration | planned | C56 |
| O54 | FR-006 | Before it saves, the declaration command prints every file changed since the starting point and the tests already selected | integration | planned | C56 |
| O55 | User Story 4, scenarios 1 and 2 | When three files failed and the run's saved result can't be read in full, none of it is used and the next run is the whole suite. The files that run finds failing are kept, and later runs are small again | integration | planned | C59 |
| O56 | FR-016 | When the run's selection can't be saved, the script stops before any test and exits 2 | integration | planned | C61 |
| O57 | SC-001; Q20 answered (maintainer, session of 2026-12-27) | The trial reaches the minimum sample committed before its first counted run, and reports participation, the added tests, whether the thresholds are reachable with both, and one outcome: proceed, inconclusive, or stop. Only proceed returns the feature for an implementation decision, and it approves no code. Inconclusive returns the expected value and cost of more evidence | end-to-end | planned | C57 |
| O58 | SC-006 | The benchmark reports total time, median, and 95th percentile for all three scripts, and keeps observed participation apart from assumed participation | end-to-end | planned | C38 |
| O59 | FR-020 | The change starts no AI call and edits nothing under `wfctl/`. The second half is open, since Q18 prefers that wfctl stores the declaration | walkthrough | planned | C60 |
| O60 | SC-009 | The benchmark reports today's script against four workers, four workers against both, and today's script against both, and gives this change's own saving beside its cost | end-to-end | planned | C38 |

## Cases

Each "passes" and "fails" below is a real `wfctl verify --light` run in a scratch
repository. Unless a case says otherwise, a declaration of `none` is saved before each
run, so the run isn't wider.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the branch changes module A and passes, then changes module B, and only B's tests are selected | O1, O9 | yes |
| C2 | new: the branch changes modules A and B, its event log has no light run, and both modules' tests are selected | O2 | |
| C3 | withdrawn: replaced by C9 | — | |
| C4 | withdrawn: replaced by C10 | — | |
| C5 | new: the same steps as C1, but the only commit that passed is amended, and both modules' tests are selected | O5 | |
| C6 | new: after a pass, `main` gains a change to module B and the branch merges it, and B's tests are selected | O6, O9 | yes |
| C7 | new: the same steps as C1, once for each way the pass's log entry is unusable: inconclusive, each of `sha`, `dirty`, `inconclusive`, and `commands` removed in turn, each of those four given the wrong type, a commit git doesn't have, and a changed `verify_light` list. A's test is selected each time, with B's or in the full suite | O7 | |
| C8 | tests/test_verify_light_records.py::test_a_pass_at_head_on_a_dirty_tree_is_stale | O8 | |
| C9 | new: the branch changes A and passes, changes B and fails, then changes C, and the tests for B and C are selected and A's aren't | O10 | yes |
| C10 | new: the branch changes A and passes, changes B and passes with an untracked file in the tree, then changes C, and the tests for B and C are selected and A's aren't | O11 | yes |
| C11 | new: after a pass, the branch changes A and B, A's test fails because of B, and A is reverted. A's test is selected and fails again. A commit that fixes B passes, and a later unrelated commit still selects A's test | O12, O14 | yes |
| C12 | new: after a pass, the branch merges a change to B from `main` and B's test fails. An unrelated commit follows, and B's tests are still selected | O13 | yes |
| C13 | new: the same steps as C12, but the `verify_light` list changes after the failure, so no pass is usable, and B's tests are still selected | O13 | yes |
| C14 | new: two runs fail in a row on different files, and the next selects both files' tests. Once that run passes, a change to C selects C's tests and the two files that failed, and no others | O14 | yes |
| C15 | new: after a pass, module B is edited without a commit and a new test file is added, and both B's tests and the new file are selected | O15 | yes |
| C16 | new: `changed_tests.py` changes after a pass, and the full suite is selected. A second version leaves the change uncommitted | O16 | yes |
| C17 | new: after a pass, the branch changes A and B, A's test fails because of B, and A is reverted. The failed run's `verify` entry then loses each of `dirty`, `inconclusive`, `exit`, and `commands` in turn, or has each given the wrong type. A's test is still selected each time | O14 | yes |
| C18 | new: after a pass, the whole suite is selected when the event log gains a line cut in half, a line that isn't an object, or one of the script's own lines with a field missing or of the wrong type. A later usable light pass doesn't end it. Once a whole-suite light run finishes, a change to B selects only B's tests | O18 | yes |
| C19 | new: a branch changes module A and passes, then changes only `README.md`, and the run prints "no tests match the change" and passes. A change to B then selects only B's tests. In a second version, a run fails on A's test because of B, A is reverted, and `README.md` changes. A's test is still selected | O19 | yes |
| C20 | withdrawn: replaced by C46 | — | |
| C21 | new: a helper that one test file imports changes, and that test file is selected and the others aren't. One version for each form of import the tests use, and one where the test imports a second helper that imports the changed one | O21 | yes |
| C22 | new: `--dry-run` prints only the selection on stdout, and names the commit, the reason, and the count from each source on stderr, from a pass and from `main`. Neither `--dry-run` nor `--base` adds a line to the event log | O22, O34 | yes |
| C23 | new: the `verify` list in `wfctl.json` runs pytest with no test paths and doesn't name `changed_tests.py` | O23 | |
| C25 | new: the branch passes twice, the second commit is amended, and the run measures from the first pass | O5 | yes |
| C26 | new: after a pass, A and B are edited without a commit and A's test fails because of B. A's edit is discarded and B is committed, and A's test is still selected | O14 | yes |
| C27 | new: after a pass, one commit changes A and B and A's test fails because of B. The commit is amended to drop A, and A's test is still selected | O14 | yes |
| C28 | new: the same steps as C11 up to the revert, but the tree changes while the first failing run is under way, so wfctl logs it as inconclusive. A's test is still selected | O14 | yes |
| C29 | new: after a pass, the branch changes A and B, A's test fails because of B, and A is reverted. An uncommitted fix to B makes the next run pass, and the fix is discarded. A's test is still selected. In a second version, the fix is committed, passes on a clean tree, and is dropped with a reset | O14, O29 | yes |
| C30 | new: after a pass, the branch changes A and B, and the light run is killed after A's test fails and while a slower test is still running. A is reverted, and the next run selects everything the killed run had selected. Once that run finishes, a change to C selects only C's tests and the files that failed | O52 | yes |
| C31 | new: a failed run's result line is removed from the log along with its start line, and the whole suite is selected, because wfctl's own entry says the tests failed | O27 | yes |
| C32 | new: two runs overlap in a worktree that can't be locked, and each one fails on a different file. Both changes are reverted, and the next run selects both files. A third check starts a second run while the lock is held, and wfctl refuses it | O32 | yes |
| C33 | new: the event log is deleted after a failed run, and the whole suite is selected. In a second version, the log keeps its other lines and loses every light run, while `verify-light.json` stays | O28 | yes |
| C34 | new: the branch passes, changes A, and passes again. The next commit reverts A and changes B, and A's test fails because of B in a run whose declaration names it. The commits after the first pass are squashed, and A's test is still selected. A second version rebases the branch, so no pass is usable | O14, O29 | yes |
| C35 | new: two test files have failed, and one is deleted. Each later run selects the other, names the deleted one on stderr, and doesn't fail on the path. The file is restored after a usable pass, and it's selected again | O30 | yes |
| C36 | withdrawn: O31 is withdrawn, and C14 shows that each failing file is kept | — | |
| C37 | new: a test fails and the event log can't be written when the run ends. The script prints the file on stderr and exits 2, and the next run repeats the selection | O33 | yes |
| C38 | walkthrough: run the first part of the design record's "Before any PR step" on the finished code, with a saved log restored before every run, and report its results beside the replay's | O35, O36, O58, O60 | |
| C39 | new: after a pass, the branch changes A, and the declaration names C's test file, which no changed file selects. The tests for A and C are selected | O37 | yes |
| C40 | new: after a pass on A, the branch changes B with no declaration, and the tests for A and B are selected and the output has the command to run. A second version has only a commit message that says `Affected-tests: none`, and gives the same result | O38 | yes |
| C41 | new: after a pass on A, the branch changes B and declares `none`. Only B's tests are selected, and the output says the declaration named none. Running it again after it passes, with nothing changed, isn't a wider run | O39, O44, O48 | yes |
| C42 | new: the declaration command refuses each bad input and adds no line to the log: a file that doesn't exist, a path outside `tests/`, `../` in a path, a helper that isn't a test file, `-p some_plugin`, an empty value, `none` beside a real file, and any input while the tree has uncommitted edits | O40 | yes |
| C43 | new: a declaration names C's test file, and a later commit deletes it before any pass. The run skips it and prints its name. In a second version, the later commit renames it, and the new file is selected | O41 | yes |
| C44 | new: a declaration names C's test file and the run fails. The branch commits a fix and declares `none`, and C's test file is still selected. After a usable pass, it isn't, and a new change with no new declaration makes the run wider | O37, O42, O44 | yes |
| C45 | new: after a pass on A, a declaration is saved, and B is then edited without a commit. The tests for A and B are selected | O43 | yes |
| C46 | withdrawn: replaced by C54 | — | |
| C47 | new: after a pass, the branch changes A and B, A's test fails because of B, A is reverted, and B is stashed. The branch is renamed, `wfctl start` runs, and a light run passes. B is restored, and A's test is still selected. In a second version, the old log can't be read, and in a third, git can't read the reflog. The whole suite is selected each time, and once it finishes, the next run is small | O46 | yes |
| C48 | new: the branch changes A and a full `wfctl verify` passes, then it changes B, and only B's tests are selected. A full pass on a dirty tree isn't the starting point | O47 | yes |
| C49 | new: after a pass, A and B are edited without a commit and A's test fails because of B. A's edit is discarded, B is stashed, and a run passes on a clean tree. B is restored and committed, and A's test is still selected | O14 | yes |
| C50 | new: after a pass at commit 1, commit 2 changes A and B and A's test fails because of B, and commit 3 reverts A. The branch is reset to commit 1, a run passes, and the branch is reset back to commit 3. A's test is still selected | O14 | yes |
| C51 | new: A's test fails because of B, a fix to B passes on a clean tree, and a later commit undoes the fix. A's test is selected and fails | O14 | yes |
| C52 | withdrawn: replaced by C57, which observes ordinary work and needs no paired runs | — | |
| C53 | walkthrough: after ten branches have used the change, compare the cost of each branch, as the design record's "After ten branches have used it" says | O50 | |
| C54 | new: after a pass, a change to a module under `wfctl/` selects `tests/test_architecture_view.py`, and so does a change to an architecture view. A change to `README.md` doesn't | O51 | yes |
| C55 | new: a run is interrupted with Ctrl-C after one file fails. That file is kept for the branch, and the rest of the selection repeats once. In a second version, pytest crashes before any test reports | O52 | yes |
| C56 | new: after a pass, one commit changes module B and a second changes `README.md`. A declaration saved between them doesn't count, and the run is wider. One saved after both does count, and its output lists B and `README.md` | O42, O53, O54 | yes |
| C57 | walkthrough: run the trial in `trial-plan.md`, after the maintainer approves its PR and its live start | O49, O57 | |
| C58 | new: after a pass and a declaration, the last commit is amended with a code change, two commits are squashed with a code change, and a commit is cherry-picked from another branch, once each. The run is wider each time. When an amend changes only the message, or a squash leaves the code the same, the declaration still counts | O42 | yes |
| C59 | new: three test files fail in one run. Its result line is then cut short, or one of its three names becomes a number, once each. The whole suite is selected each time. That run fails on the same three files, and the next run selects them and not the whole suite | O18, O55 | yes |
| C60 | walkthrough: read the finished diff for a change under `wfctl/`, or a call to an AI service | O59 | |
| C61 | new: the event log can't be written when a light run starts. No test runs, and the script exits 2 | O56 | yes |

C2, C5, and C7 pass on the code before the change, since it always measures from
`main`. Each is shown to catch its own condition being removed, by taking that
condition out of the finished code and seeing the case fail. C24 isn't used.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C21: a helper can be imported in more than one form. Declarations are saved by a command, so no text is parsed |
| P2 silence reads as success | C18, C19, C30, C31, C33, C35, C37, C40, C61: an unreadable line, an empty selection, a killed run, a missing result, a missing log, a deleted test, a failed save, and a missing declaration each have their own outcome |
| P3 presence stands in for the condition | C7, C10, C44, C48, C56, C58: a logged pass that isn't usable isn't the starting point, and a declaration made for other code doesn't count |
| P4 two components disagree | C1, C7: a real `wfctl verify --light` run writes the log, so the test fails if the script looks elsewhere or reads a different field |
| P5 gate trusts an input the actor can change | C41, C42, C44: a declaration only adds tests. The light run isn't the gate for the PR, and C23 shows the full run doesn't use this script |
| P6 fallback inherits another's state | C5, C13, C34, C47: measuring from `main` never uses an unusable pass's commit, and still selects every kept failure |
| P7 shipped step can't be invoked | no: the command in `verify_light` doesn't change |
| P8 second host behaves like the first | C40: a host whose agent never saves a declaration gets the wider run |
| P9 install leaves state behind | no: nothing installs. The script adds lines only to the branch's own event log, which wfctl already keeps and cleans up |
| P10 hand-edited value crashes | C7, C17, C18, C59: a damaged entry, list, or line never crashes the run |
| P11 instructions contradict the code | C57: `AGENTS.md` gains the instruction and says what the light list runs, and the trial shows whether agents follow it |

## Escalations

None.

## Assumptions

- If someone deletes the branch's whole state folder and starts a new session, the new
  log has no sign of the earlier runs, so the run measures from `main` and says it
  found no earlier light run. `spec.md` lists this under what isn't guaranteed.
- If every line about a run is removed by hand, nothing shows the gap.
- A failure seen only in a full run isn't added to later light runs, as today.
- `--base` keeps working as it does today, and ignores the log.
- With no usable pass and no kept failure, a light run after a merge leaves out the files
  the merge brought in, as today.
- A test file that other test files import isn't a helper, so changing it selects only
  itself, as today.
- The script can't tell that a declaration leaves out a test, or that nobody thought about
  it.
- pytest's own record of failed tests names every failing file when a run ends or is
  interrupted with Ctrl-C, on one worker or several. A scratch check on 2026-12-26 showed
  this. A killed run leaves no record.
- Claude Code, Codex, and Bob Shell load `AGENTS.md`. Bob Shell's part comes from IBM's
  documentation and wasn't tried.
- wfctl's other log readers skip an event name they don't know. The full suite runs
  them.

The full run before the PR covers each gap above for any failure still in the code.

## Completion criteria

- C57 has met SC-001 before the rest of the code is written, or the maintainer has said to
  go on without it.
- Each case marked `yes` fails on the code before the change and passes after it.
- C2, C5, and C7 pass, and each one fails when its condition is removed.
- C8 and C23 pass.
- C38 has run on the finished code, and its results are recorded beside the replay's. If a
  threshold in O35 is missed, verification quality gets worse, or the low end of the 90%
  range across branches is below zero, the work stops for the maintainer before any PR
  step.
- C53 runs after the merge, so it doesn't hold the PR.
- Nobody changes a threshold or leaves out a result without a written reason and the
  maintainer's agreement.

## Assessment

Verdict: gaps

- TR-016 (BLOCKER) A clean pass on code that lacks the failing change clears the failure, so it's lost when that change comes back.
- TR-017 (MAJOR) Renaming the branch starts a new log, and earlier failures are left in the old one.
- TR-018 (BLOCKER) C38 doesn't reset the event log between runs or say how each script is installed, so its savings can be wrong in either direction.
- TR-019 (MAJOR) C38's workloads overlap and use two branches each, so the weighted saving in O35 may not support a decision.
- TR-020 (MAJOR) C38 can report no misses without having many failures to miss.
- TR-021 (MAJOR) C7 doesn't try a pass whose list is missing or names another commit.
- TR-022 (MAJOR) The no-spec reason doesn't cover the saved lists, and Q10 isn't under Escalations. Decides: maintainer.
- TR-023 (MINOR) O22 leaves out the repeated-test count, and C32 doesn't say A is reverted.

Reviewed: test-plan.md (planned part) a45b1b8fbf0027ed365b7cbcca358eec718f7d85 on 2026-12-26T11:04Z

## Open clarifications

- TR-001 answered: maintainer: measure from the branch's most recent usable pass, and use `main` only when there is none. A known failure must never silently disappear, including one merged from `main` (session of 2026-12-26)
- Q1 answered: maintainer: use the most recent valid, clean, passing light run on the branch whose commit is an ancestor of HEAD. A failed, dirty, or inconclusive run doesn't move the starting point. `main` is the last resort (session of 2026-12-26)
- Q2 answered: maintainer: a known failure must never silently disappear because the next selection has fewer tests, including a failure in files merged from `main` (session of 2026-12-26)
- Q3 answered: maintainer: no observed increase in runs that wrongly pass compared with today, and any loss is counted and brought to the maintainer (session of 2026-12-26)
- Q4 answered: maintainer: handle missing, damaged, incomplete, and incompatible records, and changes to the verification settings and the selection rules, and say when `main` is enough and when a wider run is needed (session of 2026-12-26)
- Q5 answered: maintainer: tell a run that selected no tests from one that ran tests, and set when an empty selection can move the starting point (session of 2026-12-26)
- Q6 answered: maintainer: the full run before the PR doesn't change (session of 2026-12-26)
- Q7 How O15, O20, and O21 meet Q3 is the agent's proposal: counting uncommitted edits, always running the architecture test, and running the tests that import a changed helper. Asked in the session of 2026-12-26. Decides: maintainer
- Q7 answered: maintainer: yes, #949 includes all three: test uncommitted edits, always run the architecture test, and run the tests that use a changed test helper (session of 2026-12-26)
- TR-008 answered: maintainer: yes, as Q7 says (session of 2026-12-26)
- TR-009 answered: maintainer: yes, a light run may miss a new break in something an earlier light run covered, and the full run before the PR catches it (session of 2026-12-26)
- Q9 How a light run keeps track of tests an earlier run left unresolved. Asked in the session of 2026-12-26. Decides: maintainer
- Q9 answered: maintainer: record the tests each run selects when it runs, in wfctl's existing evidence. Interrupted runs, missing or damaged records, history rewrites, deleted tests, concurrent runs, and full-suite selections must not silently discard an unresolved test (session of 2026-12-26)
- Q10 The design passes say a change that adds state between runs needs a spec, and the saved lists are that. `exceptions/spec.md` was written before them. The question is whether #949 stays on the no-spec route. Not asked yet. Decides: maintainer
- Q11 How the change shows it delivers the replay's savings. Asked in the session of 2026-12-26. Decides: maintainer
- Q11 answered: maintainer: measure the old and new scripts on the same workloads after the code is written, and report the results beside the estimates. If savings fall below 40% overall or 20% in the better-logged runs, quality gets worse, or the evidence is too thin, the maintainer decides before any PR step (session of 2026-12-26)
- Q10 answered: maintainer: follow the existing specification requirements for a change that introduces persistent state. The design passes ask for a spec there, so #949 gets one before any code, and this plan is rebuilt on the spec route (session of 2026-12-26)
- Q12 Whether to add the implementing agent's own tests to the light run. Asked in the session of 2026-12-26. Decides: maintainer
- Q12 answered: maintainer: yes. The agent may add tests and never silently reduce or bypass the required ones. Define how it names them and the simplest reliable fallback, prefer a general rule over the architecture test's exception, and measure the added time and tokens (session of 2026-12-26)
- Q13 Whether a failure is kept for the branch or until it passes. Asked in the session of 2026-12-26. Decides: maintainer
- Q13 answered: maintainer: compare both against the stash, restore, reset, squash, and rewrite histories, and say what evidence removes a failure. The design record compares them and keeps a failure for the branch, which the maintainer sees when they accept the record (session of 2026-12-26)
- TR-022 answered: maintainer: as Q10 says (session of 2026-12-26)
- Q14 Whether a missing or invalid declaration makes the run wider, whether this stays in this repository, and whether to write the spec. Asked in the session of 2026-12-26. Decides: maintainer
- Q14 answered: maintainer: yes to all three. A declaration has to cover the whole change set, retention can't be called unconditional, both thresholds stay, and the simplest design that meets the requirements is preferred (session of 2026-12-26)
- Q15 Which script the 40% and 20% are measured against, now that the whole suite runs on four workers. The plan uses the script in use when the work starts, which is the stricter reading. Asked in the session of 2026-12-26. Decides: maintainer
- Q15 answered: maintainer: today's script under comparable conditions, with three comparisons: today against four workers, four workers against both, and today against both. The 40% and 20% stay for the original goal, and this change's own benefit is reported apart (session of 2026-12-26)
- Q16 Whether long light runs move to four workers first, as a separate change, and whether that saving counts toward the thresholds. Until it's answered, it doesn't count. Asked in the session of 2026-12-26. Decides: maintainer
- Q16 answered: maintainer: yes, as a separate issue and delivery (#1402). The 40% and 20% don't apply to it on its own (session of 2026-12-26)
- Q17 Whether to run the trial in C57. Asked in the session of 2026-12-26. Decides: maintainer
- Q17 answered: maintainer: prepare it. Opening its PR and starting it live need separate approval, and the form of the list has to be settled first (session of 2026-12-26)
- Q18 Whether the declaration is saved instead of written in the commit message. Asked in the session of 2026-12-26. Decides: maintainer
- Q18 answered: maintainer: evaluate letting wfctl store it, and don't build it yet. `managed-selection.md` holds the evaluation (session of 2026-12-26)
- Q13 confirmed: maintainer: a failure is kept for the branch's lifetime. O46 and C47 now keep one through a rename (session of 2026-12-26)
- Q19 Which form of the list the trial uses. `trial-plan.md` recommends a saved list. Asked in the session of 2026-12-26. Decides: maintainer
- Q19 answered: maintainer: a saved list, using the mechanism we'd realistically adopt. Writing and testing the script is approved. Its PR and live start aren't (session of 2026-12-26)
- Q20 Whether SC-001 and O57 still ask for at least 100 light runs, since the $5 ceiling ends the trial at about 30. Asked in the session of 2026-12-27. Decides: maintainer
- Q20 answered: maintainer: use the trial's minimum sample and a proceed verdict. The budget must not set the confidence, proceed only returns the feature for a decision, and the performance and quality requirements stay (session of 2026-12-27)

## Implementation

Pending: deferred by the maintainer on 2026-12-26 until #1402 and the trial have reported.
