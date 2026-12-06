# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 1e657f6bf3b8c96773ea24c130017363e8da93c4 | technical strategy |
| spec.md | b3424f37dca6894a6b522c5b227c173efd2b5db6 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 744adf281f5e44d422eea650152879ddd6ce37fd | design-record index |
| docs/architecture/design/880-fault-copy-is-shared-clone.md | 393ab54c43f0051c4bc86ffaea1f8e23ed8aa5e2 | design record |
| docs/architecture/fault-outcome-from-test-report.md | b90fe9cf2a71491527006a90df5a4b4b4980b157 | level-2 record the plan cites |
| docs/architecture/review-commands-from-trunk.md | 77b7d956c380586da3628c528124d538660d62aa | accepted record |
| docs/architecture/wfctl-runs-the-verification.md | 737e16e5908bbf17a961af5a8099e731a9707f8e | accepted record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted record |
| docs/architecture/contexts-are-packages.md | ea2417c58f3a66d5876039016768e3656040a9c4 | accepted record |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record |
| research.md | fcfc72698a410111f58c0963c39b07d75a359dc9 | planning evidence |
| data-model.md | 65aa7b112531b62316fc2ec700575889d08b5dd7 | planning artifact |
| contracts/cli.md | 4729385751a44ab66bb20d2c55863474594b4fa9 | planning artifact |
| quickstart.md | 636e5b583e8c3f02e941573e68465a32af14504e | planning artifact |
| test-plan.md | eb1456071789d2a4e43f699fe67794a332c94aee | test plan |
| scans/clarify.md | 2b948ccc5bf410d0e88360e84b566c4c9b065d6e | clarify record |
| plan-review.plan.md | 16680661bb2c295e4a459cdf5595233e62e37c0a | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row (`16680661…`)
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the verification lens
  applied to `test-plan.md` against the spec and the plan)
- Conditional lenses: security and reliability applied, since the feature
  executes a declared command and agent-written patches, sends SIGKILL to a
  process group named in a file on disk, deletes directories under the state
  root, serializes runs with a lock, and rewrites file mtimes inside the copy
- Changed since the earlier report: `plan.md §Source Code` (`_fault_copy.py`'s
  remit and the test file list), `§Plan review findings and where each is
  settled` (the second table), and `§Order of work`. Reviewed together with
  `§Technical Context` and `§Phase 0`, which the new mechanisms depend on
- Inputs that no longer match their earlier row, each re-read in full with the
  whole plan reviewed against it: `research.md` (R5, R6, R10, R12 changed),
  `data-model.md`, `contracts/cli.md`, and `test-plan.md`. `spec.md`,
  `design.md`, `quickstart.md`, both design records, the accepted records, and
  `scans/clarify.md` match their earlier rows
- Deterministic checks: no `[NEEDS CLARIFICATION` marker, TODO, or TBD stands
  in the spec folder; every FR and SC has a plan location (trace below);
  artifacts disagree in the small ways PR-028 lists, and the two design records
  still describe mechanisms the plan has replaced (PR-027)
- Existing code inspected: `wfctl/_spec_store.py` (`_lock`, `_acquire`),
  `wfctl/_review.py` (`_start_lock`, `_read_config_at`, `_trunk_config`,
  `trunk_commands`, `TRUNK_MESSAGE`), `wfctl/session/_restart.py` and
  `_restart_send.py` (how a pane restart reaches a running command). CPython's
  `_validate_timestamp_pyc` was read in the earlier round and its behavior is
  carried from there
- The `test-plan.md` row records the file as read, before this review rewrote
  its `## Assessment` section, so the next run sees that row as changed
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 6

No BLOCKER findings identified in this review. All seven findings the earlier
report left open are fixed, so all twenty earlier findings are now fixed. The
`fcntl.flock` lock removes the rename race, the PID check, and the locale
comparison (PR-008, PR-017), and it matches how `_spec_store._lock` and
`_review._start_lock` work in the code.

