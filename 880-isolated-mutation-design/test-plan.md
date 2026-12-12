# Test plan: Isolated fault and probe runs

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 18f544e7458b029a8b2f7316390fe86ace47752d |
| spec.md | 087507c059b9dc0166ec35cff48d5ffa2b6cbe40 |
| plan.md | 1e657f6bf3b8c96773ea24c130017363e8da93c4 |
| research.md | 07a7f57fdd16d0ec98187ae3c08b3adb4b799680 |
| data-model.md | ea3fffeb5dcf1d0fb9fae06ac759f0cdbd69c6c7 |
| quickstart.md | 49d7efd42e6848a0ceb13e0c1b19a0df9b443ef7 |
| contracts/cli.md | e517357a633c1adda6de53ddbeef8b95ffac7d97 |
| issue #880 | 1052ebc9c2f1d5dde03b93814239176a907cb032 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/fault-outcome-from-test-report.md | 044ac6fbc2e643daaa01a050147ed69a00ed9bd6 |
| docs/architecture/design/880-fault-copy-is-shared-clone.md | 73b0c3f357e498dcf477335d6619eb7dbd4d5591 |
| docs/architecture/review-commands-from-trunk.md | 77b7d956c380586da3628c528124d538660d62aa |
| docs/architecture/wfctl-runs-the-verification.md | 737e16e5908bbf17a961af5a8099e731a9707f8e |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each new case for that behavior commits its failing test before the code that
makes it pass, and every command in `wfctl.json`'s `verify` list passes. No
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-005, US1 scenario 1, clarification 1; issue #880 acceptance; fault-outcome-from-test-report, Outcomes 1 | A fault that makes a baseline-passing test report a failure is recorded `killed`, naming the failing tests, even when other tests report errors | integration | planned | C1, C26 |
| O2 | FR-005, US1 scenario 2; issue #880 acceptance; fault-outcome-from-test-report, Outcomes 2 | A fault under which every baseline-passing test still passes is recorded `survived`, and the line says a reviewer decides what it means | integration | planned | C2 |
| O3 | FR-005, US1 scenario 3; issue #880 acceptance ("a failed setup is not counted as a killed mutant"); fault-outcome-from-test-report, Outcomes 3 | A fault whose run writes no report, or a report with errors and no failure, is recorded `invalid`, never `killed` | integration | planned | C3, C4 |
| O4 | FR-006, US1 scenario 4; issue #880 ("unchanged tests"); design.md level 1, F4 | A fault patch that changes a path matching the declared test patterns is recorded `invalid` and not run | unit | planned | C5, C6 |
| O5 | fault-outcome-from-test-report, Outcomes 3 | A patch that doesn't apply to the commit is recorded `invalid` | integration | planned | C7 |
| O6 | FR-004, US1 scenario 5; fault-outcome-from-test-report, Outcomes 4; design.md level 1, F5 | When the selected tests fail without the fault, every fault in the batch is recorded `inconclusive` and none is run | integration | planned | C8 |
| O7 | FR-007, US2 scenario 3; issue #880 ("resource limits"); fault-outcome-from-test-report, Outcomes 4 | A run past the declared timeout is stopped, with its process group, and recorded `inconclusive`; the limit applies to each run, and a baseline that times out makes the whole batch `inconclusive` (clarification 2) | integration | planned | C9, C27 |
| O8 | FR-008, FR-009, FR-010, US2 scenarios 1 and 2; issue #880 ("a session interruption does not publish false success"); design.md level 1, F8 | A run killed between applying the fault and writing the record leaves no `killed` or `survived` record, `wfctl fault list` shows it `inconclusive`, and the next run deletes the leftover copy | integration | planned | C10 |
| O9 | FR-001, FR-010, US1 scenario 6, SC-002; issue #880 ("source and tests in the production worktree remain unchanged, cleanup succeeds"); 880-fault-copy-is-shared-clone, Verification | After a batch, including one with an invalid and a timed-out fault, `git status --porcelain` and `git worktree list` in the production worktree are unchanged, and the copy is gone | integration | planned | C11, C10 |
| O10 | FR-011, SC-005; issue #880 ("evidence names its revision"); fault-outcome-from-test-report, Consequences | Each record in the branch's state directory names the commit, the patch's hash, the test selection, the command, and the outcome, and `wfctl store specs` doesn't pick it up | unit | planned | C12 |
| O11 | FR-002, clarification 3 | `wfctl fault run` refuses a worktree with uncommitted changes to tracked files, staged or not, before making a copy; an untracked file doesn't block the run | integration | planned | C13, C28 |
| O12 | FR-003; review-commands-from-trunk; fault-outcome-from-test-report, Consequences | The `faults` key is read from the trunk's `wfctl.json`; a branch that changes it runs the trunk's command, and a trunk with no key refuses | integration | planned | C14, C15 |
| O13 | FR-009, US2 scenario 4 | A second run on the same branch while one holds the lock is refused, naming the process ID and start time | integration | planned | C16 |
| O14 | FR-013, US3 | A probe records `passed`, `failed`, `invalid`, or `inconclusive`; a probe patch that changes a source path is `invalid`; a `failed` probe is described as a candidate finding, not a confirmed defect | integration | planned | C17, C18 |
| O15 | FR-012, US4 | `wfctl fault list` marks a record whose commit isn't `HEAD` as an older commit and keeps it | unit | planned | C19 |
| O16 | FR-015; issue #880 ("no new mandatory gate"); fault-outcome-from-test-report, Consequences | No pipeline step, gate, or `wfctl status` output changes when fault records exist | unit | planned | C20 |
| O17 | SC-001, SC-004; issue #880 acceptance | On wfctl's own code, an injected fault is killed by unchanged tests, a survivor reveals a gap, a setup failure isn't counted as killed, and the run's cost and limits are recorded | walkthrough | planned | C21 |
| O18 | FR-016 | `wfctl check config` reports a malformed `faults` key (wrong type, missing `{report}` placeholder, no test patterns, a non-positive timeout) as a finding, and `fault run` refuses with the same message instead of crashing | unit | planned | C22 |
| O19 | FR-005, spec edge cases | A malformed or truncated JUnit report is recorded `inconclusive`, never `killed` or `survived` | unit | planned | C23, C47 |
| O20 | FR-017 | `docs/reference.md` documents the three commands and the `faults` key, and the commands it names run as written on an installed tree | walkthrough | planned | C24 |
| O21 | FR-014 | No `fault` command takes an outcome or an equivalence judgment from its caller, and no record is ever written as `equivalent` | unit | planned | C25 |
| O22 | research R10; 880-fault-copy-is-shared-clone, Decision | Between faults the copy returns to the commit: no tracked change, no file the patch created (ignored or not), and the baseline's ignored environment kept | integration | planned | C29 |
| O23 | research R2; FR-005 | Each run reads only a report it wrote itself, so a fault that writes none can't be read against the baseline's report | integration | planned | C30 |
| O24 | research R5; FR-007, FR-008 | Stopping wfctl by signal stops the test command's process group, and after a hard kill the next run stops it before touching the copy | integration | planned | C31, C32 |
| O25 | research R11; SC-005, FR-011 | The record keeps the patch's bytes, so the fault reruns from the state directory alone | integration | planned | C33 |
| O26 | research R6; FR-009 | A run is live exactly while it holds the flock, and only the run holding it cleans up leftover content | integration | planned | C34 |
| O27 | research R7; contracts/cli.md refusals; R3 rule 1; R12 | The branch-differs warning, the missing-trunk and unreadable-trunk refusals, the unreadable-patch refusal, a missing report with exit 0, and a probe's `invalid` and `inconclusive` outcomes each behave as the contract states | integration | planned | C35, C36, C37, C38, C39 |
| O28 | research R3 | A test's ID is `<classname>::<name>` as the report gives it, with the stated fallbacks | unit | planned | C40 |
| O29 | research R4 | A fault that changes a file the test patterns list as configuration is `invalid` | unit | planned | C41 |
| O30 | research R5, R6; FR-009, US2 scenario 1 | A run stopped by a signal records `inconclusive` for every reserved ID before it exits, and no ID is reused | integration | planned | C31 |
| O31 | research R5 | A leftover child group is killed only if its leader's start time matches the lock | integration | planned | C34 |
| O32 | research R10 | No fault runs against a cached build of an earlier version of a file | integration | planned | C42, C44 |
| O34 | research R6; FR-011, SC-005, US2 scenario 1 | An `inconclusive` record written after a hard kill has every record field, so `fault list` reads it back | integration | planned | C10, C32 |
| O35 | research R5, R6 | A reservation or a leftover process group is never lost: a parse failure warns, numbers stay reserved by their patch files, and an unconfirmed group is checked again by every later run | integration | planned | C34 |
| O36 | research R6 | A closed terminal or a failed record write during a signal never loses a reserved ID | integration | planned | C45 |
| O37 | research R5, R12; FR-013 | A probe stopped by a signal records `inconclusive` and cleans up like a fault run | integration | planned | C46 |
| O33 | research R12 | A probe's outcome follows the probe rules, and a probe where no test passed is never `passed` | unit | planned | C43 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: fixture repo whose test command writes JUnit from the source; a fault that breaks an asserted value records `killed` with the failing test names | O1 | yes |
| C2 | new: same fixture; a fault in a branch no test reads records `survived`, and the line names a reviewer as the one who decides | O2 | yes |
| C3 | new: a fault that makes the test command exit nonzero with no report records `invalid` | O3 | yes |
| C4 | new: a fault whose report has `errors="1" failures="0"` records `invalid` | O3 | yes |
| C5 | new: a patch changing `tests/test_x.py` records `invalid` without running the command | O4 | yes |
| C6 | new: boundary and alternate forms of the test-path rule: a rename into the test directory, a new test file, `./`-prefixed and `a/` `b/`-prefixed diff paths all count as test changes, and `testsuite_helper.py` outside the patterns doesn't | O4 | yes |
| C7 | new: a patch with a context line the commit doesn't have records `invalid` | O5 | yes |
| C8 | new: a fixture whose selected test fails at the commit records every fault in the batch `inconclusive`, and the fault command never ran | O6 | yes |
| C9 | new: a test command that sleeps past a 1s timeout and spawns a child is stopped, the child is gone, and the record is `inconclusive` | O7 | yes |
| C10 | new: SIGKILL `wfctl fault run` after the fault is applied; no outcome record exists, `fault list` reports the fault interrupted, and the next run writes a complete `inconclusive` record for it that `fault list` reads back, then deletes the leftover copy | O8, O9, O34 | yes |
| C11 | new: snapshot `git status --porcelain` and `git worktree list` before and after a batch of killed, invalid, and timed-out faults; both are unchanged and the copy directory is gone | O9 | yes |
| C12 | new: a record's fields match the commit, the patch's sha256, the selection, the command, and the outcome, and the record's path is under the branch's state directory | O10 | yes |
| C13 | new: a modified tracked file makes `fault run` exit 1 with the uncommitted-changes message, and no copy is made | O11 | yes |
| C14 | new: the branch's `wfctl.json` sets a different `faults.command`; the run uses the trunk's command | O12 | yes |
| C15 | new: a trunk with no `faults` key makes `fault run` refuse with the message naming the trunk | O12 | yes |
| C16 | new: while a run holds the flock, a second run waits up to 2 seconds and then exits 1 naming the holder's process ID; once the holder exits, a run starts even though content is left in the file; `fault list` holding the lock for a moment doesn't make a starting run refuse | O13, O8 | yes |
| C17 | new: a probe adding a passing test records `passed`, and one adding a failing test records `failed` with the candidate-finding line | O14 | yes |
| C18 | new: a probe patch that changes a source path records `invalid` | O14 | yes |
| C19 | new: `fault list` after `HEAD` moves shows the older record with its commit and the older-commit marker | O15 | yes |
| C20 | tests/test_pipeline_payload_snapshot.py and the `wfctl status --json` snapshot, rerun with fault records present in the state directory, unchanged | O16 | |
| C21 | walkthrough: in the scratch fixture research R9 describes, run a batch on wfctl against a recent change: one fault the tests catch, one the #871 families suggest that survives, one syntax error, and one mutmut mutant replayed through `mutmut apply` and `git diff` (research R8); record the outcomes, timings, and limits in the PR | O17 | |
| C22 | new: `check config` findings for each malformed `faults` shape, and the same message from `fault run` | O18 | yes |
| C23 | new: a truncated JUnit file and one with no `testcase` elements record `inconclusive` | O19 | yes |
| C24 | walkthrough: `uv run wfctl install-skills`, then follow `docs/reference.md`'s fault section command by command in the scratch fixture research R9 describes | O20 | |
| C25 | new: `fault run --help` and `fault probe --help` list no option that sets an outcome, and `fault list` reports a record whose outcome is `equivalent` as unreadable rather than showing it | O21 | yes |
| C26 | new: a fault whose report has one failure and one error among baseline-passing tests records `killed` | O1 | yes |
| C27 | new: a baseline that runs past the timeout records every fault in the batch `inconclusive`, and no fault command runs | O7 | yes |
| C28 | new: a staged change to a tracked file refuses the run, and an untracked patch file in the worktree doesn't | O11 | yes |
| C29 | new: in a batch of two, the first patch adds a tracked file, an untracked file, and a file `.gitignore` matches; before the second fault runs, the copy has no change against the commit and none of the three files, and the fixture's ignored environment directory is still there | O22 | yes |
| C30 | new: a passing baseline, then a fault whose command exits nonzero and writes no report, records `invalid`, never `survived` | O23 | yes |
| C31 | new: send SIGTERM to `wfctl fault run` on a batch of two while the first fault's test command and a child are running; both are gone when wfctl exits with 143, both reserved IDs have `inconclusive` records, `fault list` shows both, and the next run numbers its fault F3 | O24, O30 | yes |
| C32 | new: SIGKILL `wfctl fault run` while its test command runs; the command's group is still alive, and the next run kills it, writes `inconclusive` for the reserved IDs, and deletes the leftover copy, in that order | O24, O8 | yes |
| C33 | new: a record's `patch_file` holds the patch's bytes with the recorded sha256 after the original patch file is deleted, and `fault run <state-dir>/faults/F1.patch` on the same commit records the same outcome | O25 | yes |
| C34 | new: leftover content whose `child_started` doesn't match the live process with that group ID leaves that process running with no message; leftover content whose leader has exited while the group lives prints the `⚠` line, keeps the copy, and lists the group in `orphans` until a later run finds it gone; unparseable leftover content prints its `⚠` line and the next ID still skips every `F<n>.patch` | O26, O31, O35 | yes |
| C35 | new: the branch's `faults.command` differs from the trunk's; the run prints the `⚠` line naming both and runs the trunk's | O27 | yes |
| C36 | new: a fixture with no resolvable trunk refuses with the trunk message, and one whose trunk `wfctl.json` isn't valid JSON refuses naming the file and the ref | O27 | yes |
| C37 | new: a patch path that doesn't exist refuses before a copy is made | O27 | yes |
| C38 | new: a run that exits 0 and writes no report classifies `inconclusive` | O27 | yes |
| C39 | new: a probe whose run writes no report with a nonzero exit records `invalid`, and one that times out records `inconclusive` | O27, O14 | yes |
| C40 | new: test IDs from a report are `<classname>::<name>`, fall back to `file`, then to `name` alone | O28 | yes |
| C41 | new: with `pyproject.toml` in the test patterns, a fault that changes it records `invalid` without running | O29 | yes |
| C42 | new: fault 1 makes a same-size change to `mod.py` that the tests catch, and fault 2 makes a no-op change to `other.py`, both within one second; fault 2 records `survived`, and every touched file's mtime is greater than any it had before | O32 | yes |
| C44 | new: the fixture command rebuilds an output file only when its source is newer, as `make` does; after a baseline build, a fault applied in the same second is still rebuilt and recorded `killed`, and the next fault, in another file, records `survived` | O32 | yes |
| C45 | new: send SIGHUP to `wfctl fault run` with its stdout closed; the reserved IDs still get `inconclusive` records; and when writing one record fails, the lock's content is left for the next run, which records the ID | O36 | yes |
| C46 | new: send SIGTERM to `wfctl fault probe` while its test command runs; the probe records `inconclusive`, and the copy and the command's group are gone | O37 | yes |
| C47 | new: the classification of an unreadable report through the command: a truncated report and one with no `testcase` elements record `inconclusive` | O19 | yes |
| C43 | new: the probe rules: a report with no passing test, because none ran or all skipped, is `inconclusive`; a test that errors with none failing is `invalid`; any failure is `failed`; otherwise `passed` | O33 | yes |

