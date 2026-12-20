# Implementation Plan: A PR merges only on a review judged by `main`'s current rules

**Branch**: `1318-stale-review-pass` | **Date**: 2026-12-19 | **Spec**: `spec.md` in this folder
**Input**: `spec.md`, `design.md`, and the records `review-judged-by-current-rules` (accepted) and `1318-rules-check-in-wfctl` (proposed).

## Summary

GitHub's "require branches to be up to date" rule stops a PR merging on a pass recorded before `main` moved. As a fail-safe, `wfctl check reviews` gets two options, the rules commit and the default branch, and fails when the rules are older than the `main` commits the head contains. `review.yml` passes both, and the docs replace #1309's close-and-reopen procedure with updating a PR by merge.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: typer, rich (existing only)
**Storage**: N/A
**Testing**: pytest over real git histories (`tests/test_review_cli.py`, `tests/test_review.py` fixtures), file-reading tests (`tests/test_ruleset.py`, `tests/test_review_workflow.py`), ruff, mypy, `wfctl verify`, one sandbox repository run
**Target Platform**: GitHub Actions (ubuntu-latest) and a local shell
**Project Type**: CLI
**Performance Goals**: N/A, two extra git calls plus one per merge base
**Constraints**: no new credentials, workflow, or dependency. The check fails closed on any git error.
**Scale/Scope**: one command, one workflow, one ruleset file, two docs

## Constitution Check

The repository has no `.specify/memory/constitution.md`, so the gates come from AGENTS.md and the accepted records.

- [x] Validation plan exists: `test-plan.md`, C1 - C23.
- [x] Complexity is justified: two options and one function, with no new abstraction. The shell-step baseline is rejected in `1318-rules-check-in-wfctl`.
- [x] Ownership is stated: GitHub decides branch freshness at merge time, and wfctl decides whether the rules are at least as new as the head's `main`.
- [x] Testing policy: each changed behavior's test is committed failing first.
- [x] Context Map: the logic goes in `wfctl/_review.py` (evidence-and-derivation) and is called from `cli.py` (wiring), so no new arrow or baseline line.

## Project Structure

### Documentation (this feature)

```text
<FEATURE_DIR>/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/check-reviews.md
```

### Source Code (repository root)

```text
wfctl/_review.py                  # new: the freshness function
wfctl/cli.py                      # check_reviews_cmd: two options, the judged-by line
.github/workflows/review.yml      # pass the rules commit and default branch
.github/rulesets/main.json        # strict_required_status_checks_policy: true
tests/test_review_cli.py          # C5 - C9, C13, C20 - C23
tests/test_review_workflow.py     # C11
tests/test_ruleset.py             # C1, C2
docs/reference.md                 # update-by-merge workflow (after #1309 merges)
AGENTS.md                         # ruleset and release sections
changes/1318.change.md
```

**Structure Decision**: single project, existing files only.

## Design

### The freshness function

`_review.newer_than_rules(repo_root, head, rules_commit, default_branch) -> str | None` returns a commit in `head` that the rules commit doesn't contain, or None.

1. Resolve `rules_commit` with `git rev-parse --verify --end-of-options <value>^{commit}`. An empty or unresolvable value raises `ReviewError` ("the review rules commit <value> isn't in this checkout").
2. Resolve `refs/remotes/origin/<default_branch>` the same way. Missing raises `NoRemoteTrunk`.
3. List `git merge-base --all <head> <that ref>`. No common commit raises `ReviewError`.
4. Return the first base that isn't the resolved rules commit or its ancestor (`_is_ancestor`).

It raises through the existing `_git`, which already ignores replace refs and grafts. It never reads `--base` or `wfctl.json`.

### The command

1. Both options default to None. Exactly one set fails: `✗ can't check reviews: --rules-commit and --default-branch go together`. An option counts as set even when its value is empty, so test it against `None`, never for truth. As a result, two empty strings reach the function and fail there.
2. Both set: call the function before reading groups. A returned commit fails with the message in the contract.
3. After a result, print `  Judged by the review rules at <default> <sha7>.` on both the pass and the unreviewed list. With no options, output is byte-identical to today's.

### The workflow

A new step before the check reads the trusted checkout's commit:

```yaml
- name: Read the commit whose rules are running
  id: rules
  run: echo "sha=$(git -C trusted rev-parse HEAD)" >> "$GITHUB_OUTPUT"
```

The check step adds `RULES: ${{ steps.rules.outputs.sha }}` and `DEFAULT: ${{ github.event.repository.default_branch }}` to `env` and passes `--rules-commit "$RULES" --default-branch "$DEFAULT"`. The check runs `trusted/`'s installed wfctl, so both options ship with the same commit that uses them.

`review.yml` is one of the files CI takes from `main`, so the change needs `wfctl arch approve-imports`, run by the maintainer.

### The ruleset and docs

Set `strict_required_status_checks_policy` to `true`. The maintainer applies it by hand. The docs cover: updating by merge, not rebase; the conflict case; `git pull --no-rebase` after a GitHub-side update; and, for release PRs, amending the release commit before updating. AGENTS.md's ruleset section names the up-to-date setting (`strict_required_status_checks_policy`), and its read-back commands confirm that the live ruleset reports it as `true`.

## Order and dependencies

1. Ruleset test and change, function and command with tests, workflow and its test. These don't depend on #1309.
2. Docs, AGENTS.md, and the release note. The docs replace #1309's text, so they wait for #1309 to merge, and the branch merges `main` in first.
3. Sandbox validation (C15, C16, C19, C27) before review.

The rollout in `design.md` stays the maintainer's.

## Reassessment

### PR-005

- Round: 002, after PR-012

1. **Intended outcome.** A test case passes only when the behavior it's about happened. The testing policy requires a failing test before each behavior change (`docs/architecture/testing-policy.md`), and FR-005 and FR-008 require the check to fail closed.
2. **Failure mechanism.** The cases asserted a refusal and not its cause. `wfctl check reviews` also exits 1 for an unreviewed commit, and GitHub refuses a merge for any missing or failing required check.
3. **Earlier corrections.** PR-005 (C15) and PR-012 (C19) each assumed that case could be fixed alone. A check of the other refusal cases tests that assumption, and it found C5, C6, C16, C20, C22, C24, and C25 asserting no cause.
4. **Choice: continue.** Keep the design and the test plan's cases, and have every refusal case assert its cause. Reworking the test plan costs more and changes no behavior under test. The maintainer approved this on 2026-12-19.
5. **Verification obligations.** O3, O4, O12, and O15. The wording of C5, C6, C16, C20, C22, C24, and C25 changes.

- Round: 003

1. **Intended outcome.** The same as above. FR-007 requires the freshness check to measure against the given default branch, which the PR can't change.
2. **Failure mechanism.** C21 stated no expected result. A sweep of every case also found C9, C17, C23, and C27 able to pass for an unrelated reason.
3. **Earlier corrections.** They assumed only the refusal cases had the fault. A check of every case, including the passing and walkthrough ones, showed otherwise.
4. **Choice: continue.** Each of those cases names the setup and result that only the intended behavior produces. No design change. The maintainer approved fixing PR-017 on 2026-12-19 and asked for the sweep of the whole test plan.
5. **Verification obligations.** O6, O12, O16, and O18. The wording of C9, C17, C21, C23, and C27 changes.
