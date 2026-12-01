# Plan review scan for #814

## Review 2026-11-30T14:34Z

- Verdict: unsatisfied
- Reviewed: plan.md 3fa36f50efcd3389cdf20f9eb983a911209ca14e, spec.md 9f23a674193b468ea351707e2abebc406a244699, .specify/memory/constitution.md absent, design.md 6c802d4b306d0f1b2ff04187d33396a620cef451, research.md d269331b5e16b2d07d25b7b2de22fac7ee97677e, data-model.md 692c0f31b997e34b6d9239b0ad8a10ce565b222d, contracts/agent-accept.md 1975b449c01877399ffeffcceed95173547d4598, quickstart.md d0dde1838ab321862ef96804359cd9ab24905c5c, docs/architecture/agent-accepts-own-records.md c2d40ade23570cbf359917ba44c820063faaddfa, docs/architecture/prompt-approves-person-commands.md 916e339ef752da1f74bc393c37d8c021f7291f51, docs/architecture/a-human-accepts-a-decision.md 0c66f436a0691370cf4319e08513ed5865be7e97, THREAT_MODEL.md a32b37489999ca6970b757ee39ef0df85b988990
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 2 · MINOR 9 · Fixed since the earlier review: 0
- Detail: /Users/andremarin/Development/wfctl-specs/814-agent-accepts-records/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001, PR-008, PR-011) |
| Architecture and boundaries | Outstanding (PR-004, PR-006, PR-010) |
| Adversarial implementation and verification | Outstanding (PR-003, PR-005, PR-012) |
| Security and reliability | Outstanding (PR-002, PR-007, PR-009) |

### Findings

- **PR-001, BLOCKER, open.** R-003 finds the trunk with `core.trunk_branch`, which reads the working tree's `wfctl.json`, while `spec.md` Assumptions say the default branch's declaration decides. Stands because an uncommitted edit of `"trunk"` makes trunk records read as new, and `wfctl/_review.py` `review_trunk` already exists for this case.
- **PR-002, MAJOR, open.** The agent can make a real grant with `wfctl auto-approve on` in Claude Code's auto mode or Bob Shell, where no `ask` rule stops it. Stands because the threat model names only a forged `mode.json` (T8), and R-001 drops `_refuse_unprotected`.
- **PR-003, MAJOR, open.** The quickstart says the scratch branch shares this branch's state dir. Stands because `resolve_agent_dir` keys the state dir by the full branch name, so step 2 refuses on the mode check.
- **PR-004, MINOR, open.** `on_trunk_at_base` returns one None for causes the contract gives two messages, and a record outside the repository has none.
- **PR-005, MINOR, open.** R-006 says a git failure can only add `check-body` findings. Stands because with no trunk, committed branch records drop out of `branch_records`.
- **PR-006, MINOR, open.** The merge-base test also lets in cherry-picked trunk records, a stacked base branch's records, and records merged from a stale local trunk. The record's Accepts list names only renames.
- **PR-007, MINOR, open.** The threat-model heading match is case-sensitive, so `## Threat Model` passes.
- **PR-008, MINOR, open.** FR-010 names `accepted` lines only, and the plan reads `redrawn` lines too without saying it goes past the spec.
- **PR-009, MINOR, open.** `WFCTL_BRANCH` or `WFCTL_STATE_DIR` makes the mode check read another branch's grant.
- **PR-010, MINOR, open.** The no-slug listing shows records the agent's accept then refuses.
- **PR-011, MINOR, open.** Nothing checks SC-001, and the `allowed-tools` grant covers brainstorm only.
- **PR-012, MINOR, open.** The quickstart installs the branch's wfctl globally and never reinstalls from `main`.

## Review 2026-11-30T14:41Z

