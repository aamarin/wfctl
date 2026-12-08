---
status: accepted
governs: evidence-and-derivation
---

# A fault runs in a shared clone under the state directory

## Context

The level-2 record `fault-outcome-from-test-report.md` has wfctl run each fault
in a throwaway copy of the branch's last commit. This record picks what the copy
is. The copy has to meet five requirements:

1. It holds exactly the committed source, tests, and configuration of one
   commit, so the outcome can name that commit.
2. The tests run there as they do in the production worktree, including the
   tests that run `git` against the repository.
3. Making it, using it, and deleting it change nothing in the production
   worktree or its `.git` directory.
4. An interrupted run leaves nothing that another wfctl command misreads.
5. It costs seconds, not minutes, since a review runs several faults.

The worktree guard and the state root shape the choice. The guard builds its
list of worktrees from `git worktree list`. It lets every feature worktree write
under the state root only while that root contains no worktree
(`wfctl/guard/_guard.py`, "A shared root that is the main checkout, or that
contains any worktree, is not honoured").

## Verified

- `git clone --shared --no-checkout <worktree> <dir>` followed by
  `git -C <dir> checkout --detach 52631a4f` made a copy whose `.git` was 264K
  and whose whole tree was 12M. `git worktree list` run inside the copy listed
  only the copy, and `git status` in the production worktree stayed clean.
- `uv run --project <copy> --directory <copy> pytest -q tests/test_io.py` built
  a venv inside the copy and passed 11 tests. The first run took 25.6 seconds
  and later runs in the same copy took under a second each.
- In that copy, removing the `chmod` from `write_atomic` failed 4 of 11 tests
  with assertion failures and wrote a JUnit report with `failures="4"` and
  `errors="0"`. A syntax error in the same file made pytest exit 4 and write no
  report.
- `wfctl/_review.py` keeps review records in the branch's state directory
  "beside `verify.json`, so `wfctl store specs` never commits it and removing a
  worktree keeps it".
- `test_the_real_tree_passes_with_the_shipped_baseline` in
  `tests/test_import_check.py` runs `.github/scripts/check_imports.py` from the
  repository root, and that script calls `git` (its `_git` helper at line 978).
  Most other tests that call `git` build their own repository under `tmp_path`.
  That test passed inside the shared clone.

## Assumed

- The production repository doesn't garbage-collect the commit's objects while
  a copy borrows them, since the commit is reachable from the branch. A
  `git gc --prune=now` after a force-push during a run would break this, and the
  run would report `inconclusive`.
- A repository's test command can write a JUnit XML report. pytest, Jest,
  cargo-nextest, and Go through `go-junit-report` can, so a repository that
  can't is rare. If one can't, no fault there gets a result you can trust.
  A fault the tests miss reports `inconclusive`, since the runner exits 0
  with no report. A fault the tests catch reports `invalid`, since a runner
  that exits nonzero with no report looks the same as a fault that broke the
  build before any test ran.

## Direct baseline

`git worktree add --detach <state-dir>/faults/work <commit>`, with no new
abstraction. Git creates the directory, checks out the commit, and shares the
object store, and `git worktree remove` deletes it.

That copy is registered in the production repository's `.git/worktrees/`. While
it exists, `git worktree list` includes it, so the guard sees a worktree inside
the state root and stops honouring the state-root exemption for every session
in the project. workmux and `wfctl doctor` also read that list. An interrupted
run leaves a registered worktree that `git worktree prune` has to clean up.

## Decision

wfctl makes the copy with `git clone --shared --no-checkout` from the
production worktree into `faults/work/<run>/` in the branch's state directory,
then checks out the commit detached. The clone borrows the production objects
through git's alternates file and writes its own objects locally. It is never
registered as a worktree.

One copy serves a batch of faults, in its own directory per run. wfctl runs the
baseline once, then for each fault applies the patch, runs the selected tests,
and records the outcome. Then it resets the copy by deleting the files the patch
created and running `git checkout -- .` and `git clean -fd`.

The reset keeps the ignored files the baseline built, such as `.venv` or
`node_modules`, so they serve every fault in the batch without wfctl knowing
their names. After the baseline, wfctl lists the ignored files with their size
and mtime. Each reset deletes any ignored file a fault's run added or changed
since then, so the next fault rebuilds it instead of loading the last fault's
build (#1058). This means a tool that reuses the baseline's own output still
needs its command to force a rebuild.

A build cached from one fault's source could still look current to the next.
To prevent that, wfctl sets the mtime of every file a patch touches,
on apply and on reset, to a whole second later than both the current time and
the last mtime it set. CPython then rejects the old `.pyc`, and `make` sees
the source as newer than its output, so both rebuild.

The copy is deleted when the batch ends. A run holds the run lock with
`fcntl.flock`, which the OS releases if the run is killed, and the next run to
take the lock deletes any copy the killed run left. The one exception is a copy
whose test command's process group is still running and can't be confirmed as
the one wfctl started. wfctl leaves that group and its copy alone, lists them
in `faults/orphans.json`, and a later run deletes the copy once the group is
gone.

The test command's temp folder goes with the copy. It sits in the system
temp folder rather than under `work/`, because a Unix socket path under the
state dir would pass the 107-byte cap on Linux. wfctl writes its path to
`work/<run>.tmpdir`, since the next run can have another `TMPDIR` and
couldn't find it by searching. The tests can rewrite that file, so cleanup
deletes the path only if its name has the exact shape `mkdtemp` gives, this
user owns it, and nobody else can read it.

## Diagram

```mermaid
flowchart TB
  subgraph baseline ["baseline: git worktree add"]
    direction TB
    bprod[("production .git")]
    bwt["faults/work registered as a worktree"]
    bguard["worktree guard"]
    bstate["state-root exemption"]
    bwt -->|"writes .git/worktrees entry"| bprod
    bguard -->|"reads git worktree list"| bprod
    bguard -->|"drops while a worktree is inside"| bstate
  end
  subgraph decision ["decision: git clone --shared"]
    direction TB
    dprod[("production .git")]
    dclone["**faults/work/run (new), own .git**"]
    dguard["worktree guard"]
    dstate["state-root exemption"]
    dclone -->|"reads objects through alternates"| dprod
    dguard -->|"reads git worktree list"| dprod
    dguard -->|"honours"| dstate
  end
```

The two graphs differ by one write. In the baseline, the copy writes an entry
into the production repository's `.git/worktrees/`, which the guard, workmux,
and `wfctl doctor` all read. In the decision, the copy only reads the
production objects, so nothing that reads the worktree list changes. The change
this absorbs is a new reader of `git worktree list`. In the baseline, each new
reader has to learn to skip fault copies. In the decision, it has nothing to
skip.

## Considered

- An export with `git archive <commit> | tar -x`, with no `.git`. It is just as
  cheap and needs no clone. We didn't choose it because a test that runs `git` against
  the repository, such as the import check test above, fails in an export with
  no `.git`. The baseline run would then fail, and every fault selected with
  that test would come back `inconclusive` for a reason that has nothing to do
  with the fault.
- A container or VM per run, which would also limit the network and the
  filesystem. We didn't choose it because wfctl has no runtime dependency
  beyond Python, and requiring a container runtime would rule out many of the
  machines wfctl runs on. A repository whose tests reach outside services can
  add one later inside its declared test command.
- A full `git clone` without `--shared`. It copies every object, which costs
  disk and time with no gain, since the copy is deleted within minutes.

## Consequences

A fault run never shows up as a worktree, so the guard, workmux, and
`wfctl doctor` behave as if no run is happening. The cost is that the venv is
rebuilt once per batch, not once per fault. The probe measured that at 25.6
seconds on a warm `uv` cache for this repository.

The failure mode is a copy left behind by a crash. It holds no state that any
command reads, and the next run deletes it, or a later one does if its process
group is still running.

## Verification

- A test runs a batch against a fixture repository and asserts that
  `git worktree list` and `git status --porcelain` in the production worktree
  are the same before and after the batch, including after the run is killed
  partway.
- A test kills a run partway and asserts that the next run deletes the leftover
  copy and that no outcome record claims `killed` for it.

## Log

- 2026-12-06  proposed  — drafted by /speckit.brainstorm for #880
- 2026-12-08  accepted  — the maintainer approved it in the #880 session
