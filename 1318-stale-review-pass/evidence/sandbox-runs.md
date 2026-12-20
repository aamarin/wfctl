# Sandbox evidence for C15, C16, C19, and C27

These are the four live cases from `test-plan.md`, run on 2026-12-20 in the public repository `aamarin/review-check-sandbox`. Its `main` held this branch at 325577f1 plus one setup commit, b8aa8ce. That commit stubbed the five CI checks and set one Claude reviewer for each group. The repository's ruleset is `.github/rulesets/main.json`, applied as written.

The evidence was copied from GitHub on 2026-12-20, since GitHub deletes run logs after the retention period. The merge states for the open PRs were read when each case ran and are recorded in `test-plan.md`. GitHub recomputes them on demand, so a later read can show `UNKNOWN`.

| Case | What happened | Runs |
| --- | --- | --- |
| C19 | PR 3's only `review` run was re-run and cancelled. Every other required check stayed `SUCCESS`, and PR 3 read `BLOCKED` with `review=CANCELLED`. | 50577245625 attempts 1 and 2 |
| C27 | PR 4 (parent) merged as 4c71855. GitHub retargeted PR 5 to `main`, and its run passed under 4c71855. PR 5 read `BEHIND` with every check `SUCCESS`. | 50578472674 |
| C15 | After `main` moved to 4c71855, PR 1's first run was re-run. Attempt 2 used `RULES: b8aa8ce` again and passed. PR 1 read `BEHIND` with every check `SUCCESS`. | 50577242329 attempts 1 and 2 |
| C16 | PR 2 adds a `money-rules` group. It was updated, passed under 4c71855, and merged as 602ff76. The user then updated PR 1, and its new run used `RULES: 602ff76` and failed on the rule's own message. PR 1 read `BLOCKED`, `review=FAILURE`. | 50582304910, 50582753569 |

## Runs

Each run's latest attempt, from the GitHub API.

```json
{"conclusion":"success","event":"pull_request_target","head_branch":"1-pr-a","head_sha":"23288d037336fc8ef5ab35a02320623858707a12","html_url":"https://github.com/aamarin/review-check-sandbox/actions/runs/50577242329","id":50577242329,"run_attempt":2,"run_started_at":"2026-12-20T04:37:26Z"}
{"conclusion":"cancelled","event":"pull_request_target","head_branch":"3-pr-cancel","head_sha":"d01799f2a735bf5292df1fb216ecd581a9aeefb7","html_url":"https://github.com/aamarin/review-check-sandbox/actions/runs/50577245625","id":50577245625,"run_attempt":2,"run_started_at":"2026-12-20T03:46:53Z"}
{"conclusion":"success","event":"pull_request_target","head_branch":"5-pr-child","head_sha":"fad9eedd1eb9714f010e89e365948bc8ba87a8ad","html_url":"https://github.com/aamarin/review-check-sandbox/actions/runs/50578472674","id":50578472674,"run_attempt":1,"run_started_at":"2026-12-20T04:00:30Z"}
{"conclusion":"success","event":"pull_request_target","head_branch":"2-pr-rule","head_sha":"8110dde1617554908a20c6df72d631e4b0afbafd","html_url":"https://github.com/aamarin/review-check-sandbox/actions/runs/50582304910","id":50582304910,"run_attempt":1,"run_started_at":"2026-12-20T04:44:43Z"}
{"conclusion":"failure","event":"pull_request_target","head_branch":"1-pr-a","head_sha":"35c067ba9dca2d1b7becc1caa57cc5f0f63a0d4c","html_url":"https://github.com/aamarin/review-check-sandbox/actions/runs/50582753569","id":50582753569,"run_attempt":1,"run_started_at":"2026-12-20T04:50:03Z"}
```

## Review step output, per attempt

The `Check every commit has been reviewed` step's environment and output, with timestamps removed.

### 50577242329 attempt 1 (PR 1, before `main` moved)

```text
  BASE_REF: main
  RULES: b8aa8ced75553cf7197514eda442c68747f730f8
✓ Every commit on this PR has been reviewed.
  Judged by the review rules at main b8aa8ce.
```

### 50577242329 attempt 2 (PR 1, re-run after `main` moved to 4c71855)

```text
  BASE_REF: main
  RULES: b8aa8ced75553cf7197514eda442c68747f730f8
✓ Every commit on this PR has been reviewed.
  Judged by the review rules at main b8aa8ce.
```

### 50577245625 attempt 1 (PR 3)

```text
  BASE_REF: main
  RULES: b8aa8ced75553cf7197514eda442c68747f730f8
✓ Every commit on this PR has been reviewed.
  Judged by the review rules at main b8aa8ce.
```

### 50577245625 attempt 2 (PR 3, cancelled)

```text
(no output: the attempt was cancelled before the check ran)
```

### 50578472674 attempt 1 (PR 5, after the retarget)

