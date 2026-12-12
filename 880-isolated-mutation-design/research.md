# Research: Isolated fault and probe runs

Each entry gives the decision, why, and what else was weighed. The measurements
come from the probe run on this branch at `52631a4f`, recorded in `design.md`.
The plan review of 2026-12-06T19:22Z raised PR-001 to PR-013, and each entry
names the findings it settles.

## R1. Where the copy lives and how it is made

- Decision: `git clone --shared --no-checkout <repo_root> <state-dir>/faults/work/<run>`,
  then `git -C <copy> checkout --detach <sha>`. `<run>` is the run's ID, the
  UTC start time and wfctl's PID, such as `20261206T192200Z-41822`. Each run
  gets its own directory, so a new run never re-clones a path a leftover
  process may still be using (PR-003, PR-004).
- Rationale: the clone isn't registered as a worktree, so the guard's
  state-root exemption, workmux, and `doctor` are unaffected. It costs 264K of
  `.git`, and the import check test, which runs `git` in the repository,
  passes inside it.
- Alternatives: `git worktree add` (registers a worktree inside the state root),
  `git archive` export (no `.git`), a container (a new runtime dependency). See
  `docs/architecture/design/880-fault-copy-is-shared-clone.md`.

## R2. How the outcome is read, and where the report goes

- Decision: the declared command writes a JUnit XML report to the path wfctl
  substitutes for `{report}`. wfctl parses it with `xml.etree.ElementTree` and
  reads each `testcase` as passed, failed (a `failure` child), errored (an
  `error` child), or skipped.
- The report path is outside the copy and unique to the run:
  `faults/<id>.xml` for a fault or probe, and `faults/<run>.baseline.xml`
  for the baseline. wfctl deletes any file at that path before starting the
  command, and reads the report only if the file exists after the command
  ends. A fault that writes no report can therefore never be read against the
  baseline's report (PR-002). The fault's report stays beside its record so a
  reviewer can read it.
- Rationale: JUnit XML is written by pytest, Jest, cargo-nextest, and Go through
  `go-junit-report`, so wfctl stays language-agnostic. The exit code alone
  can't tell a caught fault from a broken import, as the probe showed (exit 1
  with `failures="4"` against exit 4 with no report).
