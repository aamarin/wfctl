# CLI contract: `wfctl fault`

Three subcommands under one new group. None of them prompts, and none takes an
outcome from its caller.

## `wfctl fault run PATCH... [--tests TEST]...`

Runs each patch as a fault, in order, in one copy of `HEAD`.

| Argument | Meaning |
| --- | --- |
| `PATCH...` | One or more unified diffs, as `git diff` writes them. Read from disk. |
| `--tests TEST` | Repeatable. Each value is appended to the declared command as one argv token, such as a pytest node ID. With none, the command runs as declared. |

Before making a copy, it refuses with exit 1 and one `✗` line when:

1. The worktree has uncommitted changes to tracked files:
   `✗ The worktree has uncommitted changes. A fault run tests a commit, so commit them first.`
2. The trunk's `wfctl.json` has no `faults` key:
   `✗ wfctl.json on origin/main has no faults key. Add one with the test command and its report flag.`
3. The trunk's `faults` key is malformed: `✗ wfctl.json on origin/main: <the check config finding>`.
4. A live run holds the lock, after a 2-second wait:
   `✗ Another fault run is in progress for this branch (pid 41822, started 14:02).`
   If the holder's lock content can't be read, the line has no PID:
   `✗ Another fault run is in progress for this branch.`
5. A patch file doesn't exist or can't be read:
   `✗ Can't read /tmp/F-mode.patch: No such file or directory`
6. The trunk can't be found, with the message `_trunk_config` raises, such as
   `✗ can't find the trunk branch; set trunk in wfctl.json`.
7. The trunk's `wfctl.json` isn't valid JSON:
   `✗ can't read wfctl.json on origin/main (Expecting ',' delimiter at line 4)`,
   which is the reason `_review._read_config_at` returns, in the form
   `_review` already prints it.

When the branch's `faults` key differs from the trunk's, it prints one `⚠`
line naming both and runs the trunk's.

When it cleans up after an earlier run that was killed, it may print:

```text
⚠ Left process group 41907 from an earlier fault run running: its leader has exited, so wfctl can't confirm it started it.
⚠ An earlier fault run's lock couldn't be read, so its reserved faults have no record.
```

Otherwise it prints one line per fault and a summary, and exits 0 whatever the
outcomes are, since an outcome isn't an error. A test is named
`<classname>::<name>` exactly as the JUnit report gives them (research R3):

```text
✓ F1 killed at 06d1753: 4 of 11 selected tests failed with the fault
  tests.test_io::test_write_atomic_sets_the_mode_before_it_replaces, and 3 more
⚠ F2 survived at 06d1753: all 11 selected tests passed with the fault
  A testing reviewer decides whether this is a gap, an equivalent fault, or an escalation.
✗ F3 invalid: the run reported no test result (exit 4, no JUnit report)
  The fault broke the build or an import, so it says nothing about the tests.
✗ F4 invalid: the patch changes tests/test_io.py, and a fault must leave the tests unchanged
✗ F5 invalid: the patch doesn't apply to 06d1753
? F6 inconclusive: the run passed its 600s limit and was stopped
? F7 inconclusive: wfctl was stopped by SIGTERM before this fault ran
7 faults at 06d1753: 1 killed, 1 survived, 3 invalid, 2 inconclusive
No threshold applies. A reviewer reads each survivor.
```

A failing baseline replaces the per-fault lines:

```text
? F1 inconclusive: the selected tests failed without the fault (2 failures)
? F2 inconclusive: the selected tests failed without the fault (2 failures)
  Fix the baseline first, since a fault can't be judged against failing tests.
```

## `wfctl fault probe PATCH [--tests TEST]...`

Runs one patch as a probe. The refusals are the same as `fault run`'s. A probe
runs no baseline, so its selection should name only the tests the probe adds,
and the `failed` line lists every failing test so a reviewer can see one the
probe didn't add (research R12).

```text
✓ P1 passed at 06d1753: the probe's 3 tests passed, so it found nothing
⚠ P2 failed at 06d1753: 1 probe test failed
  tests.test_io::test_write_atomic_on_a_read_only_directory
  This is a candidate finding, not a confirmed defect. Reproduce it with a committed
  test in the worktree, or ask the maintainer.
✗ P3 invalid: the patch changes wfctl/core/_io.py, and a probe must leave the source unchanged
```

## `wfctl fault list`

Reads the branch's records and the lock. Never writes. Exit 0.

```text
F1  killed        06d1753  4 tests failed
F2  survived      06d1753  0 of 11 failed
F7  killed        52631a4  older commit, HEAD is now 06d1753
F8  inconclusive  06d1753  started 14:02, never finished, no outcome recorded
P1  failed        06d1753  candidate finding: 1 probe test failed
✗ F9.json is unreadable: outcome 'equivalent' isn't one wfctl records
```

With no records: `No faults or probes recorded for this branch.`

## `wfctl check config`

Gains the `faults` findings listed in `data-model.md`, printed with the other
findings under `✗ wfctl.json:`.
