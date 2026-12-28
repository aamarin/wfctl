# Research: Measurements stay private by default

Each entry was read in the code at a31e4525.

## R1. The private folder can hold a measurement

- Decision: use `<branch>/measurement/` in the private folder.
- Rationale: `is_private_report` counts a file only under a `reviews` or `held-findings` folder, so a measurement never reads as a report.
- Alternatives: the state folder, which the state repository pushes.

## R2. Leaving files out of a store

- Decision: exclude them with a Git pathspec in `_spec_store`.
- Rationale: it covers `wfctl store specs`, the hook, and the cleanup in one place, and changes no file the user owns.
- Alternatives: a `.gitignore` in the spec store. It doesn't cover files Git already tracks, and each store would need one.

## R3. Finding a measurement in an unpushed commit

- Decision: read `git log -c -z --no-renames --name-only --diff-filter=AM @{u}..HEAD` after the merge and before the push.
- Rationale: the push sends every commit, not only this branch's. For a merge commit, `-c` lists only the files that differ from both parents, so the measurements already on the remote don't stop the push.
- Alternatives: `git diff @{u} HEAD`, which misses a file added in one commit and deleted in the next.

## R4. Two checkouts with one project name

- Decision: mark each measurement folder with the checkout that wrote it, and send only this checkout's.
- Rationale: `~/work/api` and `~/oss/api` share one private folder. Without the mark, one project's times would go to the other's repository. `record_checkout` already does this for reports.
- Limit: if both checkouts also have a branch with the same name, the folder carries both marks and neither sync sends it. The output names the folder.
- Cost: a project cloned again gets a new mark, so its older measurements stay on the machine. The sync says how many.

## R5. Where the setting lives

- Decision: `measurement_repo` in the main checkout's `.wf-skills-manifest.json`.
- Rationale: `spec_root` is there, and wfctl makes sure Git ignores the file. A worktree's manifest is deleted with the worktree, so it isn't read.
- Alternatives: `wfctl.json`, which is committed and would name the private repository in public.

## R6. A failed measurement at removal

- Decision: exit 1 for any failure of measuring or saving.
- Rationale: `removal-preserves-measurement` decides it. `_print_manual_route` already prints the commands that remove the worktree anyway.
- Order: the hook saves the other files before it stops, so the commands it prints cost only the measurement.
- Risk: the hook must not refuse when there was nothing to measure, so a detached HEAD goes on.
