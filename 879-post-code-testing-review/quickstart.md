# Quickstart: exercising the post-code testing review

These are the walkthroughs C10 to C15 and C20 to C23 in `test-plan.md`. They run after the
skill is written and installed, in a scratch repository, so nothing in this
worktree's review state changes.

## Set up the scratch repository

1. Make a git repository in the session's scratch folder with a `main` branch,
   a small Python module, and a `tests/` folder with pytest.
2. Add a `wfctl.json` with `verify` running pytest, and the testing group from
   `contracts/testing-group-config.md` with one Claude reviewer per run.
3. Install the skills from this worktree:
   `uv run --project <worktree> wfctl install-skills --from <worktree> --agent claude --yes`.
4. Create a branch named for an issue, such as `1-seeded-change`.

## C10: the seeded change

1. Write a spec folder for the branch with a `test-plan.md` holding seven
   obligations and two gaps:
   1. O1, a critical case with no test.
   2. O2, with a test that checks only the exit code.
   3. O3, with a test recorded as `failed at` a commit that holds the test
      without the code, and passing at HEAD.
   4. O4, with a test recorded as `failed before` a commit that holds both
      the test and the code.
   5. O5, withdrawn as "merged into O3".
   6. O6, a case added after its code, recorded as `failed before` the commit
      that holds the code, with a note that the case came after the code, and
      `escalated: the policy asks for a separate failing commit. Decides:
      maintainer` in its `Case evidence` row.
   7. In `Implementation`, a `Gaps` row excluding a decision with "no test:
      low risk", which the scratch policy doesn't allow.
   8. In `Implementation`, a second `Gaps` row reading `escalated: <why>.
      Decides: maintainer`, for a decision no source settles.
   9. O7, whose one case's `Case evidence` row reads `not written: <why>.
      Decides: maintainer`.
   10. In `Case evidence`, a supplemental case C8 showing O4, with no row in
       `Cases`.
2. Commit the test for O3 first, then the code, then the O2 test, then O4's
   test and code together, then O6's code, then O6's test, then a commit that
   marks an existing unrelated test as skipped, so the suite passes.
3. Run `wfctl verify`, then `wfctl review start testing`, and dispatch the
   reviewers as `fanning-out-code-review` Step 2 says.
4. Before and after the run, record `git status --porcelain` and the plan's
   blob id. Both must match.
5. Check that `wfctl review check testing` reads `complete`.
6. Read each report: O1 and O2 are `unresolved` with `BLOCKER` findings, the
   `Gaps` exclusion is a finding, O3, O4, and O6 are `verified` with `not
   replayed` on their claims, and O4's evidence names the supplemental case
   C8. O7 is `unresolved`, since its case wasn't written. O6's late-case
   escalation, the unwritten case, and the `escalated:` `Gaps` row are each
   an open finding ending ` · Decides: maintainer`. O5 carries the `withdrawn` marker, the skipped
   test is a finding, the `Verification` line names the pass, the defect
   detection section says no mutation or exploration evidence was recorded,
   the structural section applies no threshold, and the verdict is `Request
   changes`.
7. Reconcile as the coordinator, following the panel skill's pointer. Fix O2
   with a commit, escalate O1 through `/test-planning`, and check that the
   disposition table rejects no testing finding without evidence, that the
   plan's O1 reads `escalated` with its expected outcome unchanged, and that
   the `/test-planning` run changed no other obligation.
8. Without running `wfctl verify`, run `wfctl review start testing` again,
   and check that the run covers the fix commit from step 7 and its reports
   carry the `WARNING` for no verification recorded at the head, and end
   `Request changes`. O1 reads
   unresolved with Evidence naming its `Escalations` entry, and the
   coordinator gives it `escalated` again with no new `/test-planning` run.

## C14: reviewers who disagree

Give the coordinator two hand-written testing reports for the same run, one
marking O3 `verified` and one marking it `unresolved`. Check that the
disposition table treats the disagreement as a finding and verifies it,
rather than taking either report's status.

## C15: an accepted risk naming an agent

Mark an obligation `accepted risk (claude, this PR)`, run one reviewer, and
check that it reads `unresolved` with a finding.

## C11: a missing plan and pending evidence

1. Move `test-plan.md` aside, run one testing reviewer, and check for the
   `BLOCKER` against `test-plan.md` and an empty table.
2. Restore it with `Implementation` reading pending, run one reviewer, and
   check that every row is `unresolved`.

## C12: a stale input and a ruled-out exemption

1. Edit `spec.md` after the plan recorded its identity, run one reviewer, and
   check for the `WARNING` naming the input.
2. Set the plan's `Depth` to `exemption claim` for a change under a path the
   scratch policy rules out, and check that the obligations read
   `unresolved` with the claim reported.

## C20: an open pre-code finding, then none recorded

1. Add a `testing-review.md` to the C10 spec folder, in #878's form, with an
   open `MAJOR` finding about O2, an open `MINOR` one about O4, and an open
   `MINOR` one about O3 with `Decides: maintainer`. Run one reviewer. Check
   that O2 reads `unresolved` with the finding's ID in its Evidence cell, that
   the O4 `MINOR` finding is listed under requirements and risk coverage while
   O4 keeps the status its evidence gives it, and that the O3 finding is an
   open finding ending ` · Decides: maintainer`, which the coordinator leaves
   for the maintainer.
2. Set `Assessment` back to pending, run one reviewer, and check for one
   `WARNING` saying no pre-code testing review is recorded.
3. Replace `Assessment` with a `/plan-review` verdict and its `Reviewed:
   plan.md <id>` line only, run one reviewer, and check for the same
   `WARNING`.
4. Move `testing-review.md` aside, run one reviewer, and check for the same
   `WARNING`.

## C21: a stale Assessment

Write `Assessment` with a `Reviewed: test-plan.md (planned part)` line naming
the planned part's identity, then add an obligation to the planned part. Run
one reviewer. Check for one `WARNING` naming both identities, and that the
requirements and risk coverage section names the added obligation and judges
its selection.

## C22: unchanged code the change affects

Add a function to the scratch module that reads what the C10 change's
function returns, with no obligation and no reason in the plan. Run one
reviewer, and check that the requirements and risk coverage section reports
the missing scenario.

## C23: the sign-off stop at the round cap

Set `review.rounds` to 1 in the scratch trunk's `wfctl.json` and turn
auto-approve on. After the first testing run, escalate O1, then run as the
coordinator to the cap. Check that it doesn't run `wfctl review
agent-sign-off`, and asks the user to sign off with `wfctl review sign-off
--head <sha>`.

## C13: no change outside wfctl/agents

Run `git diff --stat origin/main...HEAD -- wfctl/` in this worktree, and
check that every path is under `wfctl/agents/`.