- Alternatives: exit codes per runner (pytest's 1 against 2, 4, and 5 differ
  by runner, so wfctl would carry one table per language), and parsing console
  output (fragile, and P1 in the #871 catalog).
- Safety: `ElementTree` doesn't resolve external entities, so a hostile report
  can't read files. A report over 50 MB is treated as unreadable, which keeps
  memory bounded.

## R3. The classification rule, and what a test's ID is

- Decision: a pure function over the baseline's passing test IDs and the fault
  run's result.
  1. The run timed out, the report is missing and the exit code is 0, or the
     report can't be parsed: `inconclusive`.
  2. Any baseline-passing test failed: `killed`.
  3. The report is missing with a nonzero exit, or it has errors and no failure
     among baseline-passing tests: `invalid`.
  4. Every baseline-passing test passed and the run exited 0: `survived`.
  5. Anything else, such as every baseline-passing test skipped or absent from
     the report, or every one passing with a nonzero exit: `inconclusive`.
     A runner exits nonzero with no failure in its report when something
     outside the tests fails, such as a coverage threshold or a session
     teardown, and the fault may have caused it. The same nonzero exit makes
     the baseline fail (FR-004).
- A test's ID is `<classname>::<name>` from its `testcase` element, exactly as
  the report gives them, such as `tests.test_io::test_write_atomic_keeps_mode`
  for pytest. wfctl prints and records that ID and never rebuilds a file path
  from it (PR-012). A `testcase` with no `classname` uses its `file` attribute
  when present, and `name` alone otherwise.
- Rationale: rule 2 before rule 3 is clarification 1 (a failure with errors is
  `killed`). Rule 5 keeps a fault that made the tests disappear from reading
  as `survived`, which is failure pattern P2.

## R4. Which paths count as tests

- Decision: the `faults` key's `tests` list holds glob patterns over
  repository-relative POSIX paths, matched with `fnmatch` after stripping `./`.
  wfctl reads the paths a patch touches by applying it to a temporary index
  (`GIT_INDEX_FILE=<tmp> git read-tree HEAD`, then `git apply --cached`) and
  listing `git diff --cached --name-status -z --no-renames HEAD`, which reports
  both sides of a rename as a delete and an add.
- Implementation changed this from `git apply --numstat -z --summary`, which
  the plan named. `--numstat` lists only a rename's new path, so a patch that
  moves a test out of `tests/` would pass the test-path check.
- The patterns cover everything that changes how the tests run, not only the
  test files, so this repository lists `tests/*`, `tests/**/*`, `conftest.py`,
  and `pyproject.toml`, whose `[tool.pytest.ini_options]` sets pytest's
  options. A fault that edits a listed configuration file is `invalid`
  (PR-013). The reference section says to list a repository's test
  configuration files the same way.
- Rationale: wfctl can't guess test locations across languages, and git's own
  patch reader handles the `a/` and `b/` prefixes, renames, and new files, so
  wfctl doesn't parse diff headers (P1).
- Alternatives: a hard-coded `tests/` directory, and parsing `+++` lines by
  hand.

## R5. Time limits and stopping

- Decision: `subprocess.Popen(argv, cwd=copy, start_new_session=True)`, then
  `wait(timeout)`. On timeout, `os.killpg(pgid, SIGKILL)` and a second
  `wait()`. The limit applies to each run (clarification 2). The `timeout`
  field is optional and defaults to 600 seconds.
- The test command runs in its own process group so the timeout can kill its
  children. That also takes it out of wfctl's group, so a kill of wfctl alone
  doesn't reach it (PR-003). Three things cover that:
  1. When the command starts, wfctl writes its process group ID into the lock
     as `child_pgid`, with `child_started`, the group leader's start time. It
     clears both when the command ends.
  2. wfctl handles SIGINT, SIGTERM, and SIGHUP by killing the group it
     started, writing an `inconclusive` record for every ID the batch reserved
     and hasn't recorded, clearing the lock, and deleting the copy (PR-015).
     As a result, a pane restart or Ctrl-C leaves every reserved fault in
     `fault list`. wfctl then exits 130 for SIGINT and 143 for SIGTERM and
     SIGHUP.
  3. A SIGKILL to wfctl skips both. The next run finds the leftover lock
     content, and it kills `child_pgid` only if the group's leader still
     exists with the recorded start time (PR-016). If the group ID now belongs
     to another process, after a reboot or reuse, its start time differs, and
     wfctl leaves that process alone without a message, since it isn't one
     wfctl started.
- On Linux, wfctl reads a start time from `/proc` as the boot ID and the
  start time in clock ticks, since a slim container often has no `ps`. The
  boot ID keeps a reboot from making two processes look the same. Elsewhere,
  it runs `ps -o lstart= -p <pid>` with `LC_ALL=C` and `TZ=UTC` in its
  environment, so the text doesn't depend on the locale or time zone of
  whoever runs wfctl (PR-017).
- If the leader has exited but the group still has members, wfctl can't check
  that the group is the one it started. It leaves the group running and prints
  `⚠ Left process group 41907 from an earlier fault run running: its leader
  has exited, so wfctl can't confirm it started it.` It also leaves that run's
  copy in place and adds `{run, child_pgid}` to `faults/orphans.json`, written
  with `write_atomic` while it holds the flock. The orphans file is separate
  from the lock's content, so a clean run emptying the content doesn't lose it
  (PR-024, analyze F2). Every run checks each orphan once it holds the flock,
  and deletes the orphan's copy and its entry once `os.killpg(pgid, 0)` reports
  the group gone.
- If the command exits before `ps` reads its start time, `child_started` is
  `null`. The command has already ended, so there's nothing for a later run to
  kill, and a `null` start time is never matched.
- Rationale: a new session is the only portable way to kill a command's
  children as a group. Recording the group in the lock makes a hard kill
  recoverable by the next run, and a run directory per run (R1) means the
  next run never clones over a path the leftover group is using.
- Alternatives: memory limits through `resource.setrlimit`, which behave
  differently on macOS, and a container. Both are under Not Doing in
  `design.md`.

## R6. Interruption, cleanup, and the lock

- Decision: wfctl holds `faults/run.lock` with
  `fcntl.flock(LOCK_EX | LOCK_NB)`, the way `_spec_store._lock` and
  `_review._start_lock` hold theirs. The OS drops a flock when its process
  exits, so a run is live exactly when its flock is held, with no PID or
  start-time comparison (PR-008, PR-017). If a run can't take the flock, it
  refuses and names the holder's `pid` and `started` from the file's content.
- Once a run holds the flock, it reads the file's content. If content is left
  there, an earlier run was killed before it could clear it, and the new run
  cleans up after it first:
  1. It kills the leftover's child group, as R5 describes.
  2. It writes `inconclusive` for each ID the leftover reserved that has no
     record.
  3. It deletes the leftover's copy.
  Then it writes its own content `{pid, started, run, commit, command,
  config_ref, pending, child_pgid, child_started}`. Only one run can hold the
  flock, so two runs can't both take over the same leftover.
- `pending` holds one entry per reserved ID with everything its record needs
  except the outcome: `kind`, `patch`, `patch_file`, `patch_sha256`, and
  `tests`. With `command` and `config_ref`, that's enough for the next run to
  write a complete `inconclusive` record after a hard kill, which `fault list`
  reads back like any other (PR-022). Each field of such a record comes from a
  named place (analyze C2):
  1. `id`, `kind`, `patch`, `patch_file`, `patch_sha256`, and `tests` come
     from its `pending` entry, and `commit`, `config_ref`, and `started` from
     the leftover content.
  2. `command` is the leftover's `command` with `{report}` replaced by the path
     that run would have used, `faults/<id>.xml`, since that substitution
     depends only on the ID.
  3. `reason` is "the run was stopped before this fault finished; a later run
     recorded it", and `wfctl` is the version of the run that writes it.
  4. `exit`, `seconds`, `baseline`, and `report_file` are `null`, `failed` and
     `errored` are empty, and `finished` is the time of the cleanup.
- wfctl rewrites the content in place through the locked file descriptor, not
  with `write_atomic`, since replacing the file would leave the flock on a file
  that no longer has a name. It writes the new content from offset 0 and then
  truncates to its length, so a kill partway leaves either the old content or
  unparseable content, never a shorter valid one (PR-023).
- If leftover content doesn't parse, the next run can't tell which IDs were
  reserved. It prints a `⚠` line saying an earlier run's reservations were
  lost, deletes every directory under `work/` except the copies
  `faults/orphans.json` lists, and goes on.
- wfctl writes each outcome record with `write_atomic` after its run. A
  `finally` block deletes the copy, empties the lock's content, and releases
  the flock. It empties the content only after every pending ID has a record.
  If writing one fails, it leaves the content for the next run to clean up.
  The signal handler's output to the terminal is wrapped so an `OSError` from
  a closed terminal, as after SIGHUP, doesn't skip the records (PR-023). The
  file stays, since deleting it would let a second run lock a new file at the
  same path while the first still holds the old one.
- The next `F<n>` is one more than the highest `n` among `F<n>.json` and
  `F<n>.patch` files and the IDs any lock content reserves, and the same rule
  gives the next `P<n>`. wfctl writes `F<n>.patch` before the run, so a
  reservation whose content was lost still holds its number (PR-023). Every
  reserved ID ends with a record, written by its run, by the signal handler,
  or by the next run's cleanup, so no ID is reused (PR-015).
- A run that can't take the flock tries again every 100 ms for up to 2
  seconds before it refuses, so `fault list` holding it for a moment doesn't
  turn a start into a refusal. A refusing run reads the content without the
  lock, and if it doesn't parse, it refuses with "Another fault run is in
  progress for this branch." and no PID (PR-026).
- `fault list` only reads. It tries `LOCK_SH | LOCK_NB` and releases the lock
  at once. If it gets the lock and content is left, it shows the pending IDs
  with no record as interrupted.
- Rationale: a hard kill skips `finally`, so the lock's content is the only
  trace of the run. Writing the outcome last means no run can publish `killed`
  or `survived` without finishing.
- Alternatives: the first revision created the lock with `O_EXCL` and checked
  it by PID and start time. We didn't choose it because a PID can be reused,
  `ps` output varies with the locale, and taking over a stale file by rename
  races with a run that has just written a new one. The flock has none of
  those problems, and the repository already uses it twice.

## R7. Where the configuration comes from

- Decision: `_review._trunk_config` already resolves the trunk ref and reads
  `wfctl.json` there. The fault module reads the `faults` key from the same
  result, with a public wrapper so the private name isn't imported across
  modules. A branch whose own `faults` key differs gets a warning line naming
  both values, as `review start` does for commands.
- When the trunk can't be found, `_trunk_config` raises `NoTrunk` or
  `ReviewError`, and `fault run` refuses with that message. When the trunk's
  `wfctl.json` isn't valid JSON, it refuses naming the file and the ref
  (PR-010). Both lines are in `contracts/cli.md`.
- Rationale: `review-commands-from-trunk.md` and failure pattern P5.

## R8. mutmut as a generator

- Decision: no mutmut code in wfctl. To replay a mutant, a reviewer runs mutmut
  3.10.0 in a scratch copy, then `mutmut apply <name>`, `git diff -- <path> >
  F.patch`, and `git checkout -- <path>` in that copy, and hands `F.patch` to
  `wfctl fault run` (PR-005).
- `mutmut show` isn't the replay path. Its diff has bare paths with no `a/` or
  `b/` and hunk line numbers relative to the function, so `git apply` refuses
  it. `mutmut apply` (`mutmut/mutation/diff_apply.py`, `apply_mutant`) writes
  the mutated function into the source file, so `git diff` afterwards gives a
  file-relative patch with the usual prefixes. This was read from mutmut's
  source. C21 runs it end to end.
- Rationale: mutmut ran here and produced usable mutants, but it is Python only
  and took 9m22s for one module, mostly generating 31,780 mutants for the whole
  package. mutmut is BSD-3-Clause and cosmic-ray 8.9.0 is MIT, so neither
  license blocks documentation that names them.

## R9. Running the acceptance walkthrough before the key reaches `main`

- Decision: build a scratch fixture for C21 and C24: a bare repository as
  `origin`, whose `main` is this branch's base plus one commit adding the
  `faults` key, and a clone of it with this branch's commits on a feature
  branch. `trunk_refs` reads `origin/main` first, and here that ref carries the
  key (PR-009).
- Rationale: the key is read from the trunk, so this branch can't use its own
  key until it merges. Pointing the scratch clone's `origin` at a bare repo
  that has the key is the only setup `trunk_refs` reads, and the faults still
  run against wfctl's own code and tests.

## R10. Resetting the copy between faults

- Decision: after each fault, wfctl deletes every path the patch created, as
  the temporary index listed them as added (R4), then runs
  `git -C <copy> checkout -- .` and `git -C <copy> clean -fd`, without `-x`.
  Ignored files stay, which keeps the environment the baseline built, such as
  `.venv`, `node_modules`, or `target`. Deleting the created paths by name
  covers a patch that adds a file `.gitignore` matches, which `clean -fd` would
  skip (PR-001).
- Rationale: no field in the `faults` key has to name the environment, so
  wfctl stays language-agnostic. Rebuilding the environment for each fault
  costs about 25.6 seconds on this repository and would break SC-004.
- Because ignored files stay, a cache built from one fault's source can be
  used by the next fault (PR-014). Python is the case found: CPython reuses a
  `.pyc` in `__pycache__` whenever its recorded source mtime, in whole seconds,
  and its size match the source file. If a same-size mutant and the restored
  original get the same whole-second mtime, the next fault runs the mutant's
  bytecode and can record a false `killed`.
- To prevent that, wfctl gives every file it writes in the copy an mtime that
  is later than both the current time and any mtime it set before in this run.
  Each time wfctl applies a patch or resets the copy, it computes
  `t = max(ceil(now), last + 1)` in whole seconds, sets the mtime of every
  path the patch touched that still exists to `t` with `os.utime`, and stores
  `t` as `last`. A path the patch deleted, or a created path the reset
  removed, is skipped.
- Because `t` is never earlier than the current time, a restored or patched
  source is always newer than any output a build made before it, including the
  baseline's. As a result, tools that compare mtimes for equality, such as
  CPython, and tools that rebuild when a source is newer than its output, such
  as `make` and `cargo`, both rebuild (PR-021). `t` runs ahead of the wall
  clock by at most one second per write made within the same second, which
  `make` may warn about as clock skew.
- C11 checks the copy's tracked and untracked files are back at the commit
  after each fault. C42 checks that a same-size fault followed by a fault in
  another file doesn't reuse the first fault's bytecode, and C44 checks the
  same for a command that rebuilds an output only when its source is newer.

## R11. The patch the record names

- Decision: wfctl copies the patch's bytes to `faults/<id>.patch` before it
  runs, and the record names that file and its sha256. A rerun reads the patch
  from the state directory, not from the path the agent gave, which may be in
  `/tmp` (PR-006).

## R12. Probes and existing failures

- Decision: a probe runs no baseline, since its tests don't exist without the
  patch. Its selection should name only the probe's own tests. The `failed`
  line lists every failing test ID, and the record keeps them, so a reviewer can
  see a failure in a test the probe didn't add (PR-007).
- Rationale: running a baseline of a selection that names tests the patch adds
  fails on the missing tests themselves, so it can't tell an existing failure
  apart. A failed probe is already only a candidate finding, which a person or
  a committed test confirms, so a misattributed failure costs a reviewer a
  look, not a wrong conclusion.
- A probe's outcome follows its own rules, since it has no baseline to compare
  against (PR-018). wfctl applies the first rule that matches:
  1. The run timed out, the report is missing and the exit code is 0, or the
     report can't be parsed: `inconclusive`.
  2. The report is missing with a nonzero exit: `invalid`.
  3. One of the probe's own tests failed: `failed`.
  4. A test errored and none of the probe's own failed: `invalid`, because an
     error means a test couldn't run as written, such as a broken fixture, so
     it says nothing about the source.
  5. Only tests the probe didn't add failed: `inconclusive`.
  6. None of the probe's own tests passed, because none ran or every one was
     skipped: `inconclusive`, so a probe that tested nothing never reads as
     `passed`.
  7. The run exited nonzero: `inconclusive`.
  8. Otherwise: `passed`.
- A probe's own test is one whose name appears as a whole word in a line the
  patch adds, with pytest's parameter suffix, such as `[1-2]`, removed first.
  An independent source review found that counting every test let a probe
  that edits an existing test, or whose selection names one, read as `passed`
  on tests that never exercised it. A selection can't be checked against the
  patch instead, since each runner spells it differently.
