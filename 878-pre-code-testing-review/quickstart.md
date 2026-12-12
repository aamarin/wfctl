# Quickstart: exercising the pre-code testing review

After `uv run wfctl install-skills`:

1. **Spec route.** On a feature with `spec.md`, `plan.md` and `test-plan.md`,
   run `/plan-review`. Check that `testing-review.md` appears first, that each
   of its open findings shows up in `plan-review.md` with its `TR` ID and
   priority, that `scans/plan-review.md` has a `Testing adequacy` row, and that
   `test-plan.md`'s `Assessment` ends with the `Reviewed: test-plan.md (planned
   part)` line.
2. **Inadequate plan.** Copy
   `.agents/skills/test-planning/examples/localized-bug.md` into a scratch spec
   folder, delete its regression case, and run the testing review on it. One
   BLOCKER cites the obligation, and the plan file is byte-identical afterwards.
3. **Exemption.** Run it on `non-behavioral-edit.md`: no finding. Add a
   `wfctl/agents/` path to the change it describes: one BLOCKER naming the
   maintainer.
4. **Staleness.** After an assessment, edit an obligation row and recompute:

   ```bash
   cat test-plan.md | sed -e '/^## Assessment$/,$d' -e '/^## Open clarifications$/,$d' -e '/^## Implementation$/,$d' | git hash-object --stdin
   ```

   It differs from the `Reviewed` line. Edit only `Implementation` and it
   matches.
5. **No-spec stop.** Run design passes step 4 on the seeded plan from step 2
   with the case still missing from the plan's sources. After one reassessment,
   the agent stops before code and names the finding.
