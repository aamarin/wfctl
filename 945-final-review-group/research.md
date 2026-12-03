# Research: A first review group runs once, before the others

## R-001: The rule lives in `unreviewed`

- Decision: `unreviewed` (`wfctl/_review.py:1483`) leaves out a group whose `first` is set when its last reviewed commit, an ordinary signed-off commit, or a first-group sign-off (R-009), is a branch commit that is the head or an ancestor of it. "A branch commit" matters for the state reader, which can return a commit that has since reached the trunk, while the notes reader reads branch commits only.
- Rationale: `unreviewed` has three callers. `pending_at_head` serves the guard and `wfctl status`, `review_sign_off_cmd` serves sign-off, and `check_reviews_cmd` serves the `review` job. One rule there keeps all four in agreement. `docs/architecture/design/945-first-group-rule-in-unreviewed.md` has the full argument.
- Alternatives considered: a filter in each caller, which can drift; having the coverage readers report the head as reviewed, which records a review that didn't happen.

## R-002: Only the trunk sets the flag

- Decision: `required` (`_review_config.py:393`) clears `first` on every group only the head lists. `_review_groups_or_exit` (`cli.py:7794`) keeps the flag from the required group when it swaps in the working tree's copy of that group, and clears it on a group only the working tree lists.
- Rationale: today `_review_groups_or_exit` replaces each required group with the working tree's copy when one exists, so a local edit to a skill or reviewer takes effect before it's committed. Without this step, a `"when": "first"` added in the working tree would ride along with that swap, and `review start` would treat the group as first while CI doesn't. `required` already keeps the trunk's copy of a group both files list, so the trunk's flag wins there.
- Alternatives considered: reading `when` in a separate trunk lookup, like `trunk_rounds`. We didn't choose this because `required` already carries the trunk's groups to every caller, and a second lookup would be a second place to keep in step.

## R-003: Run order

- Decision: `_resolve` orders the groups as the first group, then `security` and `code`, then every other group in the order `wfctl.json` lists it.
- Rationale: the clarify session chose it (spec § Clarifications). `review groups`, `review start`'s listing, and the review skill read this order, so the agent reaches the first group before the refusal can fire.
- Note: `_resolve` sorts the trunk's copy and the head's copy separately. `required` keeps the trunk's order and appends head-only groups, which never carry the flag, so the first group stays at the front.

## R-004: What `review start` reads

- Decision: `review start` reads coverage through `coverage_from_state`, the same state directory `pending_at_head` reads, and passes it to `unreviewed` with the first group. It refuses another group while `unreviewed` lists the first group. So the refusal lifts when the first group's last reviewed commit, the latest sign-off, or the first-group sign-off (R-009) is a branch commit that is the head or an ancestor of it, the same condition R-001 gives.
- Rationale: the guard asks `unreviewed` too, so the refusal and the guard agree. A copy of the rule in `start` would drift from it. For example, a copy without the branch-commit condition would release the other groups when the first group's recorded commit has reached the trunk, while the guard still has the first group owing the branch. A run that isn't complete yet has no last reviewed commit, so it doesn't release the refusal.
- Alternatives considered: reading the notes, as CI does. We didn't choose this because a fresh clone with notes but no state directory would then let `review start` disagree with the guard.

## R-005: Rebase

- Decision: no special handling. When a rebase drops the first group's reviewed commit from the branch, that commit is no longer an ancestor of the head, so the first group owes the branch again.
- Rationale: `commit_range` already falls back to the merge base for every group in this case (`_review.py:683`).

## R-006: Older wfctl

- Decision: no compatibility path. A wfctl older than this change reports `when` as an unknown key, so it refuses a `wfctl.json` that uses it.
- Rationale: the `review` job runs the trunk's wfctl, which is this version once the trunk can carry the key. A repository that adds `when` needs this release, and the release note says so.

## R-007: Sign-off's second source of commits

- Decision: `review_sign_off_cmd` (`cli.py`) skips `_review_notes.unlisted` for a group whose `first` is set and that `unreviewed` left out.
- Rationale: after `unreviewed`, sign-off calls `unlisted` for every group and adds the commits CI would count as reviewed that no run of the group listed. For the first group, every commit after its one review is such a commit, since no later run of it exists. Without the skip, sign-off would list the first group as owing those commits while the guard and `wfctl status` don't, which is the disagreement FR-005 rules out. The skip is safe, because CI applies the same rule and doesn't require the first group on those commits either.
- Alternatives considered: making `unlisted` apply the rule itself. We didn't choose this because `_note_covers_only_reviewed` also calls it for a group's own completed run, where the first group's range is the whole branch and the rule doesn't apply.

## R-008: Which copies the two-first-groups check runs on

- Decision: `parse` reports two first groups, and `when` on `security` or `code`, as a problem in every copy it reads, the trunk's, the branch's, and the working tree's. Since any problem stops every review command, a branch with two first groups can't start a review until it's fixed.
- Rationale: the flag is read from the trunk only, so two first groups on a branch change nothing about what the branch owes. They would break the trunk once merged, though, and a broken `review` key on the trunk fails every PR, including the one that fixes it (`AGENTS.md` § Releasing). Catching it on the branch stops the common case before the merge.
- Limit: each copy is checked on its own, and the `review` job checks out the PR head rather than the merge result. So two branches that each look valid can still combine into two first groups: an older branch marks `extra` first while a newer merge gave the trunk `rabbit`. The merge then breaks the trunk's `check config`. A check against the merge result would catch it, and it's out of scope here.
- Alternatives considered: running the check on the trunk's copy only. We didn't choose this because the branch would pass every check and the problem would appear only after merge, when it's hardest to fix.
- Consequence: to move the first group, a branch removes `when` from the old group in the same change that adds it to the new one. Quickstart step 9 does that.

## R-009: A sign-off for the first group alone

- Decision: `wfctl review sign-off --group <name>` records a sign-off that covers only the trunk's first group. It writes `reviews/first-sign-off.json` in the state directory, holding the commit and the group's name, and a note on that commit with the line `signed off for <group> by a person`. Both coverage readers return it as a third value, and `unreviewed` reads it only for the first group. The command refuses any other group name, and it doesn't open a new round window. `security` and `code` can't be first (data-model Validation 3), so the command can never skip either one.
- Head and repair: `--group` keeps `--head` and `named_head_refusal`, so the user's prompt shows which commit they approve. When the first group owes nothing, it writes nothing, unless `reviews/first-sign-off.json` is at the head, where it writes the note again. That mirrors the ordinary form's repair path in `review_sign_off_cmd`. Without it, a failed note write leaves the guard and the `review` job disagreeing, and the only way back is an ordinary sign-off, which also skips security and code.
- Rationale: an ordinary sign-off covers every group, so using it to unblock a branch the first group can't review would also waive security and code on every commit up to it. The plan walkthrough found the intent is to skip only the first group (`first-review-group-sign-off.md`).
- Alternatives considered: recording the sign-off as the first group's last reviewed commit, which records a review that didn't happen; a sign-off for any single group, which would let a person skip security alone; no release at all, which leaves a branch blocked when the CodeRabbit CLI isn't installed.
- Compatibility: an older wfctl reading the notes skips a line it doesn't recognize, so a first-group sign-off counts on GitHub only once this release is the trunk's wfctl. That matches R-006, since `when` itself needs this release.