The plan's module split (`plan.md`, Structure Decision) sets each case's level:

1. C3, C4, C5, C6, C23, C26, C38, C40, C41, and C43 run against `_junit.py`
   and `_fault_outcome.py` directly, with no subprocess, since both modules are
   pure. C3, C26, C38, and C39 also run once through the command in
   `tests/test_fault_run.py`.
2. Every other `new` case runs `wfctl fault` against the fixture repository
   built by `tests/fault_fixture.py`, through typer's `CliRunner`, or through a
   subprocess where the case signals or kills a process (C9, C10, C27, C31,
   C32, C34, C45, C46). C47 runs C23's reports through the command.
3. C14, C15, C35, and C36 reuse the trunk-config fixture pattern of
   `tests/test_review_cli.py`, which sets up an `origin` whose `main` carries a
   `wfctl.json`.
4. C42's fixture command imports the fixture's module with Python, so
   CPython writes `__pycache__` in the copy. That's the one case where the
   command isn't a script reading source as text, since the case exists to
   catch a cached build.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C6: the test-path rule against renames, prefixed diff paths, and a near-miss name |
| P2 silence reads as success | C3, C10, C23, C30, C38: no report, an interrupted run, an empty report, and a stale baseline report never read as killed or survived |
| P3 presence or a count stands in for the condition | C3, C4: a nonzero exit and a report that exists don't stand in for a test failure |
| P4 two components compute the same fact and disagree | C11: the copy never appears in `git worktree list`, so the guard, workmux, and `doctor` keep the same worktree list as before; C10: `fault run` and `fault list` agree on an interrupted run |
| P5 a gate trusts an input the actor can change | C14: the command comes from the trunk, not the branch the agent edits |
| P6 a fallback inherits state that belongs to something else | C10: a leftover copy from an earlier run is deleted, never reused for a new commit |
| P7 a shipped step can't be invoked by the agent told to run it | C24: the documented commands run as written on an installed tree, and the guard doesn't refuse them |
| P8 a second host or shell behaves like the first | no: the commands run through Python's `subprocess` with no shell expansion, and wfctl's CI runs on Linux only; process group handling is POSIX, which the assumptions record |
| P9 state left behind across runs | C10, C16, C29, C32, C34: a leftover copy, a stale lock, a leftover test process, and one fault's files are cleaned before the next run or fault |
| P10 a wrong value crashes code that promises not to | C22, C23: a malformed `faults` key and a malformed report produce a message or `inconclusive`, not a traceback |
| P11 instructions contradict the environment | C24: the reference section is followed on an installed tree |

