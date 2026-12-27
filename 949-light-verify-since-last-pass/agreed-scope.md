A light verify picks tests from changes since its last pass, not since main

On a long branch, `wfctl verify --light` costs almost as much as a full run. This is because the script that picks its tests, `.github/scripts/changed_tests.py`, compares against where the branch left `main` rather than the last light run that passed. On #945, every commit touches review code, so each light run selects the same 12 test files, about 1,500 tests. That takes about 6 minutes, against about 8 for a full run (`docs/architecture/scans/936-evaluation.md`). After a review fix that changes one file, the light run still runs every test the branch has ever touched.

This was a deliberate choice. `docs/architecture/design/935-light-list-matches-test-names.md` rejected measuring from the last light run because the script would need to keep state between runs, and a lost state file would make it select nothing. That reason doesn't hold:

1. wfctl already keeps the last light run's record (`verify-light.json` in the state dir), with the commit it ran at, its exit code, and whether the tree was dirty. The state exists, and the script can read it.
2. A missing or unusable record can fall back to `main`, which is what the script does today. A lost record costs one slow run, not a run that selects nothing.

The proposed change works like review tracking between rounds. The light run selects tests from what changed since the last clean, passing light run. It falls back to where the branch left `main` in any of these cases:

1. There is no light record.
2. The last run failed.
3. The last run was on a dirty tree.
4. Its commit is no longer an ancestor of HEAD, for example after a rebase.

A merge from `main` counts the files the merge brought in, since merged code can break the branch's tests.

This overturns a recorded design decision, so it needs a new design record that supersedes the "Measure from the last light run" option in the #935 record.

There's a related gap to check while in this code. The script compares commits with `git diff <base>...HEAD`, so it ignores uncommitted changes. That's harmless if `wfctl verify --light` refuses to count a pass on a dirty tree, but that should be confirmed.
