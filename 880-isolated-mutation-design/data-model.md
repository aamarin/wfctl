# Data model: Isolated fault and probe runs

Everything below lives in the branch's state directory, the one
`wfctl state-dir` prints, under `faults/`:

```text
faults/
├── run.lock          held while a run is in progress; empty between runs, never deleted
├── work/
│   └── <run>/        the copy for one run, present only during that run (research R1)
├── F1.json           one outcome record per fault
├── F1.patch          the patch's bytes, copied before the run (research R11)
├── F1.xml            the JUnit report the fault run wrote, when it wrote one
├── F1.log            the fault run's combined output
├── P1.json           one outcome record per probe, with the same three files beside it
├── <run>.baseline.xml the baseline's JUnit report, which each record of that batch names
├── orphans.json      leftover process groups wfctl left running, absent when there are none
├── baseline.log      the last failing baseline's output, replaced by the next batch whose baseline fails
└── …
```

`<run>` is the UTC start time and wfctl's PID, such as
`20261206T192200Z-41822`. The baseline's report is `<run>.baseline.xml`
beside the records, kept so a reviewer can check which tests each fault was
judged against. The test command's temp folder is
`<system temp>/wfctl-<random>`, emptied before each run and deleted with the
copy. It isn't under `work/`, since a Unix socket path under the state dir
would pass the 107-byte cap on Linux and 104 on macOS. Its path is written to
`work/<run>.tmpdir`, so the next run's cleanup removes a killed run's folder
even when that run has another `TMPDIR`.

`wfctl store specs` never reads the state directory, so none of this reaches
`specs-trunk`, and removing the worktree keeps it.

## The `faults` key, in the trunk's `wfctl.json`

| Field | Type | Required | Rule |
| --- | --- | --- | --- |
| `command` | list of non-empty strings | yes | argv, never a shell string. Exactly one token contains `{report}`, which wfctl replaces with the report's path. |
| `tests` | list of non-empty strings | yes | Glob patterns over repository-relative paths. A path that matches any of them is a test path. They cover everything that changes how the tests run, test configuration files included (research R4). |
| `timeout` | positive integer, seconds | no | The limit for each run. Defaults to 600. |

Example, for this repository:

```json
"faults": {
  "command": ["uv", "run", "pytest", "-q", "-p", "no:cacheprovider", "--junitxml={report}"],
  "tests": ["tests/*", "tests/**/*", "conftest.py", "pyproject.toml"]
}
```

`wfctl check config` reports each of these as a finding: the key isn't an
object, `command` is missing or isn't a list of strings, no token or more than
one carries `{report}`, `tests` is missing or empty, a pattern isn't a string,
`timeout` isn't a positive integer, and an unknown field.

## Outcome record (`F<n>.json`, `P<n>.json`)

| Field | Meaning |
| --- | --- |
| `id` | `F<n>` or `P<n>`. Numbered per branch from 1, never reused. |
| `kind` | `fault` or `probe` |
| `outcome` | For a fault: `killed`, `survived`, `invalid`, or `inconclusive`. For a probe: `passed`, `failed`, `invalid`, or `inconclusive`. |
| `reason` | One sentence saying why, the same text the run printed |
| `commit` | The full SHA the copy checked out |
| `patch` | The patch's path as given, for the reader's reference |
| `patch_file` | `<id>.patch`, the copy wfctl keeps beside the record, and `patch_sha256`, the hash of its bytes |
| `tests` | The test selection, as given |
| `command` | The argv that ran, after substitution, `config_ref`, the trunk ref it was read from, and `config_commit`, the commit that ref named when the run started |
| `report_file` | `<id>.xml` when the run wrote a report, or `null` |
| `failed` | The IDs of the tests that failed, as `<classname>::<name>` (research R3), empty when none did |
| `errored` | The IDs of the tests that reported errors, in the same form |
| `baseline` | The number of selected tests that passed without the fault, or `null` for a probe or when the baseline never finished |
| `baseline_report` | `<run>.baseline.xml`, the baseline's report, or `null` for a probe or when the baseline wrote none |
| `exit` | The command's exit code, or `null` when it was stopped or never ran |
| `seconds` | How long the run took, or `null` when a later run wrote the record after a hard kill |
| `started`, `finished` | UTC timestamps |
| `wfctl` | The wfctl version that ran it |
| `platform` | The operating system and machine, from Python's `platform.platform()` |

wfctl reads a record back only for `fault list`. A record that doesn't parse,
is missing a field, or carries an outcome outside its kind's four, such as
`equivalent`, is listed as unreadable with its file name and never shown as an
outcome.

## Run lock (`run.lock`)

A run holds `run.lock` with `fcntl.flock` for as long as it runs, and the OS
releases the flock when the process exits (research R6). The file's content
describes the run holding it, and is empty when no run is in progress:

| Field | Meaning |
| --- | --- |
| `pid` | The process running the batch, for the refusal message |
| `started` | UTC timestamp |
| `run` | The run's ID, which names its copy under `work/` |
| `commit` | The SHA being tested |
| `command`, `config_ref`, `config_commit` | The argv before `{report}` substitution, the trunk ref it came from, and the commit that ref named |
| `pending` | One entry per reserved ID without a record yet: `kind`, `patch`, `patch_file`, `patch_sha256`, `tests` |
| `child_pgid` | The process group of the test command running now, or `null` between commands (research R5) |
| `child_started` | The group leader's start time, or `null`. On Linux it's `<boot_id> <start ticks>` from `/proc`, and elsewhere it's `ps -o lstart=` output with `LC_ALL=C` and `TZ=UTC` (research R5) |

If a run takes the flock and finds content left, an earlier run was killed.
The new run kills that run's child group if the leader's start time still
matches, writes a complete `inconclusive` record from each `pending` entry,
deletes its copy, and then writes its own content. The file is never deleted.
Research R6 names where each field of that record comes from.

## Orphans (`orphans.json`)

A list of `{run, child_pgid}`, one for each earlier test command's process
group that wfctl couldn't confirm as its own and left running (research R5).
wfctl writes it with `write_atomic` while it holds the flock, and every run
checks each entry. Once the group is gone, the run deletes that run's copy
under `work/` and drops the entry. The file is absent when the list is empty.

## Outcome states

```text
            fault run starts
                  │ lock written, IDs reserved
                  ▼
   patch touches a test path ─────────────► invalid (not run)
   patch doesn't apply ───────────────────► invalid (not run)
                  │
   baseline failed, timed out, or
   exited nonzero ────────────────────────► inconclusive (whole batch)
                  │
             fault runs
   ├ timed out, or report unreadable ─────► inconclusive
   ├ a baseline-passing test failed ──────► killed
   ├ no report with a nonzero exit,
   │  or errors and no failure ───────────► invalid
   ├ every baseline-passing test passed
   │  and the run exited 0 ───────────────► survived
   └ anything else ───────────────────────► inconclusive

   stopped by SIGINT, SIGTERM, or SIGHUP ─► inconclusive, written before wfctl exits
   process killed before the record ──────► no record; the next run writes inconclusive
```

A probe has no baseline and follows research R12's rules: `inconclusive`,
`invalid`, `failed`, or `passed`. Only the probe's own tests count, the ones
whose name appears in a line the patch adds, so a run where none of them
passed is `inconclusive`.
