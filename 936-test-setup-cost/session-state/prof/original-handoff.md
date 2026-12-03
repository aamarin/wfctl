This is a handoff, written from the `main` checkout before this branch existed. No session has run on this branch yet.

# Implement issue #936: measure where the test suite's time goes and recommend the cheapest setup change, with numbers.

## Where to start

Run /start-session before you touch anything. It loads the accepted records and the pipeline position, and this handoff doesn't replace either.

Start with `wfctl issue view 936`. Its "Why" numbers come from one profiled full run on `main` on 2026-12-01, so treat them as evidence and as the baseline to compare against. Its "What this issue does" list is the scope.

## Route

An evaluation, not the spec pipeline. The deliverable is a scan file at `docs/architecture/scans/936-evaluation.md`, checked with `wfctl arch check`, and no behavior changes. Confirm that with step 1 of `.agents/skills/design-passes` and record it with `wfctl spec none`. If you end up proposing a fixture change, file it as its own issue rather than landing it here.

## Branch context

- #935 runs in parallel in its own worktree and changes how often `wfctl verify` runs. Don't edit the verify flow, `pre-open`, or the skills that call verify.
- #768 will later move 18 flat modules into `wfctl/evidence/` and change many test imports. A fixture recommendation should survive that move.

## Already decided, and why

- **Measure before changing anything.** The user wants to understand the bottleneck, since the codespace has been sized at 16 cores and 32 GB without knowing why. A recommendation without numbers repeats that problem.
- **The suite isn't the memory problem.** One run peaks at 154 MB. Don't spend time on memory, except to confirm the number under `pytest-xdist`.
- **The suspect is process startup.** System time (300 s) beat user time (218 s), and 90% of the time is spread across 2454 tests at 50 ms or more. So no small set of slow tests explains it.
- **Measure under contention too.** The recorded median is 16 minutes against 9 on a quiet machine, so several worktrees verifying at once slow each other down. Report both numbers for anything you recommend, `pytest-xdist` especially. Taking more cores per run can make a machine running 8 worktrees slower overall.

## How the baseline was measured

`uv run python` wrapping `.venv/bin/pytest -q -p no:cacheprovider --durations=0 --junitxml=<file>` with `resource.getrusage(RUSAGE_CHILDREN)` for user, system, and peak memory. The system `python3` at `/usr/bin/python3` lacks `resource` and `xml`, and GNU `time` isn't installed, so use the project's Python.

## Definition of done

```bash
uv run wfctl arch check
uv run ruff check wfctl/ tests/
uv run mypy
```

Plus a release note under `changes/` for 936, category `none`. Run `uv run pytest -q` only if you change code, since a full run takes 9 - 16 minutes. Run it in the background.

On `main` on 2026-12-01, three tests in `tests/test_guard_entry.py` failed in a run from the `main` checkout. If you see them, note whether they fail from this worktree too, since that's worth its own issue.

The scan isn't done until each recommendation shows a before and after time for the same set of tests on this machine.

## Opening the change

Use the repository's PR template, every section in order, through `.agents/skills/opening-a-change`.
