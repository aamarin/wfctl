# Quickstart: exercising the change

These are the walkthroughs C7 to C9 and C17 in [test-plan.md](test-plan.md). Run them after `uv run wfctl install-skills`, on a copy of a spec folder whose plan review reads `done`, so they don't spend a round of this branch's own plan review.

## Setup

1. Pick a finished feature on `specs-trunk` whose `wfctl status` shows `plan-review` as `done`, and copy its spec folder to a scratch location.
2. Point the run at the copy with `WFCTL_SPEC_DIR`, and record the wfctl version and the commit the skills were installed from.
3. Record `cat <file> | git hash-object --stdin` for `plan-review.md`, `plan-review.plan.md`, `testing-review.md`, `test-plan.md`, and `scans/plan-review.md`.

## C7: nothing changed

1. Run `/plan-review` with no arguments. Expect one line saying nothing changed since the last review, and no subagent starting.
2. Run `/plan-review review it again`. Expect the same.
3. Check that all five hashes match step 3 of Setup.

## C8: an input changed

1. Add a line to `spec.md` in the copy.
2. Run `/plan-review`. Expect it to choose review and name `spec.md` in its scope. Stop the run once the mode is chosen.
3. On a fresh copy, add a line to `test-plan.md` above `## Assessment`, and run `/plan-review`. Expect it to choose review. Stop the run once the mode is chosen.

## C17: testing review owed, or deferred for another reason

1. Start from a fresh copy. Remove `testing-review.md`, and run `/plan-review`. Expect it to choose review. Stop the run once the mode is chosen.
2. Start from a fresh copy. Set the last `Testing adequacy` row in `scans/plan-review.md` to `Deferred (testing review did not run: test-plan.md missing)`, and run `/plan-review`. Expect the no-run outcome.

## C9: scan section missing, input changed

1. Remove the last `## Review` section from `scans/plan-review.md`, and keep the `spec.md` edit from C8.
2. Run `/plan-review`. Expect it to write the scan section from the report and start no reviewer.

Record what each run did in #1065's progress comment.
