# Test plan: A PR merges only on a review judged by `main`'s current rules

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c |
| spec.md | b07854b319c170bede4e6e28a50380ce1f3d08c8 |
| agreed-scope.md | bf3cd21fdb4c2f0c7d2d637e7088eed22147bcbe |
| docs/architecture/review-judged-by-current-rules.md | 9ad7d90b061aef4407dd71bb96b5b3304629931b |
| docs/architecture/design/1318-rules-check-in-wfctl.md | 7e009dc718b1e0a179e42fa67ad75f9863334985 |
| plan.md | dfb148f15aacee3e46836a0e622491f161cbf893 |
| research.md | e191d564052fcdd93e076c780cf63d08e0962e98 |
| data-model.md | 09ade69c7ecd017b0a5ec613deecb2f0981c421a |
| quickstart.md | e69d6eccfa033b514e42c9193234ae1e71eeede6 |
| contracts/check-reviews.md | 9dc912e54ad7cb741f36594daded1ae9bd3853f0 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

docs/architecture/testing-policy.md applies. The change alters behavior, so each
case marked `yes` under `Fails before` commits its failing test before the code
that makes it pass, and no exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; issue AC1; record E1, E5 | The committed ruleset requires branches to be up to date before merging (`strict_required_status_checks_policy` is `true`) | unit | planned | C1 |
| O2 | FR-002; record E6 | The committed ruleset keeps a PR required for every change to `main`, merge commits as the only method, force pushes refused, and no bypass | unit | planned | C2, C3, C4 |
| O3 | FR-004; US2 scenario 1; record E3 | `check reviews` given a rules commit that is an ancestor of the head and older than the newest default-branch commit in the head exits 1 and names both commits and the remedy | integration | planned | C5 |
| O4 | FR-005; US2 scenario 4; record E7 | `check reviews` given a rules commit the checkout doesn't have, an empty value, a value that isn't a commit, or a default branch with no `origin/<default branch>` ref exits 1 and gives no verdict | integration | planned | C6, C20, C24, C25 |
| O5 | FR-006; US2 scenarios 2 and 3; issue AC2; record L2, L3 | `check reviews` given a rules commit equal to or newer than the newest default-branch commit in the head gives today's verdict and prints the rules commit's line on a pass and on a list of unreviewed commits | integration | planned | C7, C8 |
| O6 | FR-007; US2 scenario 5; record L4, E4 | The freshness check measures against the default branch it was given, not `--base`, so a stacked PR whose base is its parent passes, and the head's own `wfctl.json` trunk key doesn't change which branch is used | integration | planned | C9, C21 |
| O7 | FR-008 | Without the new options, `check reviews` output and exit codes are unchanged | integration | reused | C10 |
| O8 | FR-009; issue AC2 | `review.yml` passes the trusted checkout's `HEAD` and the repository's default branch to `check reviews` through `env`, never by pasting an expression into the shell line | unit | planned | C11 |
| O9 | FR-010; US3 scenarios 1 and 2; record L1 | A clean merge of `main` into a reviewed or signed-off branch needs no new review, and the earlier review or sign-off still covers the commits below it | integration | planned | C12, C13 |
| O10 | FR-010; US3 scenario 3 | A merge of `main` that carries a conflict resolution is reviewed by every group | unit | reused | C14 |
| O11 | US1 scenario 4; issue AC3; record E2 | A re-run of a `review` run from before `main` moved can't make an out-of-date PR mergeable | end-to-end | planned | C15 |
| O12 | US1 scenarios 1 - 3; issue AC1, AC5; record E1, E5 | A PR that passed before a rule change merged is refused a merge after `main` moves, and its branch update runs the `review` job under `main`'s current rules, whose log names the rules commit | end-to-end | planned | C16, C17 |
| O13 | FR-011, FR-012; US4; issue AC4 | `docs/reference.md` replaces the close-and-reopen procedure with the update-by-merge workflow, says why open PRs aren't rebased and how a conflict resolution is reviewed, and says how an agent syncs its worktree after a GitHub-side update; AGENTS.md's ruleset section names the up-to-date setting and its read-back commands confirm the live ruleset reports it as `true` | walkthrough | planned | C18 |
| O14 | spec Edge Cases; record E8 | A cancelled or unfinished `review` run on the PR's newest commit doesn't let the PR merge | end-to-end | planned | C19 |
| O15 | FR-008 | Giving only one of the two new options exits 1 | integration | planned | C22 |
| O16 | FR-004; spec Clarifications; record E3 | `check reviews` on a head with two merge bases exits 1 when either one is not the rules commit or an ancestor of it | integration | planned | C23 |
| O17 | FR-012; spec Clarifications | AGENTS.md's release section says to amend the release commit before updating the release branch | walkthrough | planned | C18 |
| O18 | record E4; spec Edge Cases | A stacked PR that passed and is then retargeted to `main` after its parent merges is out of date and can't merge until updated | end-to-end | planned | C27 |
| O19 | FR-013 | The branch commits `changes/1318.change.md`, a `change` note | walkthrough | reused | C26 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_ruleset.py, the required checks rule sets `strict_required_status_checks_policy` to `true` | O1 | yes |
| C2 | new: tests/test_ruleset.py, the ruleset carries the `pull_request` and `non_fast_forward` rules for `refs/heads/main` | O2 | |
| C3 | tests/test_ruleset.py::test_no_one_can_bypass_the_ruleset | O2 | |
| C4 | tests/test_ruleset.py::test_merge_commits_are_the_only_merge_method | O2 | |
| C5 | new: check reviews with the rules commit an ancestor of the head, older than the newest default-branch commit in it, exits 1 naming both, and says to update the branch or push a commit, since a re-run uses the same rules | O3 | yes |
| C6 | new: on a fully reviewed head, check reviews exits 1 with a `✗ can't check reviews:` line naming the cause: a rules commit missing from the checkout and a value that isn't a commit each say the review rules commit isn't in this checkout, and a default branch `origin` lacks says `origin/<name>` doesn't exist | O4 | yes |
| C7 | new: check reviews with the rules commit equal to the newest default-branch commit in a fully reviewed head passes and prints the rules commit | O5 | yes |
| C8 | new: check reviews with a rules commit newer than the head's default-branch commit and one unreviewed commit lists it and prints the rules commit | O5 | yes |
| C9 | new: check reviews for a stacked PR, `--base` naming a parent branch that has its own commit the default branch lacks, rules at the default branch's newest commit, passes and prints the rules commit | O6 | yes |
| C10 | tests/test_review_cli.py::test_check_reviews_passes_when_both_groups_noted_the_head and the other `test_check_reviews_*` tests, unchanged | O7 | |
| C11 | new: tests/test_review_workflow.py, the rules step runs `rev-parse HEAD` in `trusted`, the check step's `env` takes the rules commit from that step's output and the default branch from exactly `github.event.repository.default_branch`, and `--rules-commit` and `--default-branch` name those two variables | O8 | yes |
| C12 | tests/test_review_cli.py::test_a_clean_merge_of_main_on_a_reviewed_branch_needs_no_review | O9 | |
| C13 | new: check reviews passes after a person's sign-off and a clean merge of the trunk made the way GitHub's "Update branch" makes it | O9 | |
| C14 | tests/test_review.py::test_range_keeps_a_conflict_resolved_by_keeping_the_branchs_side | O10 | |
| C15 | new: sandbox, re-run a `review` run from before `main` moved on an out-of-date PR; record that the re-run succeeded on the old `main` commit, every required check is green, and the merge is refused because the branch is out of date | O11 | |
| C16 | new: sandbox, a PR passes, another PR merges, the first is refused as out of date, "Update branch" starts a `review` run that names the new rules commit and fails with the changed rule's own message, not the freshness message or another error | O12 | |
| C17 | walkthrough: after the rollout, the maintainer reads back the live ruleset and sees a PR behind `main`, with every required check green, refused as out of date and its update run name the rules commit | O12 | |
| C18 | walkthrough: follow the new `docs/reference.md` steps on a worktree whose PR was updated on GitHub, check each command and name exists, read AGENTS.md's ruleset section and run its read-back commands against a repository with the rule on, seeing the up-to-date setting reported, and read its release section for the amend-before-update step | O13, O17 | |
| C19 | new: sandbox, cancel the only `review` run on an up-to-date PR's newest commit; record that every other required check is green and that `review` is the one check blocking the merge | O14 | |
| C20 | new: on a fully reviewed head, check reviews with an empty rules commit value exits 1 with `✗ can't check reviews: the review rules commit … isn't in this checkout`, instead of skipping the freshness check | O4 | yes |
| C21 | new: on a fully reviewed head whose `wfctl.json` declares another trunk, with the rules commit older than the given default branch's newest commit in the head but containing the declared trunk's, check reviews exits 1 with the rules-older line naming the default branch | O6 | yes |
| C22 | new: on a fully reviewed head, check reviews with only the rules commit, and with only the default branch, exits 1 with `✗ can't check reviews: --rules-commit and --default-branch go together` | O15 | yes |
| C23 | new: on a fully reviewed head with two merge bases, rules containing only the one that plain `git merge-base` prints (the test asserts which), check reviews exits 1 with the rules-older line naming the other | O16 | yes |
| C24 | new: on a fully reviewed head, check reviews with a rules commit and an empty default branch exits 1 with `✗ can't check reviews: origin/ doesn't exist` | O4 | yes |
| C25 | new: on a fully reviewed head, check reviews with both values empty exits 1 with `✗ can't check reviews: the review rules commit … isn't in this checkout`, instead of skipping the freshness check | O4 | yes |
| C26 | walkthrough: the `release-note` check passes and the note is `changes/1318.change.md` | O19 | |
| C27 | new: sandbox, a stacked PR passes, its parent merges, GitHub retargets it to `main`; record that every required check is green and that the merge is refused because the branch is out of date | O18 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the check compares commits by id, not text, and C6 covers a value that isn't a commit |
| P2 silence reads as success | C20, C25, C11 |
| P3 presence stands in for the condition | no: the check reads ancestry, not a file's presence |
| P4 two components compute the same fact and disagree | no: GitHub decides branch freshness and wfctl decides rules freshness, which are different facts |
| P5 a gate trusts an input the gated actor can change | C21, C9 |
| P6 a fallback inherits state | no: a missing option keeps today's behavior and inherits nothing |
| P7 a shipped step can't be invoked | C18 |
| P8 a second host behaves like the first | no: the check runs on GitHub's Ubuntu runner, and locally without the options |
| P9 an install leaves state behind | no: the change installs nothing |
| P10 a malformed value crashes | C6, C20, C24 |
| P11 instructions contradict the environment | C18 |