The two new MAJOR findings come from the fixes. The mtime clock that fixes
PR-014 for Python lags the wall clock, so `make` and `cargo` see a fault's
source as older than the baseline's build and skip the rebuild (PR-021). The
next run's cleanup writes `inconclusive` records from lock content that holds
no test selection, command, or patch path, which FR-011 requires and the
read-back rule treats as unreadable (PR-022). The six MINOR findings cover lost
ID reservations, the lingering-group branch of R5, two test cases still written
for the old lock, a spurious refusal while `fault list` holds the lock, two
design records out of step with the plan, and small disagreements between
artifacts. Five open findings cite `test-plan.md`: PR-021, PR-022, PR-023,
PR-024, and PR-025.

## Findings

### PR-001: How the copy is reset between faults is unstated, and the record's reset names a setup directory the key can't declare

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md R10`: delete the patch's new paths, `git checkout -- .`,
    `git clean -fd` without `-x`
  - `docs/architecture/design/880-fault-copy-is-shared-clone.md §Decision`
  - `test-plan.md O22, C29`
- Finding: The reset is stated in the record and the plan, needs no key field,
  and has a case.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R10` and the record.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-002: Where the JUnit report is written, and that it is fresh for each run, is unstated

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md R2`: `faults/<id>.xml` per fault and
    `faults/work/<run>.baseline.xml`, both outside the copy and deleted before
    the command starts
  - `test-plan.md O23, C30`
- Finding: Each run reads only a report it wrote.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R2`.
- Corroborated by: adversarial implementation and verification

### PR-003: A test process outlives an interrupted wfctl, and the next run deletes and recreates the copy under it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md R1` (a directory per run) and `R5` items 1 - 3
  - `test-plan.md C31, C32`
- Finding: The orphan is stopped on a signal and by the next run, and a new run
  never clones over its path.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R1` and `R5`.
- Corroborated by: security and reliability, adversarial implementation

### PR-004: The copy's path contradicts the level-3 record

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - The level-3 record's §Decision, `research.md R1`, and `data-model.md` all
    give `faults/work/<run>/`
- Finding: The three artifacts agree.
- Why it matters: Settled.
- Suggested response: Fixed.
- Corroborated by: deterministic checks

### PR-005: The patch strip level is unstated, and a `mutmut show` diff isn't known to apply

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md R8`, `quickstart.md` step 7: replay through `mutmut apply`,
    `git diff -- <path>`, `git checkout -- <path>`
  - `test-plan.md C21`
- Finding: The replay path gives a patch `git apply` reads with its default
  strip. The level-2 record still names `mutmut show` as the replay path,
  which PR-027 carries.
- Why it matters: Settled in the plan.
- Suggested response: Fixed by `research.md R8` and `quickstart.md` step 7.
- Corroborated by: adversarial implementation and verification

### PR-006: SC-005's "rerun it from the record alone" isn't possible from the record as designed

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md R11`, `data-model.md §Outcome record` (`patch_file`,
    `patch_sha256`)
  - `test-plan.md O25, C33`
- Finding: A record written after a run keeps the patch's bytes. A record the
  next run writes after a hard kill is PR-022.
- Why it matters: Settled for records a run writes.
- Suggested response: Fixed by `research.md R11`.
- Corroborated by: requirements and traceability

### PR-007: A probe has no baseline, so an existing failure in its selection reads as a candidate finding

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md R12`, `contracts/cli.md §wfctl fault probe`
- Finding: The choice is stated with its reason.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R12`.
- Corroborated by: requirements and traceability

### PR-008: Taking over a stale lock isn't atomic, and a reused PID leaves no way out

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md R6`: `fcntl.flock(LOCK_EX | LOCK_NB)` on `faults/run.lock`,
    the file never deleted, content rewritten through the locked descriptor
  - `wfctl/_spec_store.py` `_lock` and `wfctl/_review.py` `_start_lock`: both
    hold a flock on a file left in place, for the same reasons
  - `data-model.md §Run lock`; `test-plan.md C34`
