# Quickstart: exercise the pre-open step

1. `uv run wfctl install-skills --agent claude`, so `/pre-open` and the edited
   `opening-a-change` are installed from the working tree.
2. On this branch, after the review groups have reviewed HEAD, run `uv run
   wfctl status`. The `pre-open` row is current and `next:` is `/pre-open`.
3. The branch carries the proposed record `pre-open-is-pipeline-step`, which
   gives a `person` problem. To get a `fix` problem as well, temporarily write
   a "no boundary moved" exception for `evidence-and-derivation` with `wfctl
   arch none --context evidence-and-derivation --reason "exercise"`.
4. Run `/pre-open`. Both problems print in one run, grouped by kind.
5. Fix the `fix` problem by running the `rm` it prints. Re-run. Only the
   proposed record is left.
6. With auto-approve on, the row reads `● 1 for the PR body`. Run `wfctl
   auto-approve off` and the row reads `waiting on you`; turn it back on.
7. Write a PR body without the slug and run `wfctl check-body` on it. The
   pre-open finding names the record. Add the slug and the finding goes away.
8. Make any commit and run `wfctl status`. The row reads stale.
