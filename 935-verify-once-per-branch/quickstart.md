# Quickstart: exercising a light run and one full run

These steps check the feature by hand once it's built, on this branch. Run each
`wfctl` with `uv run` so the working tree's copy runs.

1. Run `uv run wfctl check config`. With `verify_light` declared in
   `wfctl.json`, nothing about it prints.
2. Commit a change to one skill's `SKILL.md`, then run `uv run wfctl verify
   --light`. It should take under a minute and run only that skill's test
   files. `uv run python .github/scripts/changed_tests.py --dry-run` lists
   them.
3. Run `uv run wfctl status`. `implement` reads done, and the definition of done
   row reads `● light pass at <sha>`.
4. Run the review groups. Once each has reviewed HEAD, `uv run wfctl status`
   shows `full-verify` under `review` as current, with `next: /full-verify`.
5. Run `uv run wfctl verify`. `full-verify` reads done, and `pre-open` comes up.
6. Run `uv run wfctl verify --light` again at the same commit. `uv run wfctl
   status` still shows `full pass at <sha>`.
7. For SC-001, run two review rounds that each commit a fix, with a light run
   after each fix, then a last round that finds nothing and the one full run.
   Read the `verify` events for this branch in
   `$(uv run wfctl state-dir)/events.jsonl`, or run `uv run wfctl timings`.
   The branch shows exactly one event with `kind: "full"`.
8. In a scratch repository with no `verify_light`, run `wfctl verify` and
   `wfctl check config`. Both print the notice. Set `"verify_light": []` and
   run both again. Neither prints it, and `wfctl verify --light` runs the full
   list.