- Finding: Only the process holding the flock can clean up leftover content,
  so two runs can't both take over one leftover. The file is never deleted, so
  no run locks a second file at the same path. `_review._start_lock` blocks
  rather than using `LOCK_NB`, which R6's "the way ... hold theirs" glosses
  over, and which doesn't matter here.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R6`.
- Corroborated by: security and reliability

### PR-009: The acceptance walkthrough's trunk setup won't be read

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md R9`; `wfctl/_review.py` `trunk_refs`
- Finding: The walkthrough sets up the ref `_trunk_config` reads.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R9`.
- Corroborated by: adversarial implementation and verification

### PR-010: The contract doesn't say what `fault run` prints when the trunk can't be resolved or read

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md` refusals 6 and 7; `research.md R7`
- Finding: Both lines are in the contract.
- Why it matters: Settled.
- Suggested response: Fixed by `contracts/cli.md`.
- Corroborated by: adversarial implementation

### PR-011: Several stated branches have no case in the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md O27`, C35 - C39
- Finding: Each branch the first report named has a case.
- Why it matters: Settled.
- Suggested response: Fixed by `test-plan.md`.
- Corroborated by: adversarial implementation and verification

### PR-012: The test ID that matches baseline to fault, and that `failed` records, is undefined

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md R3`; `data-model.md §Outcome record`; `test-plan.md C40`
- Finding: The ID is defined, and every artifact prints the same form.
- Why it matters: Settled.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-013: The "fault leaves the tests unchanged" rule is only as wide as the declared patterns

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `research.md R4`; `data-model.md §The faults key`; `test-plan.md C41`
- Finding: The rule's reach is stated.
- Why it matters: Settled.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-014: Keeping ignored files across faults keeps the previous fault's Python bytecode

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md R10`: one clock per run, every path a patch or reset touches
    gets the clock's value with `os.utime`, and the clock moves forward one
    second each time
  - `test-plan.md O32, C42`, and level note 4: C42's command imports the
    module, so CPython writes `__pycache__`
- Finding: No two versions of a touched file share a whole-second mtime, so
  CPython's mtime-and-size check can't reuse one fault's `.pyc` for the next.
  The clock's starting point raises PR-021 for build tools that compare mtimes
  by order rather than equality.
- Why it matters: Settled for Python.
- Suggested response: Fixed by `research.md R10`.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-015: A run stopped by a signal deletes its lock before its faults have records

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md R5` item 2: the handler kills the group, writes
    `inconclusive` for every reserved ID with no record, then clears the lock
  - `research.md R6`: the next ID is one more than the highest among records
    and lock content
  - `contracts/cli.md`: the `F7 inconclusive: wfctl was stopped by SIGTERM`
    line; `test-plan.md O30, C31` (records, `fault list`, and F3 next)
- Finding: The signal path now leaves a record for each reserved ID, and C31
  checks the list and the numbering. Paths where content is still emptied
  before every ID has a record are PR-023.
- Why it matters: Settled for the path the finding named.
- Suggested response: Fixed by `research.md R5` and `R6`.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-016: The next run kills a recorded process group with no check that it is still the one wfctl started

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md R5` item 3: `child_started` beside `child_pgid`, and the
    group is killed only when its leader exists with that start time
  - `test-plan.md O31, C34`
- Finding: A reused group ID after a reboot no longer gets SIGKILL. The branch
  where the leader is gone and members remain is PR-024.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R5`.
- Corroborated by: security and reliability

### PR-017: The lock's liveness check compares a locale- and time-zone-formatted string

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md R6`: liveness is the flock, with no string comparison
  - `research.md R5`: `child_started` is read with `LC_ALL=C` and `TZ=UTC`
- Finding: Liveness no longer depends on `ps`, and the one remaining
  comparison runs `ps` in a fixed locale and time zone.