## Escalations

None.

## Assumptions

- The `pr/` checkout in `review.yml` fetches every branch of `origin`, so
  `origin/<default branch>` is present. Run 50534481920's log shows the fetch, and
  C6 shows the check fails closed otherwise.
- The sandbox cases run in a public repository in the maintainer's account
  under a ruleset shaped like `main.json`. They validate the integration with
  documented GitHub behavior, as the user authorized on 2026-12-19, and don't
  stand in for an undocumented guarantee.

## Completion criteria

- Every `planned` and `reused` case passes, and each case marked `yes` was seen
  failing before its code.
- C15, C16, C19, and C27 have recorded run URLs.
- C17 is the maintainer's after the rollout, and #1318 stays open until the user
  confirms the live configuration and enforcement.

## Assessment

Verdict: gaps

- TR-008 (MINOR) No two-merge-base head that should pass.
- TR-009 (MINOR) C14 shows the range, not what `check reviews` lists for each group.
- TR-010 (MINOR) C15 and C16 have no control run under the old setting.
- TR-014 (MINOR) The completion criteria name no checks, such as `wfctl verify`.
- TR-016 (MAJOR) C18 doesn't say what the docs must contain, so it can pass on docs that weren't updated.
- TR-017 (MINOR) C16 and C17 can read the rules commit from the checkout step's log.
- TR-018 (MINOR) No ruleset case asserts that enforcement is active on `main`.
- TR-019 (MINOR) No case for a head with no common commit with the default branch.