- Verdict: satisfied
- Reviewed: plan.md 2eb16d09522dfea88322a10776bafb81e1d8d9c9, plan-review.plan.md 3fa36f50efcd3389cdf20f9eb983a911209ca14e (base), spec.md 9f23a674193b468ea351707e2abebc406a244699, .specify/memory/constitution.md absent, design.md 6c802d4b306d0f1b2ff04187d33396a620cef451, research.md d269331b5e16b2d07d25b7b2de22fac7ee97677e, data-model.md 692c0f31b997e34b6d9239b0ad8a10ce565b222d, contracts/agent-accept.md 1975b449c01877399ffeffcceed95173547d4598, quickstart.md d0dde1838ab321862ef96804359cd9ab24905c5c, docs/architecture/agent-accepts-own-records.md c9776947ca6d5dd7c1283c76cc01362477fd5e57, docs/architecture/prompt-approves-person-commands.md 916e339ef752da1f74bc393c37d8c021f7291f51, docs/architecture/a-human-accepts-a-decision.md 0c66f436a0691370cf4319e08513ed5865be7e97, THREAT_MODEL.md a32b37489999ca6970b757ee39ef0df85b988990
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 6 · Fixed since the earlier review: 12
- Detail: /Users/andremarin/Development/wfctl-specs/814-agent-accepts-records/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-016) |
| Requirements and traceability | Outstanding (PR-018) |
| Architecture and boundaries | Resolved (PR-004, PR-006, PR-010 fixed) |
| Adversarial implementation and verification | Outstanding (PR-017) |
| Security and reliability | Outstanding (PR-013, PR-014, PR-015) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by `plan.md` § Changes from the plan review, change 1, which reads the trunk with `_review.review_trunk`.
- **PR-002, MAJOR, fixed.** Fixed by change 3 and record Accepts item 6.
- **PR-003, MAJOR, fixed.** Fixed by change 10, which runs the exercise on this branch.
- **PR-004 to PR-012, MINOR, fixed.** Fixed by changes 2 and 4 to 11, and record Accepts items 7 and 8.
- **PR-013, MINOR, open.** `review_trunk` falls back to the working tree's `trunk` without `origin/HEAD`, and the record's Accepts list doesn't name that. Stands because a local `git remote set-head origin -d` brings back PR-001's form.
- **PR-014, MINOR, open.** The `check-body` finding reads the working tree's trunk through `records_on_this_branch`, so an uncommitted `trunk` edit hides committed agent accepts.
- **PR-015, MINOR, open.** A case-insensitive `has_threat_model` no longer matches `reviewing-security`'s `git grep -l '^## Threat model'`, which two tests pin.
- **PR-016, MINOR, open.** Order of work step 2, step 8, the Summary, the record's Consequences, and the contract still carry text the changes replaced.
- **PR-017, MINOR, open.** The quickstart deletes `scratch-decision.md` before step 5 uses it, and step 4's threat-model refusal becomes "already accepted" once the user accepts the record.
- **PR-018, MINOR, open.** `architecture-decisions` has no `allowed-tools` key, so change 9 does nothing.

## Review 2026-11-30T17:30Z

- Verdict: satisfied
- Reviewed: plan.md 885c38c01cd71ea8b51686d5a3ee5592d69130b3, plan-review.plan.md 2eb16d09522dfea88322a10776bafb81e1d8d9c9 (base), spec.md 8fe5362bfd70a1cda9ae219cf84ddaf6e672b69d, .specify/memory/constitution.md absent, design.md 6c802d4b306d0f1b2ff04187d33396a620cef451, research.md d269331b5e16b2d07d25b7b2de22fac7ee97677e, data-model.md 692c0f31b997e34b6d9239b0ad8a10ce565b222d, contracts/agent-accept.md 1975b449c01877399ffeffcceed95173547d4598, quickstart.md d0dde1838ab321862ef96804359cd9ab24905c5c, docs/architecture/agent-accepts-own-records.md 69be99169dc2882b5078cb7a775af194d617f12f, docs/architecture/prompt-approves-person-commands.md 916e339ef752da1f74bc393c37d8c021f7291f51, docs/architecture/a-human-accepts-a-decision.md 0c66f436a0691370cf4319e08513ed5865be7e97, THREAT_MODEL.md a32b37489999ca6970b757ee39ef0df85b988990
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 4 · Fixed since the earlier review: 3
- Detail: /Users/andremarin/Development/wfctl-specs/814-agent-accepts-records/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-019) |
| Requirements and traceability | Outstanding (PR-018) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-017) |
| Security and reliability | Outstanding (PR-014; PR-013 and PR-015 fixed) |

### Findings

- **PR-013, MINOR, fixed.** Fixed by the record's Accepts item 9 and the T007 fixture setting `origin/HEAD`.
- **PR-015, MINOR, fixed.** Fixed by plan change 5's `any_case` flag.
- **PR-016, MINOR, fixed.** Fixed by the Summary, step 2, step 8, and the record's Consequences.
- **PR-014, MINOR, open.** `research.md` R-006 still lists `added_only=True` records, which misses the record's Accepts item 9. Stands in the plan, and `tasks.md` correction 3 overrides it.
- **PR-017, MINOR, open.** Change 10 and the quickstart still delete the scratch record before step 5, and say nothing about the scratch record during the review groups. `tasks.md` correction 7 covers the first part.
- **PR-018, MINOR, open.** Change 9 still says "if its frontmatter has the key". `tasks.md` correction 6 adds the key, and neither says whether it limits the skill.
- **PR-019, MINOR, open.** The Project Structure comment and `spec.md` FR-015 name T8 only, and change 6 still says it goes past FR-010.