- Why it matters: Settled.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-018: How a probe's outcome is decided is left to "the same rules", which assume a baseline

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md R12`: six ordered probe rules, with "no test passed" as
    `inconclusive`
  - `data-model.md §Outcome states`; `test-plan.md O33, C43`
- Finding: A probe that ran nothing can't read as `passed`. The rules are an
  adaptation of the fault rules, not the same rules the spec and the level-2
  record name, which PR-027 carries for the record.
- Why it matters: Settled.
- Suggested response: Fixed by `research.md R12`.
- Corroborated by: requirements and traceability

### PR-019: The plan's order of work and test file list stop at C28

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Order of work` steps 1 - 5 and `§Source Code` place C29 - C43
  - `test-plan.md` level notes 1 and 2 name C38, C40, C41, C43 and C31, C32,
    C34
- Finding: Every case the finding named is placed. C24 and C25 are still
  unplaced, which PR-028 lists.
- Why it matters: Settled.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-020: Refusal 7's example text isn't the reason `_trunk_config` returns

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/cli.md` refusal 7: `✗ can't read wfctl.json on origin/main
    (Expecting ',' delimiter at line 4)`
  - `wfctl/_review.py` `_read_config_at` returns `f"{e.msg} at line
    {e.lineno}"`, and `trunk_commands` words it `can't read wfctl.json on
    <ref> (<reason>)`
- Finding: The contract's text matches the reused function.
- Why it matters: Settled.
- Suggested response: Fixed.
- Corroborated by: deterministic checks

### PR-021: The mtime clock runs behind the wall clock, so `make` and `cargo` skip rebuilding a fault

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md R10`: the clock "starts at the next whole second after the
    copy is made", each patch or reset sets touched paths to the clock's value
    and moves it one second, and "The mtimes only move forward, so tools that
    rebuild when a source is newer than its output, such as `make`, rebuild
    too"
  - `research.md R10` and the level-3 record: the baseline runs after the copy
    is made and builds the environment, 25.6 seconds on this repository
  - `research.md R2`: wfctl names cargo-nextest among the runners it supports
  - `test-plan.md C42`: checks that each touched file's mtime is greater than
    its own earlier mtimes, not greater than the build outputs'
- Finding: The steps run in this order:
  1. wfctl makes the copy at wall time T and sets the clock to T+1.
  2. The baseline builds, writing outputs at wall time, around T+26.
  3. Fault 1 applies, and wfctl sets the touched source to T+1.
  4. `make` and `cargo` compare the source (T+1) with the output (T+26), see
     nothing newer, and run the baseline's build.
  5. The reset sets the source to T+2, still older than fault 1's outputs if
     anything rebuilt, so fault 2 can run fault 1's build.
  This means a fault in a compiled repository reads as `survived` when it was
  never built, and a later fault can read as `killed` from the previous
  fault's binary. Before the clock, `git apply` wrote wall-clock mtimes, which
  are newer than the outputs, so this is a regression the PR-014 fix
  introduced. Python's equality check is unaffected, which is why C42 passes.
  Separately, R10 sets the mtime of "every path the patch touched", and a path
  the patch deleted, or a created path the reset deleted, doesn't exist to
  receive it.
- Why it matters: The feature exists to stop a red or green run from being
  misread, and the plan claims to be language-agnostic. A false outcome on
  every compiled repository is the failure the feature is meant to remove.