## Escalations

None. Every outcome the obligations state comes from the issue, `design.md`,
or a record on this branch.

## Assumptions

- wfctl's supported hosts are POSIX, so a run can be stopped by killing its
  process group. If Windows support is added, C9 needs a second form.
- pytest reports an exception raised in a test body as a failure and one
  raised in a fixture as an error, as its JUnit writer documents. C4 relies on
  that split, and C21 checks it on wfctl's suite.
- The fixture repository's test command can be a short Python script that
  writes JUnit XML, so the integration cases don't need pytest inside the copy
  and stay fast.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` under `Fails before`
  was seen failing before its code.
- C21's outcomes, timings, and limits are written into the PR body.
- `wfctl verify` passes in full once before the PR.

## Assessment

Verdict: gaps

- PR-021: C42 checks each touched file's mtime against its own earlier mtimes, not against the baseline's build outputs, so it can't show that a newer-than build tool such as `make` or `cargo` skips rebuilding a fault when the clock lags the wall clock.
- PR-022: C32 checks the next run writes `inconclusive` records after a hard kill, not that `fault list` reads them back or that they carry the selection and patch hash FR-011 requires.
- PR-023: C31 covers SIGTERM with stdout open; no case shows reserved IDs keep their records when the handler hits an error, such as a print to a closed terminal on SIGHUP.
- PR-024: C34 expects the `⚠` line when `child_started` doesn't match, which R5 doesn't print, and no case covers a group whose leader has exited while a child keeps running.
- PR-025: C16 still describes a PID-based lock that refuses on content naming a live process, which the flock design doesn't do, and C10 doesn't name SIGKILL, the only signal under which no record exists.

Reviewed: plan.md 1e657f6bf3b8c96773ea24c130017363e8da93c4 on 2026-12-06T19:42Z

## Open clarifications

None.

## Implementation

Each story committed its failing tests before the code that makes them pass.
The failing commits ran against stubs, so every failure is an assertion on
output, a record, or an exit code, not a missing name.

| Story | Failing tests | Code | What failed |
| --- | --- | --- | --- |
| Phase 2 | 75f0fde0 | 77ee34fb, d22f9310 | C22, C40, C43, C6, C23 at the unit level: the stubs returned nothing, so each assertion on an outcome, an ID, or a message failed |
| US1 | 0407a056 | 3c327ad9, 38ffccee | C1 - C8, C12 - C15, C26, C28 - C30, C33, C35 - C38, C41, C42, C44, C47: the stub command printed nothing and wrote no record |
| US4 | 50f67ba7 | b5a5f17b | C19, C25's listing half, and the interrupted and unreadable listings: the stub listed nothing |
| US2 | 23b08826 | 6edf379d | C9, C10, C27, C31, C32, C34's exited-leader and unreadable-content cases, and both C45 cases: 8 of 12 failed |
| US3 | 2a17d0d0 | 69f662f8 | C17, C18, C39, C46: all 6 failed on output, or on the test command never starting |

These cases couldn't fail before their code, and are recorded as such:

1. C11, since the snapshot is unchanged whether or not a copy is used.
2. C16, all three cases, since a single run already took the flock before
   US2, so the refusal, the start after the holder exits, and the start
   through a `fault list` hold already behaved as planned.
3. C20, since no step reads the fault records.
4. C25's `--help` half, since the stub's options were already the final ones.
5. C34's mismatched-start case, since code before US2 never killed a
   leftover group, so the process was left alive either way.
6. The US4 empty listing, since the stub printed nothing too.

Three cases were added after their code, from evidence the change produced:

1. `test_a_doctype_with_no_entity_is_refused_too` (82f23d9a). In C21, a
   fault dropping the DOCTYPE check survived every selected test, because the
   only DOCTYPE test also declared an entity. The kept patch, rerun at
   82f23d9, is `killed` by the new test alone.
2. `test_a_fault_that_moves_a_test_out_of_the_test_paths_is_invalid`
   (6b8c57f4). Implementation replaced research R4's `git apply --numstat`
   with a temporary index, after checking that `--numstat` lists only a
   rename's new path. Nothing ran a rename end to end. research.md R4 and R10
   now describe the temporary index, which is why its Inputs row changed. No
   obligation changed, since C6 already required a rename to count as a test
   change.
3. `test_a_baseline_with_no_usable_report_makes_the_batch_inconclusive`
   (cf6e7d68), from the gap analysis below. Two faults removing each
   baseline branch were `killed` by its new case alone.

### Gap analysis

Branch coverage over the four new modules, from the four fault test files:
`_fault_outcome.py` and `_junit.py` 100%, `_faults.py` 91%, and
`_fault_copy.py` 90%. The baseline branches were the only uncovered lines
that carry a decision, and case 3 above covers them. The rest are accepted:

1. A git command failing in the copy (`clone`, `checkout`, `read-tree`,
   `apply --cached`, `diff`, `clean`), which no fixture can cause without
   faking git.
2. A test command that can't start (exit 127), `ps` failing, `killpg`
   refused, and `pkg_version` missing, each an OS condition a test would
   have to fake.
3. Defensive record checks in `fault list` for a wrong `kind` or a wrong
   field type, and a probe patch that lists paths but then doesn't apply.

### Walkthroughs

C24 ran in the scratch fixture research R9 describes: a bare origin holding
the branch's base with the `faults` key added to `main`, and a clone of the
branch. `uv run wfctl check config` first reported `/plan-walkthrough` as not
installed, then passed after `uv run wfctl install-skills --yes`. Each command
in the reference section ran as written: `fault run` on a hand-written patch,
`fault list`, `fault probe` on a patch adding one test (`passed`), the mutmut
replay, and the rerun of a kept patch from the state directory. The first
hand-written fault, negating `if mode is not None` in `write_atomic`, was
`invalid`, since `tests/conftest.py` calls `write_atomic` while it loads. The
reference doesn't name that fault, so no doc change followed.

C21 ran one batch of 5 faults at 82f23d9 against `tests/test_io.py`,
`tests/test_fault_outcome.py`, and `tests/test_junit.py` (49 tests):

1. `os.chmod` dropped from `write_atomic`: `killed`, 4 tests.
2. P2, a report with no `testcase` read as an empty run: `killed`, 1 test.
3. A syntax error in `_junit.py`: `invalid`, 2 tests reported errors.
4. mutmut 3.10.0's `x_write_atomic__mutmut_7`, `suffix=".tmp"` to
   `suffix=None`, replayed through `mutmut apply` and `git diff`: `survived`.
   Nothing in wfctl reads the temporary file's suffix, so this reviewer reads
   it as an equivalent fault.
5. The boundary of `if caught:` flipped to `if len(caught) > 1:`: `killed`,
   2 tests.

The batch took 8.2 seconds on 16 CPUs with a warm `uv` cache, against
SC-004's 2 minutes. mutmut generated its mutants in a separate scratch copy,
restricted to `wfctl/core/_io.py`. Its own test run failed there, which the
replay doesn't need. An earlier batch at 515049e, with the DOCTYPE fault in
place of the P2 and syntax faults, took 10.4 seconds.
