# Quickstart: challenge a change's tests with a fault

1. Make sure the trunk's `wfctl.json` declares the `faults` key, and check it:

   ```bash
   uv run wfctl check config
   ```

2. Commit your work. A fault run tests `HEAD`, and it refuses a worktree with
   uncommitted changes to tracked files.

3. Write a fault as a patch without editing the worktree. Copy the source file
   somewhere else, break the copy, and diff the two with the repository paths
   as labels:

   ```bash
   cp wfctl/core/_io.py /tmp/_io.py      # then edit /tmp/_io.py
   diff -u --label a/wfctl/core/_io.py --label b/wfctl/core/_io.py \
     wfctl/core/_io.py /tmp/_io.py > /tmp/F-mode.patch
   ```

   Editing the worktree and reverting it is what this feature exists to avoid,
   since an interruption between the two leaves the fault behind.

4. Run it with the tests that should catch it:

   ```bash
   wfctl fault run /tmp/F-mode.patch --tests tests/test_io.py
   ```

5. Read the outcomes later, with their commits:

   ```bash
   wfctl fault list
   ```

6. To try a test without adding it to the worktree, write it as a probe patch
   and run it with only the tests the probe adds selected:
   `wfctl fault probe /tmp/P-readonly.patch --tests tests/test_io.py::test_write_atomic_on_a_read_only_directory`.
   A probe runs no baseline, so selecting a whole file would mix in tests the
   probe didn't add. A failed probe is a candidate finding until a committed
   test reproduces it.

7. To replay a mutmut mutant, run mutmut in a scratch copy of the repository,
   then turn the mutant you want into a file-relative patch there and run it
   with step 4:

   ```bash
   mutmut apply wfctl.core._io.x_write_atomic__mutmut_7
   git diff -- wfctl/core/_io.py > /tmp/F-m7.patch
   git checkout -- wfctl/core/_io.py
   ```

   `mutmut show` prints a diff whose paths and line numbers `git apply`
   rejects, so it isn't the replay path.