- Suggested response: Advance the clock to the later of its next value and
  the next whole second of the wall clock each time it is used, so each value
  is newer than every output and differs from every earlier value. Correct the
  `make` sentence in R10 to match. Say that a path absent after the step is
  skipped. Extend C42, or add a case, where the fixture command rebuilds an
  output only when the source is newer, and check that fault 1's change
  reaches the output.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-022: Records the next run writes after a hard kill can't carry the fields FR-011 requires

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md FR-011`: each record names the commit, the patch's hash, the test
    selection, the command, the outcome, and the failing tests; `SC-005`: a
    reviewer can rerun a record from the record alone; `US2` scenario 1
  - `research.md R6` cleanup step 2 and `data-model.md §Run lock`: the next
    run writes `inconclusive` for each leftover ID, and the lock content holds
    `{pid, started, run, commit, ids, child_pgid, child_started}`
  - `data-model.md §Outcome record`: `patch`, `tests`, `command`,
    `config_ref`, `started` are fields, and "A record that ... is missing a
    field ... is listed as unreadable"
  - `test-plan.md C32`: checks the cleanup writes `inconclusive` records, not
    that `fault list` reads them back or that they carry the selection
- Finding: The lock content has no test selection, no patch path, and no
  command. The cleanup step can derive `patch_sha256` from `F<n>.patch` only if
  that file exists, and the order of writing it against the lock isn't stated.
  An implementer has to pick one of two interpretations with different
  results:
  1. Write the record with those fields missing or null. `fault list` then
     lists it as unreadable, which fails US2 scenario 1, and the record can't
     be rerun, which fails SC-005.
  2. Add the selection, patch path, and command per ID to the lock content,
     which changes the lock's schema in `data-model.md`.
- Why it matters: The hard-kill path is the one US2 exists for. Under the
  first interpretation, a fault that was cut short shows as an unreadable file
  instead of an interrupted run.
- Suggested response: Put what each reserved ID's record needs into the lock
  content, or write a placeholder record per ID when it is reserved, and say
  which in R6 and `data-model.md`. Extend C32 to run `fault list` after the
  cleanup and to check the record's selection and patch hash.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-023: A reservation can still be lost when the lock content is emptied before every ID has a record

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md R6`: "A `finally` block deletes the copy, empties the lock's
    content, and releases the flock", with no condition; content is rewritten
    with `ftruncate`, then a write
  - `research.md R6`: the next ID counts records and lock content, not the
    `F<n>.patch` files R11 writes before the run
  - `research.md R5` item 2 handles SIGHUP, and `contracts/cli.md` prints a line
    per interrupted fault
  - `test-plan.md C31`: SIGTERM with stdout open, and no case for an error
    inside the handler
- Finding: Three paths empty the content while a reserved ID has no record:
  1. On SIGHUP from a closed terminal, a print raises `OSError`. If the
     handler prints each line as it writes each record, the first print stops
     it, and the `finally` then empties the content.
  2. A SIGKILL between `ftruncate` and the write leaves empty content.
  3. A leftover whose content doesn't parse has no stated handling.
  In each case the IDs vanish from `fault list`, and the next run reuses them,
  overwriting the kept `F<n>.patch`.
- Why it matters: It is the PR-015 failure on rarer paths. Each is narrow, and
  the fixes are local.
- Suggested response: Have the `finally` empty the content only when every
  reserved ID has a record, and write records before any output, ignoring
  output errors in the handler. Count `F<n>.patch` files in the next-ID rule.
  State that unparseable leftover content is cleaned up by deleting
  `work/*` copies that aren't the current run's.
- Corroborated by: security and reliability

### PR-024: R5's branch for a group whose leader has exited has no state to carry it, and C34 tests a different branch

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md R5`: when the leader has exited and members remain, wfctl
    prints a `⚠` line, leaves the copy in place, and "A later run deletes the
    copy once `os.killpg(pgid, 0)` reports the group gone"
  - `research.md R6`: after cleanup, the new run "writes its own content",
    replacing the leftover's `child_pgid` and `run`
  - `contracts/cli.md`: no text for that `⚠` line
  - `test-plan.md C34`: expects the `⚠` line when `child_started` doesn't
    match, a branch where R5 prints nothing; no case for a leader that has
    exited
  - `research.md R5` item 1: `child_started` comes from `ps` after `Popen`
    returns, and a fixture command can exit before `ps` runs
- Finding: Once the new run writes its content, nothing records which copy
  belongs to the lingering group or which group to check, so "a later run"
  has nothing to read. The level-3 record says the next run deletes the copy.
  The plan doesn't say what `child_started` holds when `ps` finds no process.
- Why it matters: The implementer has to invent where the pending group is
  kept, what the `⚠` line says, and which branch prints it, and the test plan
  pins the wrong branch.
- Suggested response: Keep a list of lingering `{pgid, run}` pairs in the lock
  content, or say that a later run deletes any `work/<run>/` copy that isn't
  its own once no process has its directory as the working directory. Add the
  `⚠` text to the contract, align C34 with R5, and add a case for a leader
  that exits while a child keeps running. Say that a `ps` miss records `null`.
- Corroborated by: adversarial implementation and verification

### PR-025: C16 and C10 still describe the lock before the flock

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md C16`: "a lock naming a live process makes a second run exit
    1 ...; a lock naming a dead process doesn't"
  - `research.md R6`: a run is live exactly while it holds the flock, so
    content naming a live process with no flock held doesn't refuse
  - `test-plan.md C10`: "kill `wfctl fault run` after the fault is applied; no
    outcome record exists", with no signal named; `research.md R5` item 2
    writes records on SIGTERM, SIGINT, and SIGHUP