Reviewed: test-plan.md (planned part) 631cc3e3ce050a2fdf1d3b8399b05b855e26a1d4 on 2026-12-19T23:56Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl._review --cov=wfctl.cli --cov-branch tests/test_review_cli.py tests/test_review.py`, read against the changed lines of `git diff origin/main...HEAD -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_ruleset.py::test_a_branch_has_to_be_up_to_date_before_it_merges | failed at c8b6cf3b: `assert False is True`; passes at 325577f1 |
| C2 | tests/test_ruleset.py::test_every_change_to_main_needs_a_pr_and_keeps_its_history | can't fail before: shows behavior the change keeps; passes at 325577f1 |
| C3 | tests/test_ruleset.py::test_no_one_can_bypass_the_ruleset | reused, unchanged; passes at 325577f1 |
| C4 | tests/test_ruleset.py::test_merge_commits_are_the_only_merge_method | reused, unchanged; passes at 325577f1 |
| C5 | tests/test_review_cli.py::test_check_reviews_fails_when_the_rules_are_older_than_the_heads_main | failed at 838f7262: `assert 0 == 1` on the exit code, output `✓ Every commit on this PR has been reviewed.`; passes at 325577f1 |
| C6 | tests/test_review_cli.py::test_check_reviews_gives_no_verdict_on_a_value_it_cannot_read[missing, not-a-commit, no-branch] | failed at 838f7262: `assert 0 == 1` on a passing verdict; passes at 325577f1 |
| C7 | tests/test_review_cli.py::test_check_reviews_names_the_rules_commit_on_a_pass | failed at 838f7262: the `Judged by the review rules at main` line is missing from the output; passes at 325577f1 |
| C8 | tests/test_review_cli.py::test_check_reviews_names_the_rules_commit_above_the_closing_advice | failed at 838f7262: the closing advice stands where the `Judged by` line is expected; passes at 325577f1 |
| C9 | tests/test_review_cli.py::test_check_reviews_measures_a_stacked_pr_against_the_default_branch | failed at 838f7262: the `Judged by` line is missing; passes at 325577f1 |
| C10 | tests/test_review_cli.py, the earlier `test_check_reviews_*` tests | reused, unchanged; passes at 325577f1 |
| C11 | tests/test_review_workflow.py::test_the_check_is_told_which_rules_run_and_the_default_branch | failed at c7652f97: `AssertionError: no step reads the commit whose rules are running`; passes at 325577f1. In the same commit, `test_nothing_from_the_prs_checkout_is_executed` changed for O8: the expected check command gained `--rules-commit "$RULES" --default-branch "$DEFAULT"` |
| C12 | tests/test_review_cli.py::test_a_clean_merge_of_main_on_a_reviewed_branch_needs_no_review | reused, unchanged; passes at 325577f1 |
| C13 | tests/test_review_cli.py::test_check_reviews_passes_a_signed_off_branch_after_an_update | can't fail before: shows behavior the change keeps; passes at 325577f1 |
| C14 | tests/test_review.py::test_range_keeps_a_conflict_resolved_by_keeping_the_branchs_side | reused, unchanged; passes at 325577f1 |
| C15 | sandbox | ran 2026-12-20: after `main` moved to 4c71855, the user re-ran https://github.com/aamarin/review-check-sandbox/actions/runs/50577242329 (attempt 2); it succeeded and its log reads `Judged by the review rules at main b8aa8ce`, the old commit. PR 1 reads `BEHIND` with every required check `SUCCESS`, so the merge is refused. Passes |
| C16 | sandbox | ran 2026-12-20: PR 1 passed under `main` b8aa8ce; PR 2 (adds a `money-rules` group) merged as 602ff76; PR 1 read `BEHIND`; the user's "Update branch" started https://github.com/aamarin/review-check-sandbox/actions/runs/50582753569, which failed with the changed rule's own message, `✗ 1 commit hasn't been reviewed: 23288d0 … (money-rules)` and `Judged by the review rules at main 602ff76.`, not the freshness message. PR 1 reads `BLOCKED`, `review=FAILURE`. Passes |
| C17 | walkthrough | not run: needs the live ruleset after the rollout. Decides: maintainer |
| C18 | walkthrough | ran at 7b20b9ba, point by point. Docs at 7b20b9ba: every command and name `docs/reference.md` gives exists, including `gh pr edit <n> --base main` (`-B, --base`), `--rules-commit` (wfctl/cli.py:11744), the `✗ can't check reviews:` prefix (wfctl/cli.py:11768), and the stacked-PR message, which matches wfctl/cli.py:11830-11838 and the `STACKED` lines in tests/test_review_cli.py. AGENTS.md's read-back against aamarin/review-check-sandbox, which has the rule on, printed `true`, and AGENTS.md:592 says to amend the release commit before updating the release branch. The agent-sync step is reused from the run at 5f26b622, since its text is unchanged: a clone of aamarin/review-check-sandbox with `1-pr-a` at 23288d0 read `[behind 6]`; `git pull --no-rebase origin 1-pr-a` brought it to 35c067b, GitHub's update merge, with no force push, and `HEAD` contains `origin/main`. Every command and name the docs give exists: `gh pr update-branch` (its help says it merges by default), `--rules-commit` and `--default-branch` (wfctl/cli.py:11507), the `✗ can't check reviews:` prefix (wfctl/cli.py:11531), the `Judged by the review rules at main` line (C16's run log), `strict_required_status_checks_policy` (.github/rulesets/main.json:20), and `.github/workflows/review.yml`. Passes |
| C19 | sandbox | ran 2026-12-20: https://github.com/aamarin/review-check-sandbox/actions/runs/50577245625 attempt 2 `cancelled`; PR 3 `BLOCKED` with `review=CANCELLED` and the other five checks `SUCCESS`. Passes |
| C20 | tests/test_review_cli.py::test_check_reviews_gives_no_verdict_on_a_value_it_cannot_read[empty-rules] | failed at 838f7262: `assert 0 == 1`; passes at 325577f1 |
| C21 | tests/test_review_cli.py::test_check_reviews_ignores_the_heads_trunk_key_for_freshness | failed at 838f7262: `assert 0 == 1`; passes at 325577f1 |
| C22 | tests/test_review_cli.py::test_check_reviews_refuses_one_freshness_option_alone | failed at 838f7262: `assert 0 == 1`; passes at 325577f1 |
| C23 | tests/test_review_cli.py::test_check_reviews_needs_every_merge_base_under_the_rules_commit | failed at 838f7262: `assert 0 == 1`; passes at 325577f1 |
| C24 | tests/test_review_cli.py::test_check_reviews_gives_no_verdict_on_a_value_it_cannot_read[empty-default] | failed at 838f7262: `assert 0 == 1`; passes at 325577f1 |
| C25 | tests/test_review_cli.py::test_check_reviews_gives_no_verdict_on_a_value_it_cannot_read[both-empty] | failed at 838f7262: `assert 0 == 1`; passes at 325577f1 |
| C26 | walkthrough | ran at 7b20b9ba: `check_release_note.py` printed `✓ release note for #1318: changes/1318.change.md` |
| C27 | sandbox | ran 2026-12-20: PR 4 (parent) merged; GitHub retargeted PR 5 to `main` and its retarget run https://github.com/aamarin/review-check-sandbox/actions/runs/50578472674 passed; PR 5 reads `BEHIND` with every required check `SUCCESS`, so the merge is refused until the branch is updated. Passes |
| C28 | tests/test_review_cli.py::test_check_reviews_gives_no_verdict_on_a_head_unrelated_to_main, for O4 | can't fail before: the gap analysis added it after the code was committed; passes at 325577f1 |

### FR-011 and FR-012, point by point (T018)

Read at 5f26b622.

| Point | File and line | Text |
| --- | --- | --- |
| (a) no close-and-reopen step | docs/reference.md | `grep -n -i reopen docs/reference.md` prints nothing |
| (b) update-by-merge steps | docs/reference.md:552 - 557 | "1. Merge `main` into the PR's branch (using the PR's **Update branch** button with **Update with merge commit**, or `gh pr update-branch <n>`)" … "3. Merge the PR once every required check passes." |
| (c) why an open PR isn't rebased | docs/reference.md:559 | "Update an open PR by merge, not rebase. A rebase gives every commit a new ID, so each review group has to review the whole branch again." |
| (d) how a conflict resolution is reviewed | docs/reference.md:564 | "If the merge resolves a conflict, the merge commit changes code nobody reviewed. `wfctl check reviews` lists that merge commit for every group" |
| (e) agent sync after a GitHub-side update | docs/reference.md:568 - 571 | "Before the agent's next push, it pulls the update with a merge (using `git pull --no-rebase origin <branch>`). A force push would drop the merge" |
| (f) ruleset section names the setting | AGENTS.md:606 | "(`strict_required_status_checks_policy`), so each PR's `review` run uses `main`'s current rules" |
| (g) read-back confirms `true` | AGENTS.md:621, 627 | Against aamarin/review-check-sandbox, which has the rule on, the new read-back command printed `true`, and the parameters read `{"checks":["test (3.11)","test (3.13)","wheel","lint","release-note","review"],"strict":true}`. Against aamarin/wfctl on 2026-12-20 it printed `false`: the live setting isn't applied yet (design.md Rollout step 1, the maintainer's) |
| (h) amend before updating a release PR | AGENTS.md:592 | "Amend the release commit before you update the branch. After the update, the branch ends in a merge commit, so `git commit --amend` would change the merge" |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_review.py:1051, the head shares no commit with `origin/<default branch>` | supplemental case C28 |
