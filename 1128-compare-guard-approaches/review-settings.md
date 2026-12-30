# Review settings: should this be the first change? (#1128)

2026-12-30. This is a recommendation. Nothing in it is built or accepted. It follows `assessment.md` in this folder and corrects two of its claims.

## Recommendation

**Go ahead, with a narrower rule than the assessment proposed.** For each review group that `main` lists, a branch's `wfctl.json` can add reviewers but can't remove any, and the review uses the rubric `main` names. An override that the maintainer approves through `wfctl config review` works as it does today.

It closes a real gap for a small cost. **It doesn't let us retire any of the guard's rules yet,** so its value is a stronger review and not less maintenance.

## The gap

Currently, `wfctl review start` takes each group's reviewer count and rubric from the branch's own `wfctl.json`, whether or not the edit is committed. A branch can lower the count or name another rubric, and wfctl prints no warning. CI still passes, since it checks which groups reviewed a commit and not how many reviewers ran.

This means the agent under review can weaken its own review without anyone being asked. We found no case where that happened. A committed edit shows in the PR diff, but an uncommitted one doesn't.

wfctl already reads the round limit and the reviewer commands from `main` for the same reason. The records that made those decisions left the counts on the branch, because a branch that adds a reviewer makes its review stricter. They didn't consider a branch that removes one.

## Two corrections to the assessment

1. **The minimum shouldn't apply to approved overrides.** The assessment's prototype raised every panel to `main`'s count, including one that the maintainer had approved.
2. **This step doesn't remove the guard's settings rules.** Those rules make sure the maintainer is asked before an override is written. While overrides can lower a panel, the rules are still needed.

The prototype also compared totals. A branch could replace one of two Claude reviewers with a model that `main` has no command for, and only one reviewer would run. The corrected rule compares each model's count.

## What we tested

We applied the corrected rule to an exported copy of `main` and computed the panel in throwaway repositories, where `main` asks for two reviewers. No review ran.

| Change | Today | With the rule |
| --- | --- | --- |
| `wfctl.json` asks for 1 reviewer, uncommitted | 1 runs, no warning | 2 run, and it says so |
| `wfctl.json` asks for 1 reviewer, committed | 1 runs, no warning | 2 run, and it says so |
| `wfctl.json` names another rubric | The other rubric, no warning | `main`'s rubric, and it says so |
| `wfctl.json` swaps a reviewer for a model `main` can't start | 1 runs | 2 run, and it says so |
| An override asks for 1 reviewer | 1 runs, with a warning | The same |
| An override names a cheaper model | It runs, with a warning | The same |
| The local copy of `main` was changed | 1 runs | The same (#715) |
| The branch adds a reviewer or a group | It runs | The same |

## The open questions

### A cheaper model

**Leave it as it is.** `wfctl.json` has no setting for a model, and wfctl rejects one as an unknown key. The only way to ask for a model is an override, which needs the maintainer's approval, prints a warning at every review, and is saved in the run record. That's a deliberate choice and not a silent weakening.

Two accepted records already cover it: `local-review-overrides.md` and `reviewer-model-requested-and-observed.md`. We have no measurement of how much a cheaper model weakens a review. Naming permitted models on `main` would add a second policy and would block the lower-cost reviews the maintainer has chosen for some branches.

If nobody asks for a model, `main` doesn't set one either, and wfctl records none. This change doesn't affect that.

### The local copy of `main` (#715)

**#715 isn't a prerequisite.** If the local copy of `main` is changed, the review runs what it would run today, so the rule adds no exposure. The required groups, the round limit, and the reviewer commands already depend on the same copy. When #715 is fixed, all of them improve together.

If `main`'s settings can't be read, `wfctl review start` refuses, as it does today. If `main` has no `wfctl.json`, the minimum is wfctl's default of three Claude reviewers for each built-in group.

### The two overrides that ask for fewer reviewers

**Both match choices the maintainer made for those branches.** #1199 used one Opus reviewer per group. That branch's closeout record shows the maintainer asked for a smaller panel and ran the commands. #1196 used one Sonnet reviewer per group, which matches the maintainer's instruction on December 15 to try that on selected lower-risk branches (#873). We found no separate record of the command for #1196.

Lowering the count on `main` isn't an acceptable replacement, since it would weaken the review of every other branch. Keeping overrides avoids that and needs no new mechanism.

### The real size of the change

| Part | Work |
| --- | --- |
| The rule | About 33 lines added and 6 removed in the trial, in `_review_config.py` and `cli.py`. The finished version would be somewhat larger |
| Loading `main`'s settings | None. `wfctl review start` already reads them |
| Overrides | None to their rules. They apply after the minimum |
| Review evidence | None to its format. The new warnings go in the run record with the override warnings |
| CI and the worktree guard | None. Both check which groups reviewed |
| Existing tests | 3 of the 2,653 passing review tests need new expectations. One more passes, but its description would be wrong |
| New tests | About 10, covering each row in the table above, a repository with no settings on `main`, and settings that can't be read |
| Documentation | `docs/reference.md`, `AGENTS.md`, and a release note |
| Records | `review-commands-from-trunk.md` and `review-round-cap.md` both say that counts stay on the branch. One new or amended record needs a threat model, since this tightens a security control, and the maintainer accepts it |
| Guard rules retired | None |

The code is a small part of the work. Most of it is the record, the tests, and the two review groups. It fits in one PR.

## What the maintainer would notice

1. A branch that asks for fewer reviewers than `main`, or for another rubric, prints a warning, and `main`'s settings run.
2. Raising the count on `main` applies to every open branch once it's fetched, not only after each branch merges `main`.
3. A PR that lowers the count is reviewed at the old count, and the lower count applies after it merges.
4. A smaller panel for one branch still takes `wfctl config review <group> -c 1 -b` and an approval.

**What's lost:** trying a smaller panel or another rubric by editing `wfctl.json`. The override covers the smaller panel. For a rubric, a branch can still add a new group that uses it.

## When the guard's settings rules could go

They can be retired only after something else makes sure a person approves an override. That belongs to #1418. Until then, they stay as they are.

## Is it worth doing by itself?

Yes. It needs no MCP tool, it depends on nothing else in the assessment, and it follows a pattern wfctl already uses twice. It's a hardening step and isn't urgent, since we know of no incident. It also won't show whether the broader migration pays off, because it retires nothing.