- Finding: C16 written as described tests PID liveness, which the
  implementation no longer has, and fails against R6. C10 holds only for
  SIGKILL.
- Why it matters: A test written from C16 either fails against a correct
  implementation or pushes the implementer back to a PID check.
- Suggested response: Rewrite C16 as a second run refused while a first holds
  the flock, and content with no flock held not refusing. Name SIGKILL in C10.
- Corroborated by: adversarial implementation and verification

### PR-026: A run refused for the flock can name the wrong holder

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md R6`: `fault list` takes `LOCK_SH | LOCK_NB` and releases it;
    a run that can't take the flock "refuses and names the holder's `pid` and
    `started` from the file's content"
  - `contracts/cli.md` refusal 4
- Finding: While `fault list` holds its shared lock, a starting run's
  `LOCK_EX | LOCK_NB` fails, and the refusal names whatever the content says:
  nothing, or a dead run's leftover. A refusing run also reads the content
  without the lock, so it can see the holder between `ftruncate` and the write.
- Why it matters: The refusal is transient and the message is wrong rather
  than harmful. US2 scenario 4 asks it to name the running process.
- Suggested response: Retry `LOCK_EX` for a short interval before refusing,
  and when the content is empty or names no live process, say a `fault list`
  or a starting run holds the lock.
- Corroborated by: security and reliability

### PR-027: The two design records describe mechanisms the plan has replaced

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/fault-outcome-from-test-report.md §Considered`:
    "`mutmut show <name>` prints one as a diff that wfctl can run like any
    other fault"; `research.md R8` and `quickstart.md` step 7: `git apply`
    won't read that diff
  - `fault-outcome-from-test-report.md §Outcomes`: a probe records its
    outcome "by the same rules"; `research.md R12`: "its own rules"
  - `docs/architecture/design/880-fault-copy-is-shared-clone.md §Decision`:
    "a later run deletes any copy whose run lock names a process that no
    longer exists", and the reset with no mtime step; `research.md R5` keeps a
    copy in one case, R6 decides liveness by flock, R10 adds the clock
- Finding: Both records are `proposed` and on this branch, and each still
  states a mechanism the plan has changed. The level-2 record's `mutmut show`
  sentence is what a reader of the record would try first.
- Why it matters: The records outlive the plan, and #879's reviewer reads the
  level-2 record. Nothing in the implementation depends on the stale text.
- Suggested response: Amend the level-2 record's mutmut sentence to name
  `mutmut apply` and `git diff`, and say a probe follows analogous rules. Amend
  the level-3 record's §Decision to name the flock and the mtime clock, and
  the copy R5 keeps.
- Corroborated by: architecture and boundaries