```text
  BASE_REF: main
  RULES: 4c718559cd80ee53c057ea94c5ee42ac226a4eb3
✓ Every commit on this PR has been reviewed.
  Judged by the review rules at main 4c71855.
```

### 50582304910 attempt 1 (PR 2, after "Update branch")

```text
  BASE_REF: main
  RULES: 4c718559cd80ee53c057ea94c5ee42ac226a4eb3
✓ Every commit on this PR has been reviewed.
  Judged by the review rules at main 4c71855.
```

### 50582753569 attempt 1 (PR 1, after PR 2 merged and "Update branch")

```text
  BASE_REF: main
  RULES: 602ff765afeae27758350569e24ec0dd9b94a117
✗ 1 commit hasn't been reviewed:
    23288d0 docs: add sandbox file A   (money-rules)
  Judged by the review rules at main 602ff76.
```

## Pull requests, at collection

```json
{"number":1,"title":"A: add a file","state":"OPEN","baseRefName":"main","headRefName":"1-pr-a","headRefOid":"35c067ba9dca2d1b7becc1caa57cc5f0f63a0d4c","mergeStateStatus":"BLOCKED","mergeCommit":null,"checks":{"review":"FAILURE","test (3.11)":"SUCCESS","test (3.13)":"SUCCESS","wheel":"SUCCESS","lint":"SUCCESS","release-note":"SUCCESS"}}
{"number":2,"title":"B: change the review rule","state":"MERGED","baseRefName":"main","headRefName":"2-pr-rule","headRefOid":"8110dde1617554908a20c6df72d631e4b0afbafd","mergeStateStatus":"UNKNOWN","mergeCommit":"602ff765afeae27758350569e24ec0dd9b94a117","checks":{"test (3.11)":"SUCCESS","review":"SUCCESS","test (3.13)":"SUCCESS","wheel":"SUCCESS","lint":"SUCCESS","release-note":"SUCCESS"}}
{"number":3,"title":"D: cancelled check","state":"OPEN","baseRefName":"main","headRefName":"3-pr-cancel","headRefOid":"d01799f2a735bf5292df1fb216ecd581a9aeefb7","mergeStateStatus":"UNKNOWN","mergeCommit":null,"checks":{"review":"CANCELLED","test (3.11)":"SUCCESS","test (3.13)":"SUCCESS","wheel":"SUCCESS","lint":"SUCCESS","release-note":"SUCCESS"}}
{"number":4,"title":"Stacked parent","state":"MERGED","baseRefName":"main","headRefName":"4-pr-parent","headRefOid":"7b6ebd62a7e34e96a8485699cff5ed17b220e48a","mergeStateStatus":"UNKNOWN","mergeCommit":"4c718559cd80ee53c057ea94c5ee42ac226a4eb3","checks":{"test (3.11)":"SUCCESS","review":"SUCCESS","test (3.13)":"SUCCESS","wheel":"SUCCESS","lint":"SUCCESS","release-note":"SUCCESS"}}
{"number":5,"title":"Stacked child","state":"OPEN","baseRefName":"main","headRefName":"5-pr-child","headRefOid":"fad9eedd1eb9714f010e89e365948bc8ba87a8ad","mergeStateStatus":"UNKNOWN","mergeCommit":null,"checks":{"test (3.11)":"SUCCESS","review":"SUCCESS","test (3.13)":"SUCCESS","wheel":"SUCCESS","lint":"SUCCESS","release-note":"SUCCESS"}}
```

## Sandbox `main`, newest first

```text
602ff76 Merge pull request #2 from aamarin/2-pr-rule
8110dde Merge branch 'main' into 2-pr-rule
4c71855 Merge pull request #4 from aamarin/4-pr-parent
7b6ebd6 docs: add sandbox parent file
44b5018 chore: require a money-rules review group
b8aa8ce chore: sandbox setup, stub CI and one reviewer per group
325577f test(review): a head unrelated to main gets no verdict (#1318)
```

## Sandbox ruleset

```json
{"name":"main","enforcement":"active","bypass_actors":[],"rules":[{"type":"deletion","parameters":null},{"type":"non_fast_forward","parameters":null},{"type":"pull_request","parameters":{"required_approving_review_count":0,"dismiss_stale_reviews_on_push":false,"required_reviewers":[],"require_code_owner_review":false,"require_last_push_approval":false,"required_review_thread_resolution":false,"require_extra_approval_for_unattributed_changes":true,"allowed_merge_methods":["merge"]}},{"type":"required_status_checks","parameters":{"strict_required_status_checks_policy":true,"do_not_enforce_on_create":false,"required_status_checks":[{"context":"test (3.11)"},{"context":"test (3.13)"},{"context":"wheel"},{"context":"lint"},{"context":"release-note"},{"context":"review","integration_id":15368}]}}]}
```

The sandbox also needed an Actions event policy that allows `pull_request_target`, which GitHub blocks on public repositories by default. Without it, every `review` run ended in `startup_failure` (run 50574902257). The live wfctl repository doesn't need the policy, since its `review` runs succeed today.

