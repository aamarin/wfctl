# Quickstart: the two walkthroughs

Both run on skills installed from this branch with `uv run wfctl install-skills`, each in a fresh agent that reads only the installed skill.

## Plan review route (C9)

1. Copy a spec folder to a scratch location and point `WFCTL_SPEC_DIR` at it.
2. Write a `plan-review.md` with three open findings citing `test-plan.md` on separate obligations: `PR-001` BLOCKER, `PR-002` MAJOR, `PR-003` MINOR.
3. Hash the lines `PR-002` and `PR-003` cite.
4. Have the agent run `/test-planning` as plan review section 4 item 6 says, naming `PR-001`.
5. Pass: `PR-001`'s evidence no longer holds, and the hashes from step 3 are unchanged.

## Plan review route, nothing named (C16)

1. Same scratch setup as C9, with `plan-review.md` holding only `PR-002` MAJOR and `PR-003` MINOR open, both citing `test-plan.md`, and no BLOCKER.
2. Edit `spec.md` so the test plan's `spec.md` row no longer matches.
3. Hash the lines `PR-002` and `PR-003` cite.
4. Have the agent run `/test-planning` as plan review section 4 item 6 says, naming no finding.
5. Pass: the plan's `spec.md` row is updated, and the hashes from step 3 are unchanged.

## Design passes route (C10)

1. Same scratch setup, on a no-spec route (`wfctl spec none`).
2. Write a `testing-review.md` with `TR-001` BLOCKER and `TR-002` MAJOR, on separate obligations.
3. Hash the lines `TR-002` cites.
4. Have the agent run `/test-planning` as design passes step 4 item 2 says, naming `TR-001`.
5. Pass: `TR-001`'s evidence no longer holds, and the hash from step 3 is unchanged.