### PR-028: Small disagreements between the plan's artifacts

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md` layout: `run.lock` is "present only while a run is in
    progress, or after a hard kill"; `data-model.md §Run lock`: "The file is
    never deleted". The same section opens with an empty table header before
    its prose
  - `plan.md §Order of work` names no step for C24, and `§Source Code` places
    C25 in no test file; the `test_fault_run.py` range "C1 - C19" takes in C4,
    C5, and C6, which level note 1 runs only as pure tests
  - `plan.md §Technical Context` lists the standard library modules used and
    leaves out `fcntl`, which R6 needs and which the repository imports inside
    functions because it is POSIX-only
  - `quickstart.md` step 6 runs a probe with `--tests tests/test_io.py`, the
    whole file, where `research.md R12` says the selection should name only the
    probe's own tests
- Finding: Each is a one-line correction, and none forces a choice.
- Why it matters: `/speckit.tasks` reads the order of work and file list, and
  `docs/reference.md` will be written from the quickstart.
- Suggested response: Correct each line.
- Corroborated by: deterministic checks

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary, research.md R1, data-model.md layout | covered |
| FR-002 | contracts/cli.md refusal 1 | covered |
| FR-003 | research.md R7, plan.md §Constitution Check | covered |
| FR-004 | research.md R3, data-model.md §Outcome states | covered |
| FR-005 | research.md R2, R3, R10 | PR-021 |
| FR-006 | research.md R4 | covered |
| FR-007 | research.md R5 | PR-024 |
| FR-008 | research.md R6 | covered |
| FR-009 | research.md R5, R6, data-model.md §Run lock | PR-023, PR-026 |
| FR-010 | research.md R5, R6, R10 | PR-024 |
| FR-011 | data-model.md §Outcome record, §Run lock | PR-022 |
| FR-012 | contracts/cli.md §fault list, research.md R6 | PR-022 |
| FR-013 | research.md R12 | covered; PR-027 for the record's wording |
| FR-014 | contracts/cli.md opening, data-model.md read-back rule | covered |
| FR-015 | plan.md §Summary, order of work 6 | covered |
| FR-016 | data-model.md findings, contracts/cli.md refusal 3, cli.py wiring | covered |
| FR-017 | research.md R8, quickstart.md step 7, plan.md order of work 6 | covered; PR-027 |
| SC-001 | plan.md order of work 7, research.md R9 | covered |
| SC-002 | plan.md §Constraints | covered |
| SC-003 | research.md R2, R3, R5, R6 | covered |
| SC-004 | plan.md §Performance Goals, research.md R10 | covered |
| SC-005 | research.md R11, data-model.md §Outcome record | PR-022 |

## Assumptions challenged

- `research.md R10` assumes a forward-moving clock satisfies newer-than build
  tools. It does only if the clock stays ahead of the outputs, which is
  PR-021.
- The subprocess's file descriptors don't include the flock. Python opens
  descriptors non-inheritable and `Popen` closes the rest by default, so a
  leftover test group doesn't hold the lock after wfctl dies. The plan relies
  on this without saying so, and passing `close_fds=False` would break it.
- A pane restart (`wfctl/session/_restart.py`) sends `/clear` after the agent
  stops, so it doesn't interrupt a running `fault run`. The likelier
  interruptions are a person's Ctrl-C and the agent host's command timeout,
  whose default is shorter than the 600-second run limit. Which signal the
  host sends decides whether R5's handler or R6's next-run cleanup handles it,
  and the plan covers both.
- A signal that arrives while `Popen` is returning can reach the handler
  before wfctl has the child's group ID, leaving that group unkilled. The
  window is short, so this is noted rather than filed.
- The baseline's report, `work/<run>.baseline.xml`, sits beside the copy, and
  R6's cleanup step 3 names only the copy. Carried from the earlier review.
- The walkthrough's scratch clone resolves its state directory from its
  directory name and branch, so a clone named `wfctl` on this branch's name
  writes into this branch's real state directory. Carried from the earlier
  review.
- The trunk read protects which command runs, not what the run executes: a
  fault patch is code the test command imports. Carried from the earlier
  review.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `research.md R6` reuses the flock pattern `_spec_store._lock` and
  `_review._start_lock` already use, including leaving the file in place, so
  the lock has one shape across the repository.
- `research.md R6` explains why the content is rewritten through the locked
  descriptor rather than with `write_atomic`, which is the mistake an
  implementer reaching for the repository's usual writer would make.
- `research.md R12` orders the probe rules so that a failure outranks an error
  and "no test passed" can't read as `passed`, matching the fault rules'
  ordering.
- The second findings table in `plan.md` names the artifact each fix landed
  in, which made each one checkable here.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
