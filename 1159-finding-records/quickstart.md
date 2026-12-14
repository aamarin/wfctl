# Quickstart: recording a review run's findings

This walks through one review round on a branch, from a completed run to the measurement.

1. Finish the run as today: `wfctl review start code`, dispatch the reviewers, then `wfctl review check code` until it prints `complete`.
2. Reconcile the reports and show the disposition table to the user (`fanning-out-code-review` Step 5).
3. Write the same table as JSON. For a run whose reports `c1` and `c2` hold two findings and one:

   ```json
   [
     {"slot": "c1", "n": 1, "disposition": "applied",
      "evidence": {"kind": "test", "ref": "tests/test_guard.py::test_refuses_notes_push"},
      "commits": ["3f2a9c1"], "rule": "guard/notes-write",
      "summary": "the guard lets a notes push through"},
     {"slot": "c1", "n": 2, "disposition": "rejected",
      "evidence": {"kind": "code", "ref": "wfctl/guard/_hook.py:212"}},
     {"slot": "c2", "n": 1, "disposition": "deferred",
      "evidence": {"kind": "issue", "ref": "#1201"}}
   ]
   ```

4. Record it:

   ```bash
   wfctl review findings code --file "$(wfctl state-dir)/findings-table.json"
   ```

5. If wfctl refuses a report for its format, ask that reviewer to rewrite the format only, check that no finding changed, and record again.
6. In a later run, a finding that repeats `c1/1` carries `"same_as": "code/001/c1/1"`.
7. `wfctl measure` then reports raised, distinct, repeated, and each disposition for the run, its group, and each slot.

To see the install history, run `wfctl install-skills` twice from different bundles, then `wfctl measure`. The `identity.installs` list in `measurement.json` shows both installs with their hashes.
